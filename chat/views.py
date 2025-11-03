from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Q, Max
from .models import ChatRoom, Message


@login_required
def index(request):
    """Show all chat rooms for the current user"""
    chat_rooms = request.user.chat_rooms.all().annotate(
        last_message_time=Max('messages__timestamp')
    ).order_by('-last_message_time')
    
    return render(request, 'chat/index.html', {'chat_rooms': chat_rooms})


@login_required
def room(request, room_id):
    """Display a specific chat room"""
    chat_room = get_object_or_404(ChatRoom, id=room_id)
    
    # Check if user is a participant
    if request.user not in chat_room.participants.all():
        return redirect('chat:index')
    
    messages = chat_room.messages.all()
    
    # Mark messages as read
    Message.objects.filter(room=chat_room).exclude(sender=request.user).update(is_read=True)
    
    return render(request, 'chat/room.html', {
        'room': chat_room,
        'messages': messages,
    })


@login_required
def new_chat(request):
    """Create a new chat or redirect to existing one"""
    if request.method == 'POST':
        username = request.POST.get('username')
        try:
            other_user = User.objects.get(username=username)
            
            if other_user == request.user:
                return redirect('chat:index')
            
            # Check if a chat room already exists
            existing_room = ChatRoom.objects.filter(
                participants=request.user,
                is_group=False
            ).filter(participants=other_user).first()
            
            if existing_room:
                return redirect('chat:room', room_id=existing_room.id)
            
            # Create new chat room
            chat_room = ChatRoom.objects.create(
                name=f"{request.user.username} & {other_user.username}",
                is_group=False
            )
            chat_room.participants.add(request.user, other_user)
            
            return redirect('chat:room', room_id=chat_room.id)
            
        except User.DoesNotExist:
            pass
    
    users = User.objects.exclude(id=request.user.id)
    return render(request, 'chat/new_chat.html', {'users': users})


@login_required
def user_list(request):
    """List all users for starting a new chat"""
    users = User.objects.exclude(id=request.user.id)
    return render(request, 'chat/user_list.html', {'users': users})
