from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Learner, Enrollment, Review
from Catalog_Primary_School.models import Course

class EnrollmentInline(admin.TabularInline):
    model = Enrollment
    extra = 0  # Number of extra forms to display

class CustomUserAdmin(UserAdmin):
    model = Learner
    list_display = ('email', 'first_name', 'last_name', 'is_learner', 'is_staff')
    search_fields = ('email', 'first_name', 'last_name', 'grade_level')
    readonly_fields = ('date_joined', 'last_login')
    ordering = ('email',)

    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Personal Info', {'fields': ('user_profile_image','first_name', 'last_name', 'grade_level', 'phone_number', 'biography')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser')}),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
    )

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'first_name', 'last_name', 'grade_level', 'password1', 'password2', 'is_active', 'is_staff', 'is_superuser')}
        ),
    )

    inlines = [
        EnrollmentInline,
    ]

class CourseAdmin(admin.ModelAdmin):
    inlines = [
        EnrollmentInline,
    ]

class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('learner', 'course', 'date_enrolled')
    list_filter = ('course',)
    search_fields = ('learner__email', 'course__course_name')

admin.site.register(Enrollment, EnrollmentAdmin)
admin.site.register(Learner, CustomUserAdmin)
admin.site.unregister(Course)  # Unregister the existing admin view for Course
admin.site.register(Course, CourseAdmin)  # Register the new admin view
admin.site.register(Review)