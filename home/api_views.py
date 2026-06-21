from django.shortcuts import render, get_object_or_404
from home.models import *
from home.serializers import *
from datetime import timedelta
from django.utils import timezone
# 
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from superadmin.permissions import IsAdminUserRole, IsCustomerRole
from drf_yasg.utils import swagger_auto_schema
from rest_framework.parsers import JSONParser


class UserRoomAPIView(APIView):
    permission_classes = [IsAuthenticated, IsCustomerRole]

    @swagger_auto_schema(
        operation_description="Retrieve Room information of the authenticated User.",
        responses={200: "Room information retrieved successfully."}
    )
    def get(self, request):
        user = request.user
        try:    
            st = ChatRoom.objects.all()
            data = [
                {
                    "id": st.id,
                    "name": st.name,
                    "topic": st.topic,
                    "room_type": st.room_type,
                    "max_users": st.max_users,
                    "is_active": st.is_active,
                    "created_at": st.created_at,
                    "updated_at": st.updated_at
                } for st in st
            ]
            return Response(data, status=status.HTTP_200_OK)
        except ChatRoom.DoesNotExist:
            return Response({"error": "Chat Room not found."}, status=status.HTTP_404_NOT_FOUND)



class UserRoomSingleAPIView(APIView):
    permission_classes = [IsAuthenticated, IsCustomerRole]

    @swagger_auto_schema(
        operation_description="Retrieve Room information of the authenticated User.",
        responses={200: "Room information retrieved successfully."}
    )
    def get(self, request, id):
        user = request.user
        try:    
            st = ChatRoom.objects.get(id=id)
            data = [
                {
                    "id": st.id,
                    "name": st.name,
                    "topic": st.topic,
                    "room_type": st.room_type,
                    "max_users": st.max_users,
                    "is_active": st.is_active,
                    "created_at": st.created_at,
                    "updated_at": st.updated_at
                }
            ]
            return Response(data, status=status.HTTP_200_OK)
        except ChatRoom.DoesNotExist:
            return Response({"error": "Chat Room not found."}, status=status.HTTP_404_NOT_FOUND)



class UserRoomJoinedAPIView(APIView):
    permission_classes = [IsAuthenticated, IsCustomerRole]

    @swagger_auto_schema(
        operation_description="Retrieve Room Joined List information of the authenticated User.",
        responses={200: "Room Joined List information retrieved successfully."}
    )
    def get(self, request):
        user = request.user
        token_payload = request.auth
        customer_id = token_payload.get('customer_id')
        try:    
            st = ChatRoomMember.objects.filter(customer_id=customer_id)
            data = [
                {
                    "id": st.id,
                    "room_id": st.room.id,
                    "room_name": st.room.name,
                    "topic": st.room.topic,
                    "is_active": st.room.is_active,
                    "is_muted": st.is_muted,
                    "is_banned": st.is_banned,
                    "joined_at": st.joined_at,
                    
                } for st in st
            ]
            return Response(data, status=status.HTTP_200_OK)
        except ChatRoomMember.DoesNotExist:
            return Response({"error": "Chat Room not found."}, status=status.HTTP_404_NOT_FOUND)
        
    
    @swagger_auto_schema(
        operation_description="Retrieve Chat Room information of the authenticated User.",
        manual_parameters=[],
        request_body=UserRoomJoinSerializer,
        responses={201: "Chat Room joined successfully.", 400: "Bad request."}
    )
    def post(self, request):
        user = request.user
        token_payload = request.auth
        customer_id = token_payload.get('customer_id')
        data = JSONParser().parse(request)
        serializer = UserRoomJoinSerializer(data=data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        try:
            rooms = ChatRoom.objects.get(id=serializer.validated_data.get("room_id"))
            if ChatRoomMember.objects.filter(customer_id=customer_id, room=rooms).exists():
                return Response({"error": "You are already a member of this room."}, status=status.HTTP_400_BAD_REQUEST)
            if ChatRoomMember.objects.filter(room=rooms, customer_id=customer_id).exists():
                return Response({"error": "You are already a member of this room."}, status=status.HTTP_400_BAD_REQUEST)
            
            room = ChatRoomMember()
            room.customer_id = customer_id
            room.room = rooms
            room.save()

            return Response({"message": "Chat Room joined successfully"}, status=status.HTTP_201_CREATED)

        except ChatRoomMember.DoesNotExist:
            return Response({"error": "No Chat Room found."}, status=status.HTTP_404_NOT_FOUND)



class UserRoomJoinedSingleAPIView(APIView):
    permission_classes = [IsAuthenticated, IsCustomerRole]

    @swagger_auto_schema(
        operation_description="Retrieve Room Joined List information of the authenticated User.",
        responses={200: "Room Joined List information retrieved successfully."}
    )
    def get(self, request, id):
        user = request.user
        token_payload = request.auth
        customer_id = token_payload.get('customer_id')
        try:    
            st = ChatRoomMember.objects.get(id=id, customer_id=customer_id)
            data = [
                {
                    "id": st.id,
                    "room_id": st.room.id,
                    "room_name": st.room.name,
                    "topic": st.room.topic,
                    "is_active": st.room.is_active,
                    "is_muted": st.is_muted,
                    "is_banned": st.is_banned,
                    "joined_at": st.joined_at,
                    
                } for st in st
            ]
            return Response(data, status=status.HTTP_200_OK)
        except ChatRoomMember.DoesNotExist:
            return Response({"error": "Chat Room not found."}, status=status.HTTP_404_NOT_FOUND)
        
    
    @swagger_auto_schema(
        operation_description="Retrieve Chat Room information of the authenticated User.",
        manual_parameters=[],
        request_body=UserRoomJoinUpdateSerializer,
        responses={201: "Chat Room updated successfully.", 400: "Bad request."}
    )
    def put(self, request, id):
        user = request.user
        token_payload = request.auth
        customer_id = token_payload.get('customer_id')
        room = ChatRoomMember.objects.get(id=id, customer_id=customer_id)
        data = JSONParser().parse(request)
        serializer = UserRoomJoinUpdateSerializer(data=data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        try:
            room.is_muted = serializer.validated_data.get("is_muted")
            room.is_banned = serializer.validated_data.get("is_banned")
            room.save()

            return Response({"message": "Chat Room updated successfully"}, status=status.HTTP_201_CREATED)

        except ChatRoomMember.DoesNotExist:
            return Response({"error": "No Chat Room found."}, status=status.HTTP_404_NOT_FOUND)
    
    @swagger_auto_schema(
        operation_description="Retrieve Chat Room information of the authenticated user.",
        responses={200: "Chat Room information retrieved successfully."}
    )
    def delete(self, request, id):
        user = request.user
        token_payload = request.auth
        customer_id = token_payload.get('customer_id')
        try:    
            room = get_object_or_404(ChatRoomMember, id=id, customer_id=customer_id)
            room.delete()
            return Response({"message": "Chat Room deleted successfully"}, status=status.HTTP_200_OK)
        except ChatRoomMember.DoesNotExist:
            return Response({"error": "Chat Room not found."}, status=status.HTTP_404_NOT_FOUND)



class UserMessageAPIView(APIView):
    permission_classes = [IsAuthenticated, IsCustomerRole]

    @swagger_auto_schema(
        operation_description="Retrieve Message information of the authenticated User.",
        responses={200: "Message List information retrieved successfully."}
    )
    def get(self, request, room_id):
        user = request.user
        try:
            room = ChatRoom.objects.get(id=room_id)
            st = Message.objects.filter(room=room).order_by("-created_at")[:50]
            data = [
                {
                    "id": st.id,
                    "room_id": st.room.id,
                    "content": st.content,
                    "message_type": st.message_type,
                    "is_pinned": st.is_pinned,
                    "is_deleted": st.is_deleted,
                    "created_at": st.created_at,
                    
                } for st in st
            ]
            return Response(data, status=status.HTTP_200_OK)
        except ChatRoom.DoesNotExist:
            return Response({"error": "Chat Room not found."}, status=status.HTTP_404_NOT_FOUND)
        

class UserReportAPIView(APIView):
    permission_classes = [IsAuthenticated, IsCustomerRole]

    @swagger_auto_schema(
        operation_description="Retrieve Report List information of the authenticated User.",
        responses={200: "Report List information retrieved successfully."}
    )
    def get(self, request):
        user = request.user
        token_payload = request.auth
        customer_id = token_payload.get('customer_id')
        try:    
            st = Report.objects.filter(reporter_id=customer_id)
            data = [
                {
                    "id": st.id,
                    "message_id": st.message.id,
                    "reason": st.reason,
                    "description": st.description,
                    "created_at": st.created_at,
                    
                } for st in st
            ]
            return Response(data, status=status.HTTP_200_OK)
        except Report.DoesNotExist:
            return Response({"error": "Report not found."}, status=status.HTTP_404_NOT_FOUND)

    
    @swagger_auto_schema(
        operation_description="Retrieve Report information of the authenticated User.",
        manual_parameters=[],
        request_body=UserReportSerializer,
        responses={201: "Report list successfully.", 400: "Bad request."}
    )
    def post(self, request):
        user = request.user
        token_payload = request.auth
        customer_id = token_payload.get('customer_id')
        data = JSONParser().parse(request)
        serializer = UserReportSerializer(data=data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        try:
            message = Message.objects.get(id=serializer.validated_data.get("message_id"))
            if Report.objects.filter(reporter_id=customer_id, message=message).exists():
                return Response({"error": "You have already reported this message."}, status=status.HTTP_400_BAD_REQUEST)
            
            report = Report()
            report.reporter_id = customer_id
            report.message = message
            report.reason = serializer.validated_data.get("reason")
            report.description = serializer.validated_data.get("description")
            report.save()

            return Response({"message": "Report submitted successfully"}, status=status.HTTP_201_CREATED)

        except Message.DoesNotExist:
            return Response({"error": "Report not found."}, status=status.HTTP_404_NOT_FOUND)


class UserAnnouncementAPIView(APIView):
    permission_classes = [IsAuthenticated, IsCustomerRole]

    @swagger_auto_schema(
        operation_description="Retrieve Room Joined List information of the authenticated User.",
        responses={200: "Room Joined List information retrieved successfully."}
    )
    def get(self, request, id):
        user = request.user
        try:    
            st = Announcement.objects.all()
            data = [
                {
                    "id": st.id,
                    "room_id": st.room.id,
                    "title": st.title,
                    "content": st.content,
                    "is_global": st.is_global,
                    "is_pinned": st.is_pinned,
                    
                } for st in st
            ]
            return Response(data, status=status.HTTP_200_OK)
        except Announcement.DoesNotExist:
            return Response({"error": "Announcement not found."}, status=status.HTTP_404_NOT_FOUND)



class UserReactionAPIView(APIView):
    permission_classes = [IsAuthenticated, IsCustomerRole]

    @swagger_auto_schema(
        operation_description="Retrieve Reaction information of the authenticated User.",
        responses={200: "Reaction List information retrieved successfully."}
    )
    def get(self, request):
        user = request.user
        token_payload = request.auth
        customer_id = token_payload.get('customer_id')
        try:    
            st = Reaction.objects.filter(customer_id=customer_id)
            data = [
                {
                    "id": st.id,
                    "message_id": st.message.id,
                    "emoji": st.emoji,
                    "created_at": st.created_at
                } for st in st
            ]
            return Response(data, status=status.HTTP_200_OK)
        except Reaction.DoesNotExist:
            return Response({"error": "Reaction not found."}, status=status.HTTP_404_NOT_FOUND)
        
    @swagger_auto_schema(
        operation_description="Retrieve Chat Room information of the authenticated User.",
        manual_parameters=[],
        request_body=UserReactionSerializer,
        responses={201: "Chat Room joined successfully.", 400: "Bad request."}
    )
    def post(self, request):
        user = request.user
        token_payload = request.auth
        customer_id = token_payload.get('customer_id')
        data = JSONParser().parse(request)
        serializer = UserReactionSerializer(data=data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        try:
            message = Message.objects.get(id=serializer.validated_data.get("message_id"))
            if Reaction.objects.filter(customer_id=customer_id, message=message).exists():
                return Response({"error": "You have already reacted to this message."}, status=status.HTTP_400_BAD_REQUEST)
            
            reaction = Reaction()
            reaction.customer_id = customer_id
            reaction.message = message
            reaction.emoji = serializer.validated_data.get("emoji")
            reaction.save()

            return Response({"message": "Reaction added successfully"}, status=status.HTTP_201_CREATED)

        except Message.DoesNotExist:
            return Response({"error": "Message not found."}, status=status.HTTP_404_NOT_FOUND)



class UserReactionSingleAPIView(APIView):
    permission_classes = [IsAuthenticated, IsCustomerRole]

    @swagger_auto_schema(
        operation_description="Retrieve Reaction information of the authenticated User.",
        responses={200: "Reaction List information retrieved successfully."}
    )
    def get(self, request, id):
        user = request.user
        token_payload = request.auth
        customer_id = token_payload.get('customer_id')
        try:    
            st = Reaction.objects.filter(customer_id=customer_id, id=id)
            data = [
                {
                    "id": st.id,
                    "message_id": st.message.id,
                    "emoji": st.emoji,
                    "created_at": st.created_at
                }
            ]
            return Response(data, status=status.HTTP_200_OK)
        except Reaction.DoesNotExist:
            return Response({"error": "Reaction not found."}, status=status.HTTP_404_NOT_FOUND)
        

    @swagger_auto_schema(
        operation_description="Retrieve Chat Room information of the authenticated User.",
        manual_parameters=[],
        request_body=UserReactionSerializer,
        responses={201: "Chat Room joined successfully.", 400: "Bad request."}
    )
    def put(self, request, id):
        user = request.user
        token_payload = request.auth
        customer_id = token_payload.get('customer_id')
        reaction = Reaction.objects.get(id=id)
        data = JSONParser().parse(request)
        serializer = UserReactionSerializer(data=data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        try:
            message = Message.objects.get(id=serializer.validated_data.get("message_id"))
            if Reaction.objects.filter(customer_id=customer_id, message=message).exists():
                return Response({"error": "You have already reacted to this message."}, status=status.HTTP_400_BAD_REQUEST)
            
            reaction.message = message
            reaction.emoji = serializer.validated_data.get("emoji")
            reaction.save()

            return Response({"message": "Reaction updated successfully"}, status=status.HTTP_200_OK)

        except Message.DoesNotExist:
            return Response({"error": "Message not found."}, status=status.HTTP_404_NOT_FOUND)


    @swagger_auto_schema(
        operation_description="Retrieve Reaction information of the authenticated user.",
        responses={200: "Reaction information retrieved successfully."}
    )
    def delete(self, request, id):
        user = request.user
        token_payload = request.auth
        customer_id = token_payload.get('customer_id')
        try:    
            reaction = get_object_or_404(Reaction, id=id, customer_id=customer_id)
            reaction.delete()
            return Response({"message": "Reaction deleted successfully"}, status=status.HTTP_200_OK)
        except Reaction.DoesNotExist:
            return Response({"error": "Reaction not found."}, status=status.HTTP_404_NOT_FOUND)