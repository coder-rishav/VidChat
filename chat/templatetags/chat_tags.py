from django import template

register = template.Library()


@register.simple_tag
def get_other_participant(room, user):
    """Get the other participant in a chat room"""
    return room.get_other_participant(user)
