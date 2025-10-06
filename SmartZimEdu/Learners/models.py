from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.db import models
from django.conf import settings
from django.utils import timezone
from Catalog_Primary_School.models import  Course, Module, moduleTopic, moduleTopicLesson, Exercise, ExerciseQuestion, topicQuiz, topicQuizQuestion, moduleTest, testQuestions

class LearnerAccountManager(BaseUserManager):
    def create_user(self, email, password, **extra_fields):
        if not email:
            raise ValueError('The Email field must be set')
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')
        if extra_fields.get('is_learner') is not True:
            raise ValueError('Superuser must have is_learner=True.')

        return self.create_user(email, password, **extra_fields)

class Learner(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField(unique=True)
    user_profile_image = models.ImageField(upload_to='static/Images', null=True, blank=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    phone_number = models.CharField(max_length=20, null=True, blank=True)
    biography = models.TextField(max_length=500, null=True, blank=True)

    LEVEL_CHOICES = (
        ('-select-', '-select-'),
         ('1st grade', '1st grade'),
        ('2nd grade', '2nd grade'),
        ('3rd grade', '3rd grade'),
        ('4th grade', '4th grade'),
        ('5th grade', '5th grade'),
        ('6th grade', '6th grade'),
        ('7th grade', '7th grade'),
        ('form 1', 'form 1'),
        ('form 2', 'form 2'),
        ('form 3', 'form 3'),
        ('form 4', 'form 4'),
        ('form 5', 'form 5'),
        ('form 6', 'form 6'),        
    )

    grade_level =  models.CharField(max_length=20, choices= LEVEL_CHOICES, default='draft')
    

    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    is_learner = models.BooleanField(default=True)
    date_joined = models.DateTimeField(auto_now_add=True)
    last_login = models.DateTimeField(auto_now=True)

    objects = LearnerAccountManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['first_name', 'last_name', 'grade_level']

    def __str__(self):
        return self.email
    

class Enrollment(models.Model):
    learner = models.ForeignKey(Learner, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    date_enrolled = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('learner', 'course')
    
    def __str__(self):
        return f"{self.learner.email} enrolled in {self.course.course_name}"
    

class Review(models.Model):
    RATING_CHOICES = [(i, str(i)) for i in range(1, 6)]  # Ratings from 1 to 5

    learner = models.ForeignKey(Learner, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    your_review = models.TextField()
    rating = models.IntegerField(choices=RATING_CHOICES)
    date_posted = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('learner', 'course')  # Each learner can review a course only once

    def __str__(self):
        return f"Review of {self.course.course_name} by {self.learner.email}"
    



class LessonProgress(models.Model):
    learner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    lesson = models.ForeignKey(moduleTopicLesson, on_delete=models.CASCADE)
    completed = models.BooleanField(default=False)
    last_accessed = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.learner.email} - {self.lesson.lesson_title} - Completed: {self.completed}"

class ExerciseProgress(models.Model):
    learner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    exercise = models.ForeignKey(Exercise, on_delete=models.CASCADE)
    completed = models.BooleanField(default=False)
    last_accessed = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.learner.email} - {self.exercise.exercise_name} - Completed: {self.completed}"

class QuizProgress(models.Model):
    learner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    quiz = models.ForeignKey(topicQuiz, on_delete=models.CASCADE)
    completed = models.BooleanField(default=False)
    last_accessed = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.learner.email} - {self.quiz.topic_quiz_name} - Completed: {self.completed}"
    
class TestProgress(models.Model):
    learner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    test = models.ForeignKey(moduleTest, on_delete=models.CASCADE)
    completed = models.BooleanField(default=False)
    last_accessed = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.learner.email} - {self.test.module_test_name} - Completed: {self.completed}"

class ModuleProgress(models.Model):
    learner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    module = models.ForeignKey(Module, on_delete=models.CASCADE)
    progress = models.FloatField(default=0.0)
    last_accessed = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.learner.email} - {self.module.module_name} - Progress: {self.progress}%"

class CourseProgress(models.Model):
    learner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    progress = models.FloatField(default=0.0)
    last_accessed = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.learner.email} - {self.course.course_name} - Progress: {self.progress}%"





