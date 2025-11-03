from django.urls import path
from . import views

app_name = 'videocall'

urlpatterns = [
    path('call/<str:username>/', views.call_user, name='call_user'),
    path('room/<str:room_id>/', views.call_room, name='room'),
    path('history/', views.call_history, name='history'),
]
