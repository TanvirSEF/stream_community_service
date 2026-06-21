from rest_framework import serializers
from home.models import *


class UserRoomJoinSerializer(serializers.Serializer):
    room_id = serializers.IntegerField(default=0)



class UserRoomJoinUpdateSerializer(serializers.Serializer):
    is_muted = serializers.BooleanField(default=False)
    is_banned = serializers.BooleanField(default=False)
    

class UserReactionSerializer(serializers.Serializer):
    message_id = serializers.IntegerField(default=0)
    emoji = serializers.CharField(max_length=255)


class UserReportSerializer(serializers.Serializer):
    message_id = serializers.IntegerField(default=0)
    reason = serializers.CharField(max_length=255)
    description = serializers.CharField(max_length=255)