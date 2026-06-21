from django.shortcuts import render, get_object_or_404
from home.models import *
from superadmin.serializers import *
# 
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from superadmin.permissions import IsAdminUserRole, IsCustomerRole
from drf_yasg.utils import swagger_auto_schema
from rest_framework.parsers import JSONParser


class AdminRoomAPIView(APIView):
    permission_classes = [IsAuthenticated, IsAdminUserRole]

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
        
    
    @swagger_auto_schema(
        operation_description="Retrieve Chat Room information of the authenticated User.",
        manual_parameters=[],
        request_body=AdminRoomSerializer,
        responses={201: "Chat Room created successfully.", 400: "Bad request."}
    )
    def post(self, request):
        user = request.user
        data = JSONParser().parse(request)
        serializer = AdminRoomSerializer(data=data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        try:
            room = ChatRoom()
            room.name = serializer.validated_data.get("name")
            room.topic = serializer.validated_data.get("topic")
            room.room_type = serializer.validated_data.get("room_type")
            room.max_users = serializer.validated_data.get("max_users")
            room.is_active = serializer.validated_data.get("is_active")
            room.save()

            return Response({"message": "Chat Room created successfully"}, status=status.HTTP_201_CREATED)

        except ChatRoom.DoesNotExist:
            return Response({"error": "No Chat Room found."}, status=status.HTTP_404_NOT_FOUND)
        


class AdminRoomSingleAPIView(APIView):
    permission_classes = [IsAuthenticated, IsAdminUserRole]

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
        
    
    @swagger_auto_schema(
        operation_description="Retrieve Chat Room information of the authenticated User.",
        manual_parameters=[],
        request_body=AdminRoomSerializer,
        responses={201: "Chat Room created successfully.", 400: "Bad request."}
    )
    def put(self, request, id):
        user = request.user
        room = ChatRoom.objects.get(id=id)
        data = JSONParser().parse(request)
        serializer = AdminRoomSerializer(data=data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        try:
            room.name = serializer.validated_data.get("name")
            room.topic = serializer.validated_data.get("topic")
            room.room_type = serializer.validated_data.get("room_type")
            room.max_users = serializer.validated_data.get("max_users")
            room.is_active = serializer.validated_data.get("is_active")
            room.save()

            return Response({"message": "Chat Room updated successfully"}, status=status.HTTP_200_OK)

        except ChatRoom.DoesNotExist:
            return Response({"error": "No Chat Room found."}, status=status.HTTP_404_NOT_FOUND)

    @swagger_auto_schema(
        operation_description="Retrieve Chat Room information of the authenticated user.",
        responses={200: "Chat Room information retrieved successfully."}
    )
    def delete(self, request, id):
        user = request.user
        try:    
            room = get_object_or_404(ChatRoom, id=id)
            room.delete()
            return Response({"message": "Chat Room deleted successfully"}, status=status.HTTP_200_OK)
        except ChatRoom.DoesNotExist:
            return Response({"error": "Chat Room not found."}, status=status.HTTP_404_NOT_FOUND)



class AdminRoomMemberAPIView(APIView):
    permission_classes = [IsAuthenticated, IsAdminUserRole]

    @swagger_auto_schema(
        operation_description="Retrieve Room information of the authenticated User.",
        responses={200: "Room information retrieved successfully."}
    )
    def get(self, request):
        user = request.user
        try:    
            st = ChatRoomMember.objects.all()
            data = [
                {
                    "id": st.id,
                    "customer_id": st.customer_id,
                    "room_id": st.room.id,
                    "is_muted": st.is_muted,
                    "is_banned": st.is_banned,
                    "joined_at": st.joined_at
                } for st in st
            ]
            return Response(data, status=status.HTTP_200_OK)
        except ChatRoomMember.DoesNotExist:
            return Response({"error": "Chat Room Member not found."}, status=status.HTTP_404_NOT_FOUND)
        
    
class AdminRoomMemberSingleAPIView(APIView):
    permission_classes = [IsAuthenticated, IsAdminUserRole]

    @swagger_auto_schema(
        operation_description="Retrieve Room information of the authenticated User.",
        responses={200: "Room information retrieved successfully."}
    )
    def get(self, request, id):
        user = request.user
        try:    
            st = ChatRoomMember.objects.get(id=id)
            data = {
                "id": st.id,
                "customer_id": st.customer_id,
                "room_id": st.room.id,
                "is_muted": st.is_muted,
                "is_banned": st.is_banned,
                "joined_at": st.joined_at
            }
            return Response(data, status=status.HTTP_200_OK)
        except ChatRoomMember.DoesNotExist:
            return Response({"error": "Chat Room Member not found."}, status=status.HTTP_404_NOT_FOUND)
        
        
    
    @swagger_auto_schema(
        operation_description="Update Chat Room Member information.",
        manual_parameters=[],
        request_body=AdminRoomMemberUpdateSerializer,
        responses={200: "Chat Room Member updated successfully.", 400: "Bad request."}
    )
    def put(self, request, id):
        user = request.user
        room_member = ChatRoomMember.objects.get(id=id)
        data = JSONParser().parse(request)
        serializer = AdminRoomMemberUpdateSerializer(data=data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        try:
            room_member.is_banned = serializer.validated_data.get("is_banned")
            room_member.save()

            return Response({"message": "Chat Room Member updated successfully"}, status=status.HTTP_200_OK)

        except ChatRoomMember.DoesNotExist:
            return Response({"error": "Chat Room Member not found."}, status=status.HTTP_404_NOT_FOUND)