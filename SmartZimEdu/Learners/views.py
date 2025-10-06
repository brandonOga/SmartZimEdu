from django.shortcuts import render, redirect
from django.shortcuts import get_object_or_404
from .forms import CustomUserCreationForm
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import authenticate, login
from django.contrib.auth import logout
from .forms import LearnerProfileForm
from .models import Learner, Enrollment, Review, LessonProgress, ExerciseProgress, QuizProgress, ModuleProgress, CourseProgress, TestProgress
from Catalog_Primary_School.models import PrimarySchoolSubject,  Course, Module, moduleTopic, moduleTopicLesson, Exercise, ExerciseQuestion, topicQuiz, topicQuizQuestion, moduleTest, testQuestions
from django.contrib.auth.decorators import login_required
from .forms import ReviewForm
from django.utils import timezone
from django.db.models import Count

def studentSignUp(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created successfully.')
            return redirect('student-login')
        else:
            if 'email' in form.errors:
                messages.error(request, 'Email is already taken.')
            if 'password2' in form.errors:
                messages.error(request, 'Passwords do not match.')
    else:
        form = CustomUserCreationForm()
    return render(request, 'Learners/student-sign-up.html', {'form': form})

def studentLogin(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('StudentDashboard:student-dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'Learners/student-login.html', {'form': form})

def studentLogout(request):
    logout(request)
    return redirect('index')

def update_profile(request):
    if request.method == 'POST':
        form = LearnerProfileForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
    else:
        form = LearnerProfileForm(instance=request.user)
    return render(request, 'Learners/update-profile.html', {'form': form})


def enroll_course(request, course_id):
    if request.user.is_authenticated:
        learner = Learner.objects.get(email=request.user.email)
        course = Course.objects.get(id = course_id)
        
        # Check if the enrollment already exists
        enrollment_exists = Enrollment.objects.filter(learner=learner, course=course).exists()

        # Only create a new enrollment if it does not exist
        if not enrollment_exists:
            Enrollment.objects.create(learner=learner, course=course)
            messages.success(request, f'You have successfully enrolled into {course.course_name}')

        # Get the first module of the course
        module = Module.objects.filter(course=course).first()

        return redirect('Catalog_Primary_School:module-single-post', subject_slug=course.primary_school_subject.slug, course_slug=course.slug, module_slug=module.slug)
    else:
        return redirect('student-login')
    



def submit_review(request, subject_slug, course_slug):
    course = get_object_or_404(Course, slug=course_slug)

    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.learner = request.user
            review.course = course
            review.save()
            messages.success(request, 'Your review has been submitted successfully!')
            return redirect('Catalog_Primary_School:course-single-post', subject_slug=subject_slug, course_slug=course_slug)
    else:
        form = ReviewForm()

    return render(request, 'course_single_post.html', {'form': form})



def mark_lesson_completed(request, lesson_id):
    lesson = get_object_or_404(moduleTopicLesson, id=lesson_id)
    learner = request.user

    lesson_progress, created = LessonProgress.objects.get_or_create(
        learner=learner, lesson=lesson,
        defaults={'completed': True, 'last_accessed': timezone.now()}
    )
    if not created and not lesson_progress.completed:
        lesson_progress.completed = True
        lesson_progress.last_accessed = timezone.now()
        lesson_progress.save()

    update_course_progress(learner, lesson.module_topic.module.course)

    return redirect('Catalog_Primary_School:lesson-single-post',subject_slug=lesson.module_topic.module.course.primary_school_subject.slug, course_slug=lesson.module_topic.module.course.slug, module_slug = lesson.module_topic.module.slug, topic_slug=lesson.module_topic.slug, lesson_slug=lesson.slug)


def mark_exercise_completed(request, exercise_id):
    exercise = get_object_or_404(Exercise, id=exercise_id)
    learner = request.user

    exercise_progress, created = ExerciseProgress.objects.get_or_create(
        learner=learner, exercise=exercise,
        defaults={'completed': True, 'last_accessed': timezone.now()}
    )
    if not created and not exercise_progress.completed:
        exercise_progress.completed = True
        exercise_progress.last_accessed = timezone.now()
        exercise_progress.save()

    update_course_progress(learner, exercise.module_topic_lesson.module_topic.module.course)

    return redirect('Catalog_Primary_School:exercise-single-post',subject_slug=exercise.module_topic_lesson.module_topic.module.course.primary_school_subject.slug, course_slug=exercise.module_topic_lesson.module_topic.module.course.slug, module_slug = exercise.module_topic_lesson.module_topic.module.slug, topic_slug=exercise.module_topic_lesson.module_topic.slug, lesson_slug=exercise.module_topic_lesson.slug, exercise_slug=exercise.slug)


def mark_quiz_completed(request, quiz_id):
    quiz = get_object_or_404(topicQuiz, id=quiz_id)
    learner = request.user

    quiz_progress, created = QuizProgress.objects.get_or_create(
        learner=learner, quiz=quiz,
        defaults={'completed': True, 'last_accessed': timezone.now()}
    )
    if not created and not quiz_progress.completed:
        quiz_progress.completed = True
        quiz_progress.last_accessed = timezone.now()
        quiz_progress.save()

    update_course_progress(learner, quiz.module_topic.module.course)

    return redirect('Catalog_Primary_School:quiz-questions',subject_slug=quiz.module_topic.module.course.primary_school_subject.slug, course_slug=quiz.module_topic.module.course.slug, module_slug = quiz.module_topic.module.slug, topic_slug=quiz.module_topic.slug, quiz_slug=quiz.slug)

def mark_test_completed(request, test_id):
    test = get_object_or_404(moduleTest, id=test_id)
    learner = request.user

    test_progress, created = TestProgress.objects.get_or_create(
        learner=learner, test=test,
        defaults={'completed': True, 'last_accessed': timezone.now()}
    )
    if not created and not test_progress.completed:
        test_progress.completed = True
        test_progress.last_accessed = timezone.now()
        test_progress.save()

    update_course_progress(learner, test.module.course)

    return redirect('test-single-post', test_slug=test.slug)


def update_course_progress(learner, course):
    # Get the total number of lessons, exercises, quizzes, and tests in the course
    total_items = moduleTopicLesson.objects.filter(module_topic__module__course=course).count() + \
                  Exercise.objects.filter(module_topic_lesson__module_topic__module__course=course).count() + \
                  topicQuiz.objects.filter(module_topic__module__course=course).count() + \
                  moduleTest.objects.filter(module__course=course).count()

    # Get the number of completed lessons, exercises, quizzes, and tests
    completed_items = LessonProgress.objects.filter(learner=learner, completed=True, lesson__module_topic__module__course=course).count() + \
                      ExerciseProgress.objects.filter(learner=learner, completed=True, exercise__module_topic_lesson__module_topic__module__course=course).count() + \
                      QuizProgress.objects.filter(learner=learner, completed=True, quiz__module_topic__module__course=course).count() + \
                      TestProgress.objects.filter(learner=learner, completed=True, test__module__course=course).count()

    # Calculate the progress as a percentage
    progress = (completed_items / total_items) * 100 if total_items > 0 else 0

    # Update the course progress
    CourseProgress.objects.update_or_create(
        learner=learner, course=course,
        defaults={'progress': progress, 'last_accessed': timezone.now()}
    )




    