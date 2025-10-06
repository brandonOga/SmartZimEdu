from django import template

register = template.Library()

@register.filter
def round(value):
    return round(value)

@register.filter
def to_int(value):
    return int(value)

@register.filter
def subtract(value, arg):
    return value - arg