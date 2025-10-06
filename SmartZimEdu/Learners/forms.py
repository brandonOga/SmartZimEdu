from django.contrib.auth.forms import UserCreationForm
from django import forms
from .models import Learner, Enrollment
from Catalog_Primary_School.models import Course
from .models import Review

class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = Learner
        fields = ('email', 'password1', 'password2')

class LearnerProfileForm(forms.ModelForm):
    class Meta:
        model = Learner
        fields = ['email', 'user_profile_image', 'first_name', 'last_name', 'phone_number', 'biography', 'grade_level']


class ReviewForm(forms.ModelForm):
    RATING_CHOICES = [(i, str(i)) for i in range(1, 6)]
    rating = forms.ChoiceField(choices=RATING_CHOICES, widget=forms.RadioSelect, initial=5)
    your_review = forms.CharField(widget=forms.Textarea(attrs={'rows': 3}))

    class Meta:
        model = Review
        fields = ['your_review', 'rating']