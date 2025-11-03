from django.contrib import admin
from .models import Profile


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone_number', 'is_online', 'last_seen')
    list_filter = ('is_online',)
    search_fields = ('user__username', 'phone_number')
