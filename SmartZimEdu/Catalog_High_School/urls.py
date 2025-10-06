from . import views
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from Catalog_High_School import views


app_name = 'Catalog_High_School'

urlpatterns = [
    path('', views.catalogHighSchool, name='catalog-high-school'),
    path('<slug:slug>', views.subjectSinglePost, name='subject-single-post'),
    
]+static(settings.STATIC_URL, document_root=settings.STATIC_ROOT) + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

