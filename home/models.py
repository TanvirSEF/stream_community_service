from django.db import models


class ChatRoom(models.Model):
    ROOM_TYPES = (
        ("public", "Public"),
        ("private", "Private"),
    )

    name = models.CharField(max_length=255)
    topic = models.CharField(max_length=100)  # sports, tech, etc.
    room_type = models.CharField(max_length=10, choices=ROOM_TYPES, default="public")
    max_users = models.IntegerField(default=500)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


# 🔹 Chat Room Members (for limit + mute/ban)
class ChatRoomMember(models.Model):
    room = models.ForeignKey(ChatRoom, on_delete=models.CASCADE)
    customer_id = models.IntegerField()

    is_muted = models.BooleanField(default=False)
    is_banned = models.BooleanField(default=False)
    strike_count = models.IntegerField(default=0)
    joined_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("room", "customer_id")



# 🔹 Messages (FR-180, FR-191)
class Message(models.Model):
    room = models.ForeignKey(ChatRoom, on_delete=models.CASCADE, related_name="messages")
    customer_id = models.IntegerField()

    content = models.TextField()
    message_type = models.CharField(
        max_length=20,
        choices=(
            ("text", "Text"),
            ("image", "Image"),
            ("file", "File"),
        ),
        default="text"
    )

    is_pinned = models.BooleanField(default=False)
    is_deleted = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.room.name} - {self.customer_id}"


# 🔹 Reactions (FR-185)
class Reaction(models.Model):
    message = models.ForeignKey(Message, on_delete=models.CASCADE, related_name="reactions")
    customer_id = models.IntegerField()
    emoji = models.CharField(max_length=10)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("message", "customer_id", "emoji")


# 🔹 Thread (FR-083)
class Thread(models.Model):
    room = models.ForeignKey(ChatRoom, on_delete=models.CASCADE)
    message = models.ForeignKey(Message, on_delete=models.CASCADE)

    created_at = models.DateTimeField(auto_now_add=True)


class ThreadMessage(models.Model):
    thread = models.ForeignKey(Thread, on_delete=models.CASCADE, related_name="messages")
    customer_id = models.IntegerField()
    content = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)


# 🔹 Reports (FR-087)
class Report(models.Model):
    REPORT_TYPES = (
        ("spam", "Spam"),
        ("abuse", "Abuse"),
        ("other", "Other"),
    )

    message = models.ForeignKey(Message, on_delete=models.CASCADE)
    reporter_id = models.IntegerField()

    reason = models.CharField(max_length=50, choices=REPORT_TYPES)
    description = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)


# 🔹 Announcement (FR-084, FR-190)
class Announcement(models.Model):
    room = models.ForeignKey(ChatRoom, on_delete=models.CASCADE, null=True, blank=True)

    title = models.CharField(max_length=255)
    content = models.TextField()

    is_global = models.BooleanField(default=False)
    is_pinned = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)