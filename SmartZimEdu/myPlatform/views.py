from django.shortcuts import render
from .models import *
from .models import OurTeam
from Catalog_Primary_School.models import PrimarySchoolSubject
from Catalog_High_School.models import HighSchoolSubject
from Learners.forms import CustomUserCreationForm


def index(request):

    popular_subjects = PrimarySchoolSubject.objects.all() 

    popular_high_subjects = HighSchoolSubject.objects.all()

    testimonialz = Testimonial.objects.all().order_by('id')[:3]

    form = CustomUserCreationForm()

    return render(request, 'myPlatform/index.html', {'popular_subjects': popular_subjects, 'popular_high_subjects': popular_high_subjects, 'testimonialz' : testimonialz, 'form': form})

def donate(request):


    
    popular_subjects = PrimarySchoolSubject.objects.all()[:3] # get the top 3 subjects in the database by enrollment

    popular_high_subjects = HighSchoolSubject.objects.all()[:3]

    return render(request, 'myPlatform/donate.html', {'popular_subjects': popular_subjects, 'popular_high_subjects': popular_high_subjects})

def about(request):
    
    popular_subjects = PrimarySchoolSubject.objects.all()[:3] # get the top 3 subjects in the database by enrollment

    popular_high_subjects = HighSchoolSubject.objects.all()[:3]

    teammembers = OurTeam.objects.all().order_by('order')

    

    return render(request, 'myPlatform/about.html', {'popular_subjects': popular_subjects, 'popular_high_subjects': popular_high_subjects, 'teammembers':teammembers})


def termsOfUse(request):
    
    popular_subjects = PrimarySchoolSubject.objects.all()[:3] # get the top 3 subjects in the database by enrollment

    popular_high_subjects = HighSchoolSubject.objects.all()[:3]

    return render(request, 'myPlatform/terms-of-use.html', {'popular_subjects': popular_subjects, 'popular_high_subjects': popular_high_subjects})

def privacyPolicy(request):
    
    popular_subjects = PrimarySchoolSubject.objects.all()[:3] # get the top 3 subjects in the database by enrollment

    popular_high_subjects = HighSchoolSubject.objects.all()[:3]

    return render(request, 'myPlatform/privacy-policy.html', {'popular_subjects': popular_subjects, 'popular_high_subjects': popular_high_subjects})
 


