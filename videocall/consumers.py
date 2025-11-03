import json
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from .models import VideoCall
from django.utils import timezone


class VideoCallConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.room_id = self.scope['url_route']['kwargs']['room_id']
        self.room_group_name = f'videocall_{self.room_id}'
        
        # Join room group
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )
        
        await self.accept()
    
    async def disconnect(self, close_code):
        # Leave room group
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )
    
    async def receive(self, text_data):
        data = json.loads(text_data)
        message_type = data.get('type')
        
        # Handle different types of signaling messages
        if message_type == 'offer':
            await self.channel_layer.group_send(
                self.room_group_name,
                {
                    'type': 'webrtc_offer',
                    'offer': data['offer'],
                    'sender': data.get('sender', 'unknown')
                }
            )
        elif message_type == 'answer':
            await self.channel_layer.group_send(
                self.room_group_name,
                {
                    'type': 'webrtc_answer',
                    'answer': data['answer'],
                    'sender': data.get('sender', 'unknown')
                }
            )
        elif message_type == 'ice-candidate':
            await self.channel_layer.group_send(
                self.room_group_name,
                {
                    'type': 'webrtc_ice_candidate',
                    'candidate': data['candidate'],
                    'sender': data.get('sender', 'unknown')
                }
            )
        elif message_type == 'call-accepted':
            await self.update_call_status('accepted')
            await self.channel_layer.group_send(
                self.room_group_name,
                {
                    'type': 'call_accepted',
                }
            )
        elif message_type == 'call-rejected':
            await self.update_call_status('rejected')
            await self.channel_layer.group_send(
                self.room_group_name,
                {
                    'type': 'call_rejected',
                }
            )
        elif message_type == 'call-ended':
            await self.update_call_status('ended')
            await self.channel_layer.group_send(
                self.room_group_name,
                {
                    'type': 'call_ended',
                }
            )
    
    async def webrtc_offer(self, event):
        await self.send(text_data=json.dumps({
            'type': 'offer',
            'offer': event['offer'],
            'sender': event['sender']
        }))
    
    async def webrtc_answer(self, event):
        await self.send(text_data=json.dumps({
            'type': 'answer',
            'answer': event['answer'],
            'sender': event['sender']
        }))
    
    async def webrtc_ice_candidate(self, event):
        await self.send(text_data=json.dumps({
            'type': 'ice-candidate',
            'candidate': event['candidate'],
            'sender': event['sender']
        }))
    
    async def call_accepted(self, event):
        await self.send(text_data=json.dumps({
            'type': 'call-accepted',
        }))
    
    async def call_rejected(self, event):
        await self.send(text_data=json.dumps({
            'type': 'call-rejected',
        }))
    
    async def call_ended(self, event):
        await self.send(text_data=json.dumps({
            'type': 'call-ended',
        }))
    
    @database_sync_to_async
    def update_call_status(self, status):
        try:
            call = VideoCall.objects.get(room_id=self.room_id)
            call.status = status
            if status == 'ended':
                call.ended_at = timezone.now()
                if call.started_at:
                    duration = (call.ended_at - call.started_at).total_seconds()
                    call.duration = int(duration)
            call.save()
        except VideoCall.DoesNotExist:
            pass
