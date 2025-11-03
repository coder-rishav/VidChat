from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import VideoCall
import uuid


@login_required
def call_user(request, username):
    """Initiate a video call to a user"""
    receiver = get_object_or_404(User, username=username)
    
    if receiver == request.user:
        return redirect('chat:index')
    
    # Create a unique room ID
    room_id = str(uuid.uuid4())
    
    # Create video call record
    video_call = VideoCall.objects.create(
        caller=request.user,
        receiver=receiver,
        room_id=room_id,
        status='pending'
    )
    
    return redirect('videocall:room', room_id=room_id)


@login_required
def call_room(request, room_id):
    """Video call room"""
    video_call = get_object_or_404(VideoCall, room_id=room_id)
    
    # Check if user is part of the call
    if request.user not in [video_call.caller, video_call.receiver]:
        return redirect('chat:index')
    
    is_caller = request.user == video_call.caller
    
    return render(request, 'videocall/room.html', {
        'room_id': room_id,
        'video_call': video_call,
        'is_caller': is_caller,
    })


@login_required
def call_history(request):
    """Show call history for the user"""
    outgoing_calls = request.user.outgoing_calls.all()
    incoming_calls = request.user.incoming_calls.all()
    
    return render(request, 'videocall/history.html', {
        'outgoing_calls': outgoing_calls,
        'incoming_calls': incoming_calls,
    })
