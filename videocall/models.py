from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class VideoCall(models.Model):
    CALL_STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
        ('ended', 'Ended'),
        ('missed', 'Missed'),
    ]
    
    caller = models.ForeignKey(User, on_delete=models.CASCADE, related_name='outgoing_calls')
    receiver = models.ForeignKey(User, on_delete=models.CASCADE, related_name='incoming_calls')
    room_id = models.CharField(max_length=255, unique=True)
    status = models.CharField(max_length=20, choices=CALL_STATUS_CHOICES, default='pending')
    started_at = models.DateTimeField(default=timezone.now)
    ended_at = models.DateTimeField(null=True, blank=True)
    duration = models.IntegerField(null=True, blank=True)  # in seconds
    
    def __str__(self):
        return f"Call from {self.caller.username} to {self.receiver.username}"
    
    class Meta:
        ordering = ['-started_at']
