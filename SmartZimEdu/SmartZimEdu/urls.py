
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('myPlatform.urls')),
    path('', include('StudentDashboard.urls')),
    path('catalog-primary-school/', include('Catalog_Primary_School.urls')),
    path('catalog-high-school/', include('Catalog_High_School.urls')),
    path('', include('Learners.urls')),

]
