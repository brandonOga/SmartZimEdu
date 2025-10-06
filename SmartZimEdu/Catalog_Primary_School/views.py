from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse, HttpResponseRedirect
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.template.loader import render_to_string
from .models import *
from .models import PrimarySchoolSubject, Course, Module, moduleTopic, moduleTopicLesson, Exercise, ExerciseQuestion,topicQuiz, topicQuizQuestion
from Catalog_High_School.models import HighSchoolSubject
from django.core.paginator import Paginator
from django.contrib import messages
from itertools import chain
from django.core.exceptions import ObjectDoesNotExist
from django.core import serializers
import json
from Learners.models import Learner, Enrollment, Review, CourseProgress, LessonProgress, ExerciseProgress, QuizProgress, ModuleProgress, TestProgress
from Learners.forms import ReviewForm
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.db.models import Avg
from django.utils import timezone
from django.db.models import Count
from django.views.decorators.http import require_POST
from django.db.models import Q



def index(request):
    context = {}
    return render(request, 'myPlatform/index.html', context)

def catalogPrimarySchool(request):

    popular_subjects = PrimarySchoolSubject.objects.all()[:3] # get the top 3 subjects in the database by enrollment

    all_subjects = PrimarySchoolSubject.objects.all().order_by('subject_name')

    popular_high_subjects = HighSchoolSubject.objects.all()[:3]  # get the three most popular high school subjects
    
    return render(request,'Catalog_Primary_School/catalog-primary-school.html', {'all_subjects': all_subjects, 'popular_subjects': popular_subjects, 'popular_high_subjects': popular_high_subjects})

def subjectSinglePost(request, slug):

    popular_subjects = PrimarySchoolSubject.objects.all()[:3] # get the top 3 subjects in the database by enrollment

    popular_high_subjects = HighSchoolSubject.objects.all()[:3]

    subject = PrimarySchoolSubject.objects.get(slug=slug)

    courses = Course.objects.filter(primary_school_subject = subject).order_by('course_name')

    # Create a list to store course details
    course_details = []

     # For each course, calculate the count of reviews, average rating, and progress
    for course in courses:
        reviews_count = Review.objects.filter(course=course).count()
        avg_rating = Review.objects.filter(course=course).aggregate(Avg('rating'))

         # Check if the user is authenticated and enrolled in the course
        if request.user.is_authenticated:
            is_enrolled = Enrollment.objects.filter(learner=request.user, course=course).exists()
            if is_enrolled:
                # Calculate the total number of lessons, quizzes, tests, and exercises
                total_lessons = moduleTopicLesson.objects.filter(module_topic__module__course=course).count()
                total_quizzes = topicQuiz.objects.filter(module_topic__module__course=course).count()
                total_tests = moduleTest.objects.filter(module__course=course).count()
                total_exercises = Exercise.objects.filter(module_topic_lesson__module_topic__module__course=course).count()

                # Calculate the number of completed lessons, exercises, quizzes, and tests
                completed_lessons = LessonProgress.objects.filter(learner=request.user, lesson__module_topic__module__course=course, completed=True).count()
                completed_exercises = ExerciseProgress.objects.filter(learner=request.user, exercise__module_topic_lesson__module_topic__module__course=course, completed=True).count()
                completed_quizzes = QuizProgress.objects.filter(learner=request.user, quiz__module_topic__module__course=course, completed=True).count()
                completed_tests = TestProgress.objects.filter(learner=request.user, test__module__course=course, completed=True).count()

                # Calculate the progress as a percentage
                total_items = total_lessons + total_quizzes + total_tests + total_exercises
                completed_items = completed_lessons + completed_exercises + completed_quizzes + completed_tests
                progress = (completed_items / total_items) * 100 if total_items > 0 else 0
            else:
                progress = None
        else:
            is_enrolled = False
            progress = None

        course_details.append({
            'course': course,
            'reviews_count': reviews_count,
            'avg_rating': avg_rating,
            'progress': progress,
            'is_enrolled': is_enrolled,
        })

    
    return render(request,'Catalog_Primary_School/subject-single-post.html', {
        'subject': subject, 
        'popular_subjects': popular_subjects, 
        'popular_high_subjects': popular_high_subjects,
        'courses': courses,
        'course_details': course_details,

        })
        

def courseSinglePost(request, subject_slug, course_slug):

    popular_subjects = PrimarySchoolSubject.objects.all()[:3] 

    popular_high_subjects = HighSchoolSubject.objects.all()[:3]

    subject = get_object_or_404(PrimarySchoolSubject, slug=subject_slug)

    course = get_object_or_404(Course, slug = course_slug, primary_school_subject = subject)

    reviews = Review.objects.filter(course=course)

    first_reviews = Review.objects.filter(course=course).select_related('learner')[:5]

    reviews_count = Review.objects.filter(course=course).count()

    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            existing_review = Review.objects.filter(learner=request.user, course=course).exists()
            if existing_review:
                messages.error(request, 'You have already reviewed this course.')
            else:
                review = form.save(commit=False)
                review.learner = request.user
                review.course = course
                review.save()
                messages.success(request, 'Your review has been submitted successfully!')
            return redirect('Catalog_Primary_School:course-single-post', subject_slug=subject_slug, course_slug=course_slug)
    else:
        form = ReviewForm()

    avg_rating = Review.objects.filter(course=course).aggregate(Avg('rating'))

    module = Module.objects.filter(course=course).prefetch_related('module_topic_set')


    enrollments = Enrollment.objects.filter(course=course).select_related('learner')[:5]

    enrollments_count = Enrollment.objects.filter(course=course).count()

    total_lessons = moduleTopicLesson.objects.filter(module_topic__module__course=course).count()

    total_modules = Module.objects.filter(course=course).count()

    total_quizzes = topicQuiz.objects.filter(module_topic__module__course=course).count()

    total_tests = moduleTest.objects.filter(module__course=course).count()

    total_exercises = Exercise.objects.filter(module_topic_lesson__module_topic__module__course=course).count()

    if request.user.is_authenticated:
        is_enrolled = Enrollment.objects.filter(learner=request.user, course=course).exists()
        try:
            learner = request.user
            course_progress = CourseProgress.objects.get(learner=learner, course=course)

            # Get the number of completed lessons, exercises, quizzes, and tests
            completed_lessons = LessonProgress.objects.filter(learner=request.user, lesson__module_topic__module__course=course, completed=True).count()
            completed_exercises = ExerciseProgress.objects.filter(learner=request.user, exercise__module_topic_lesson__module_topic__module__course=course, completed=True).count()
            completed_quizzes = QuizProgress.objects.filter(learner=request.user, quiz__module_topic__module__course=course, completed=True).count()
            completed_tests = TestProgress.objects.filter(learner=request.user, test__module__course=course, completed=True).count()

            # Calculate the progress as a percentage
            total_items = total_lessons + total_quizzes + total_tests + total_exercises
            completed_items = completed_lessons + completed_exercises + completed_quizzes + completed_tests
            progress = (completed_items / total_items) * 100 if total_items > 0 else 0

            course_progress.progress = progress
            course_progress.save()

        except CourseProgress.DoesNotExist:
            course_progress = None
            completed_lessons = None
            completed_exercises = None
            completed_quizzes = None
            completed_tests = None
            total_items = None
            completed_items = None
    else:
        is_enrolled = False
        course_progress = None
        completed_lessons = None
        completed_exercises = None
        completed_quizzes = None
        completed_tests = None
        total_items = None
        completed_items = None
        

    

    return render(request,'Catalog_Primary_School/course-single-post.html', {
        'subject': subject, 
        'course': course, 
        'popular_subjects': popular_subjects, 
        'popular_high_subjects': popular_high_subjects, 
        'module': module, 
        'is_enrolled': is_enrolled, 
        'enrollments_count': enrollments_count,
        'enrollments': enrollments,
        'form': form,
        'avg_rating': avg_rating,
        'reviews':reviews,
        'reviews_count':reviews_count,
        'first_reviews': first_reviews,
        'course_progress': course_progress,
        'completed_lessons': completed_lessons,
        'total_lessons': total_lessons,
        'total_modules': total_modules,
        'total_quizzes': total_quizzes,
        'total_tests': total_tests,
        'total_exercises': total_exercises,
        'completed_exercises': completed_exercises,
        'completed_quizzes': completed_quizzes,
        'completed_tests': completed_tests,
        'total_items': total_items,
        'completed_items': completed_items,
        
        })


def moduleSinglePost(request, subject_slug, course_slug, module_slug, topic_slug=None, quiz_slug=None):

    popular_subjects = PrimarySchoolSubject.objects.all()[:3]
    popular_high_subjects = HighSchoolSubject.objects.all()[:3]

    subject = get_object_or_404(PrimarySchoolSubject, slug=subject_slug)

    course = get_object_or_404(Course, slug = course_slug, primary_school_subject = subject)

    modules = Module.objects.filter(course = course)

    for module in modules:
        module.module_topics = moduleTopic.objects.filter(module=module)
        module.module_test = moduleTest.objects.filter(module=module)
        
        for module_topic in module.module_topics:
            module_topic.module_topic_lessons = moduleTopicLesson.objects.filter(module_topic=module_topic)
            for module_topic_lesson in module_topic.module_topic_lessons:
                exercises = Exercise.objects.filter(module_topic_lesson=module_topic_lesson)
                for exercise in exercises:
                    exercise_progress = ExerciseProgress.objects.filter(learner=request.user, exercise=exercise).first()
                    exercise.is_completed = exercise_progress.completed if exercise_progress else False
                module_topic_lesson.exercises = exercises
            module_topic.topic_quiz = topicQuiz.objects.filter(module_topic=module_topic)
        

    module_count = modules.count()
    



    return render(request, 'Catalog_Primary_School/module-single-post.html', {
        'modules':modules,
        'course':course,
        'subject': subject,
        'popular_subjects': popular_subjects,
        'popular_high_subjects': popular_high_subjects,
        'module_count':module_count,
        
    })

def lessonSinglePost(request, subject_slug, course_slug, module_slug,topic_slug,lesson_slug=None, quiz_slug =None):
    
    popular_subjects = PrimarySchoolSubject.objects.all()[:3]
    popular_high_subjects = HighSchoolSubject.objects.all()[:3]

    subject = get_object_or_404(PrimarySchoolSubject, slug=subject_slug)
    
    course = get_object_or_404(Course, slug = course_slug, primary_school_subject = subject)

    module = get_object_or_404(Module, slug=module_slug, course=course)

    topic = get_object_or_404(moduleTopic, slug=topic_slug)

    # Fetching next and previous topics based on the current topic's order
    next_topic = moduleTopic.objects.filter(module=module, order__gt=topic.order).order_by('order').first()
    previous_topic = moduleTopic.objects.filter(module=module, order__lt=topic.order).order_by('-order').first()
    

    lessons = moduleTopicLesson.objects.filter(module_topic=topic)
    for lesson in lessons:
        lesson.exercise = Exercise.objects.filter(module_topic_lesson=lesson)
        if request.user.is_authenticated:
            lesson_progress = LessonProgress.objects.filter(
                Q(learner=request.user) & Q(lesson=lesson)
            ).first()
            if lesson_progress and lesson_progress.completed:
                lesson.completed = True
            else:
                lesson.completed = False
        else:
            lesson.completed = False

    
    # Fetching next and previous lessons based on the current lesson's order
    if lesson_slug:
        current_lesson = get_object_or_404(moduleTopicLesson, slug=lesson_slug)
        next_lesson = moduleTopicLesson.objects.filter(module_topic=topic, order__gt=current_lesson.order).order_by('order').first()
        previous_lesson = moduleTopicLesson.objects.filter(module_topic=topic, order__lt=current_lesson.order).order_by('-order').first()
    else:
        current_lesson = next_lesson = previous_lesson = None


    return render(request, 'Catalog_Primary_School/lesson-single-post.html', {
            'subject':  subject,
            'popular_subjects': popular_subjects,
            'popular_high_subjects': popular_high_subjects, 
            'course': course,
            'module': module,
            'topic': topic,
            'lessons':lessons,
            'next_topic':next_topic,
            'previous_topic':previous_topic,
            'current_lesson': current_lesson,
            'next_lesson': next_lesson,
            'previous_lesson': previous_lesson,
            
        })

def ExerciseSinglePost(request, subject_slug, course_slug, module_slug, topic_slug, lesson_slug, exercise_slug):
    popular_subjects = PrimarySchoolSubject.objects.all()[:3]
    popular_high_subjects = HighSchoolSubject.objects.all()[:3]
    
    subject = get_object_or_404(PrimarySchoolSubject, slug=subject_slug)
    
    course = get_object_or_404(Course, slug=course_slug, primary_school_subject=subject)
    
    module = get_object_or_404(Module, slug=module_slug, course=course)
    
    topic = get_object_or_404(moduleTopic, slug=topic_slug, module=module)
    
    lesson = get_object_or_404(moduleTopicLesson, slug=lesson_slug, module_topic=topic)

    exercise = get_object_or_404(Exercise, slug=exercise_slug, module_topic_lesson=lesson)

    questions = ExerciseQuestion.objects.filter(exercise=exercise).order_by('question_number')
    
    return render(request, 'Catalog_Primary_School/exercise-single-post.html', {
        'subject': subject,
        'module': module,
        'topic': topic,
        'lesson': lesson,
        'popular_subjects': popular_subjects,
        'popular_high_subjects': popular_high_subjects,
        'exercise': exercise,
        'questions': questions,
    })





    

def topicQuizSinglePost(request, subject_slug, course_slug, module_slug, topic_slug, quiz_slug):
    popular_subjects = PrimarySchoolSubject.objects.all()[:3]
    popular_high_subjects = HighSchoolSubject.objects.all()[:3]
    
    subject = get_object_or_404(PrimarySchoolSubject, slug=subject_slug)
    
    course = get_object_or_404(Course, slug=course_slug, primary_school_subject=subject)
    
    module = get_object_or_404(Module, slug=module_slug, course=course)
    
    topic = get_object_or_404(moduleTopic, slug=topic_slug, module=module)

    quiz = get_object_or_404(topicQuiz, slug=quiz_slug, module_topic=topic)

    questions = topicQuizQuestion.objects.filter(topic_quiz=quiz).order_by('question_number')

    return render(request, 'Catalog_Primary_School/quiz-questions.html', {
        'subject':  subject,
        'module': module,
        'topic': topic,
        'course':course,
        'popular_subjects': popular_subjects,
        'popular_high_subjects': popular_high_subjects,
        'questions': questions
        
    })
      



def moduleTestSinglePost(request, subject_slug, course_slug, module_slug, test_slug):
    popular_subjects = PrimarySchoolSubject.objects.all()[:3]
    popular_high_subjects = HighSchoolSubject.objects.all()[:3]
    
    subject = get_object_or_404(PrimarySchoolSubject, slug=subject_slug)
    
    course = get_object_or_404(Course, slug=course_slug, primary_school_subject=subject)
    
    module = get_object_or_404(Module, slug=module_slug, course=course)

    test = get_object_or_404(moduleTest, slug=test_slug, module=module)

    questions = testQuestions.objects.filter(module_test=test).order_by('question_number')

    return render(request, 'Catalog_Primary_School/test-single-post.html', {
        'subject':  subject,
        'module': module,
        'test': test,
        'course':course,
        'popular_subjects': popular_subjects,
        'popular_high_subjects': popular_high_subjects,
        'questions': questions
        
    })



    

