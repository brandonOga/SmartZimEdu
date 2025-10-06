from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from .models import *
from .models import HighSchoolSubject, FormLevel, subjectModule, moduleTopic, moduleTopicLesson, LessonPracticeQuestion,  moduleQuizzes, moduleTest
from Catalog_Primary_School.models import PrimarySchoolSubject



def catalogHighSchool(request):

    popular_subjects = PrimarySchoolSubject.objects.all()[:3]

    popular_high_subjects = HighSchoolSubject.objects.all()[:3] # get the top 3 subjects in the database by enrollment

    all_subjects = HighSchoolSubject.objects.all().order_by('subjectName')[:3]
    
    return render(request,'Catalog_High_School/catalog-high-school.html', {'all_subjects': all_subjects, 'popular_high_subjects': popular_high_subjects, 'popular_subjects': popular_subjects})

def subjectSinglePost(request, slug):

    popular_subjects = PrimarySchoolSubject.objects.all()[:3] # get the top 3 subjects in the database by enrollment

    popular_high_subjects = HighSchoolSubject.objects.all()[:3]

    subject = HighSchoolSubject.objects.get(slug=slug)

    form_level = FormLevel.objects.filter(subject = subject)

    return render(request,'Catalog_high_School/subject-single-post.html', {'subject': subject, 'form_level':form_level, 'popular_subjects': popular_subjects, 'popular_high_subjects': popular_high_subjects})

