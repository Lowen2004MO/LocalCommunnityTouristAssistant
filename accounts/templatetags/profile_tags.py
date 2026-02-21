from django import template
from django.utils.html import format_html

register = template.Library()


@register.simple_tag
def user_status(user):
    """Return the contribution level name for a user.

    :param user: User instance to evaluate.
    :return: Contribution level name or default label.
    :rtype: str
    """
    contribution = getattr(user, "contribution", None)
    if contribution:
        return contribution.level_name
    return "New Explorer"


@register.simple_tag
def user_badge(user):
    """Return a HTML badge snippet for the user's contribution level.

    :param user: User instance to evaluate.
    :return: Safe HTML badge markup.
    :rtype: SafeString
    """
    contribution = getattr(user, "contribution", None)
    if not contribution:
        return format_html('<span class="badge text-bg-secondary ms-1">New Explorer</span>')
    return format_html(
        '<span class="badge text-bg-{} ms-1">{}</span>',
        contribution.level_badge_class,
        contribution.level_name,
    )
