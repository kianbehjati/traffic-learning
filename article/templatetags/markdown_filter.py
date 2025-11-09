from django import template
import markdown
from django.utils.safestring import mark_safe

register = template.Library()

@register.filter
def markdownify(text):
    """Converts Markdown text to HTML."""
    return mark_safe(markdown.markdown(text)) 