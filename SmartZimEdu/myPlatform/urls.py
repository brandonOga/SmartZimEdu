from . import views
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from myPlatform import views

urlpatterns = [

    path('', views.index, name='index'),
    path('donate', views.donate, name='donate'),
    path('about', views.about, name='about'),
    path('terms-of-use', views.termsOfUse, name='terms-of-use'),
    path('privacy-policy', views.privacyPolicy, name='privacy-policy'),
   
    
]+static(settings.STATIC_URL, document_root=settings.STATIC_ROOT) + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

