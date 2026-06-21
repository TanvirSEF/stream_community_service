from rest_framework import serializers
from home.models import *


class AdminRoomSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=255)
    topic = serializers.CharField()
    room_type = serializers.CharField(max_length=50, default='public')
    max_users = serializers.IntegerField(default=500)
    is_active = serializers.BooleanField(default=True)


class AdminRoomMemberUpdateSerializer(serializers.Serializer):
    is_banned = serializers.BooleanField(default=False)


class AdminAnnouncementSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=255)
    description = serializers.CharField()
    priority = serializers.CharField(max_length=50, default='Medium')
    category = serializers.CharField(max_length=100, allow_blank=True, required=False)