from django import forms
from .models import Exercise, ExerciseQuestion


class AnswerForm(forms.Form):
    answer = forms.CharField(max_length=100, label='Your Answer')