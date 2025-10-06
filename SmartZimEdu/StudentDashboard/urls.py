from . import views
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from StudentDashboard import views

app_name = 'StudentDashboard'

urlpatterns = [

    path('student-dashboard', views.studentDashboard, name='student-dashboard'),
    
   
    
]+static(settings.STATIC_URL, document_root=settings.STATIC_ROOT) + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

