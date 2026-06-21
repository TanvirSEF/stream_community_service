import json
from channels.generic.websocket import AsyncWebsocketConsumer
from .models import ChatRoom, Message, ChatRoomMember


class ChatConsumer(AsyncWebsocketConsumer):

    async def connect(self):
        self.room_id = self.scope["url_route"]["kwargs"]["room_id"]
        self.customer_id = self.scope["url_route"]["kwargs"]["customer_id"]

        self.room_group_name = f"chat_{self.room_id}"

        # 🔴 check membership
        if not await self.is_member():
            await self.close()
            return

        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )

        await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )

    # 🔥 receive message
    async def receive(self, text_data):
        data = json.loads(text_data)
        content = data.get("message")

        member = await self.get_member()

        # ❌ banned check
        if member.is_banned:
            await self.send(json.dumps({"error": "banned"}))
            return

        # ❌ muted check
        if member.is_muted:
            await self.send(json.dumps({"error": "muted"}))
            return

        # 🔴 simple moderation
        if "spam" in content.lower():
            await self.apply_strike(member)
            await self.send(json.dumps({"error": "spam detected"}))
            return

        # 💾 save message
        msg = await self.save_message(content)

        # 📡 broadcast
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                "type": "chat_message",
                "message": msg.content,
                "customer_id": self.customer_id,
                "message_id": msg.id
            }
        )

    async def chat_message(self, event):
        await self.send(text_data=json.dumps(event))

    # ------------------------
    # DB HELPERS
    # ------------------------

    async def is_member(self):
        return await ChatRoomMember.objects.filter(
            customer_id=self.customer_id,
            room_id=self.room_id
        ).aexists()

    async def get_member(self):
        return await ChatRoomMember.objects.aget(
            customer_id=self.customer_id,
            room_id=self.room_id
        )

    async def save_message(self, content):
        room = await ChatRoom.objects.aget(id=self.room_id)

        return await Message.objects.acreate(
            room=room,
            customer_id=self.customer_id,
            content=content
        )

    async def apply_strike(self, member):
        member.strike_count += 1

        if member.strike_count >= 3:
            member.is_banned = True

        await member.asave()