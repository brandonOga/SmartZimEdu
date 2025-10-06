from . import views
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from Catalog_Primary_School import views



app_name = 'Catalog_Primary_School'

urlpatterns = [
    path('', views.catalogPrimarySchool, name='catalog-primary-school'),
    path('<slug:slug>', views.subjectSinglePost, name='subject-single-post'),
    path('<slug:subject_slug>/<slug:course_slug>/', views.courseSinglePost, name='course-single-post'),
    path('<slug:subject_slug>/<slug:course_slug>/<slug:module_slug>/', views.moduleSinglePost, name='module-single-post'),
    path('<slug:subject_slug>/<slug:course_slug>/<slug:module_slug>/test/<slug:test_slug>/', views.moduleTestSinglePost, name='test-single-post'),
    path('<slug:subject_slug>/<slug:course_slug>/<slug:module_slug>/topic/<slug:topic_slug>/', views.lessonSinglePost, name='lesson-single-post'),
    path('<slug:subject_slug>/<slug:course_slug>/<slug:module_slug>/topic/<slug:topic_slug>/<slug:lesson_slug>', views.lessonSinglePost, name='lesson-single-post'),
    path('<slug:subject_slug>/<slug:course_slug>/<slug:module_slug>/topic/<slug:topic_slug>/<slug:lesson_slug>/<slug:exercise_slug>', views.ExerciseSinglePost, name='exercise-single-post'),
    path('<slug:subject_slug>/<slug:course_slug>/<slug:module_slug>/topic/<slug:topic_slug>/<slug:quiz_slug>/', views.topicQuizSinglePost, name='quiz-questions')
    
    
    

    
]+static(settings.STATIC_URL, document_root=settings.STATIC_ROOT) + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

