from django.urls import path
from home.api_views import *

urlpatterns = [
    path('room', UserRoomAPIView.as_view(), name='api_user_room'),
    path('room/<id>', UserRoomSingleAPIView.as_view(), name='api_user_room_single'),
    # 
    path('room/join', UserRoomJoinedAPIView.as_view(), name='api_user_room_join'),
    path('room/join/<id>', UserRoomJoinedSingleAPIView.as_view(), name='api_user_room_join_single'),
    # 
    path('room/<int:room_id>/messages', UserMessageAPIView.as_view(), name='api_user_message'),
    # 
    path('room/message/reaction', UserReactionAPIView.as_view(), name='api_user_message_reaction'),
    path('room/message/reaction/<id>', UserReactionSingleAPIView.as_view(), name='api_user_message_reaction_single'),
    # 
    path('room/message/report', UserReportAPIView.as_view(), name='api_user_message_report'),
]