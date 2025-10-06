from . import views
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    
    path('student-sign-up', views.studentSignUp, name='student-sign-up'),
    path('student-login', views.studentLogin, name='student-login'),
    path('student-logout', views.studentLogout, name='student-logout'),
    path('update-profile', views.update_profile, name='update-profile'),
    path('enroll/<int:course_id>/', views.enroll_course, name='enroll'),
    path('course/<slug:subject_slug>/<slug:course_slug>/submit-review/', views.submit_review, name='submit_review'),
    path('mark_lesson_completed/<int:lesson_id>/', views.mark_lesson_completed, name='mark_lesson_completed'),
    path('mark_exercise_completed/<int:exercise_id>/', views.mark_exercise_completed, name='mark_exercise_completed'),
    path('mark_quiz_completed/<int:quiz_id>/', views.mark_quiz_completed, name='mark_quiz_completed'),
    path('mark_test_completed/<int:quiz_id>/', views.mark_test_completed, name='mark_test_completed'),
    
]+static(settings.STATIC_URL, document_root=settings.STATIC_ROOT) + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)