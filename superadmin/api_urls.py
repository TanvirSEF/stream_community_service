from django.urls import path
from superadmin.api_views import *

urlpatterns = [
    path('room', AdminRoomAPIView.as_view(), name='api_admin_room'),
    path('room/<id>', AdminRoomSingleAPIView.as_view(), name='api_admin_room_single'),
    # 
    path('room/member', AdminRoomMemberAPIView.as_view(), name='api_admin_room_member'),
    path('room/member/<id>', AdminRoomMemberSingleAPIView.as_view(), name='api_admin_room_member_single'),
    # 
    
]