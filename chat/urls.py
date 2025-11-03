from django.urls import path
from . import views

app_name = 'chat'

urlpatterns = [
    path('', views.index, name='index'),
    path('room/<int:room_id>/', views.room, name='room'),
    path('new/', views.new_chat, name='new_chat'),
    path('users/', views.user_list, name='user_list'),
]
