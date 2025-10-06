from django.db import models
from django.urls import reverse
from django.template.defaultfilters import slugify
from django.core.validators import FileExtensionValidator
from django.utils.duration import duration_string
from django.contrib.auth.models import User
from datetime import timedelta

# Create your models here.

class PrimarySchoolSubject(models.Model):
    subject_name = models.CharField(max_length=100)
    short_description = models.TextField()
    slug = models.SlugField(null=True, blank = True, unique=True)
    subject_thumbnail = models.ImageField(upload_to='static/Images', blank=True, null=True)
    featured_image =  models.FileField(upload_to="static/Images",blank=True, null=True, validators=[FileExtensionValidator(['pdf', 'doc', 'svg', 'png', 'jpg', 'jpeg', 'gif'])])
    subject_icon = models.CharField(max_length=100)
    
    def __str__(self):
        return self.subject_name

    def get_absolute_url(self):
        return reverse('subject-single-post', kwargs={'slug': self.slug})
    
    

   

class Course(models.Model):
    primary_school_subject = models.ForeignKey(PrimarySchoolSubject, on_delete=models.CASCADE, null=True)
    course_name = models.CharField(max_length=100)
    course_description = models.TextField()
    featured_image = models.ImageField(upload_to='static/Images', blank=True, null=True)
    slug = models.SlugField(null=True, blank = True, unique=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
       ordering = ['order']
  

    def __str__(self):
        return f"{self.course_name} - {self.primary_school_subject.subject_name}"
    
    def get_absolute_url(self):
        return reverse('course-single-post', kwargs={'subject_slug': self.primary_school_subject.slug, 'course_slug': self.slug})
        
    def save(self, *args, **kwargs): # new
      if not self.slug:
          self.slug = slugify(self.course_name)
      return super().save(*args, **kwargs)
    
    

class Module(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, null=True)
    module_name = models.CharField(max_length=100)
    slug = models.SlugField(null=True, blank = True, unique=True)
    order = models.PositiveIntegerField(default=0) 
    module_description = models.TextField()
    module_objectives = models.TextField(null=True, blank = True,)
    
    class Meta:
       ordering = ['order']
   
    def __str__(self):
        if self.course is not None:
            return f"{self.module_name} - {self.course.course_name} - {self.course.primary_school_subject.subject_name}"
        else:
            return f"{self.module_name} - Course not assigned"
        
    def get_absolute_url(self):
        return reverse('module-single-post', kwargs={'course_slug': self.course.slug, 'module_slug': self.slug})

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.module_name)
        return super().save(*args, **kwargs)


class moduleTopic(models.Model):
    module = models.ForeignKey(Module, on_delete=models.CASCADE, null=True, related_name='module_topic_set')
    topic_name = models.CharField(max_length=100)
    order = models.PositiveIntegerField(default=0)
    slug = models.SlugField(null=True, blank = True, unique=True)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.topic_name} - {self.module.module_name} - {self.module.course.course_name} - {self.module.course.primary_school_subject.subject_name}"

    def get_absolute_url(self):
        return reverse('topic-single-post', kwargs={'module_slug': self.module.slug, 'topic_slug': self.slug})
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.topic_name)
        return super().save(*args, **kwargs)

class moduleTopicLesson(models.Model):
    module_topic = models.ForeignKey(moduleTopic, on_delete=models.CASCADE, null=True,  related_name='module_topic_lesson_set')
    order = models.PositiveIntegerField(default=0)
    lesson_title = models.CharField(blank=True, max_length=100)
    slug = models.SlugField(null=True, blank = True, unique=True)
    text_Lesson_content = models.TextField(blank=True)
    video_Lesson_url = models.URLField(blank=True)

    ICON_CHOICES = (
        ('-select-', '-select-'),
         ('slideshow', 'slideshow'),
        ('article', 'article'),
    )
    
    lesson_icon = models.CharField(max_length=20, choices= ICON_CHOICES, default='draft')

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.lesson_title} - {self.module_topic.topic_name} - {self.module_topic.module.module_name} - {self.module_topic.module.course.course_name} - {self.module_topic.module.course.primary_school_subject.subject_name}"
    

    def get_absolute_url(self):
        return reverse("lesson-single-post",  kwargs={'topic_slug': self.module_topic.slug, 'lesson_slug': self.slug})
    
    def save(self, *args, **kwargs):
        # Assigns a unique slug if none is provided.
        if not self.slug:
            self.slug = slugify(self.lesson_title) + "-" + str(self.id)
        
        return super().save(*args, **kwargs)
    
    

class Exercise(models.Model):
    module_topic_lesson = models.ForeignKey(moduleTopicLesson, on_delete=models.CASCADE, null=True)
    exercise_name = models.CharField(max_length=100)
    slug = models.SlugField(null=True, blank = True, unique=True)
    description = models.TextField()
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']
        
    
    def __str__(self):
        return f"{self.exercise_name} - {self.module_topic_lesson.module_topic.topic_name} - {self.module_topic_lesson.module_topic.module.module_name} - {self.module_topic_lesson.module_topic.module.course.course_name} - {self.module_topic_lesson.module_topic.module.course.primary_school_subject.subject_name}"

    def get_absolute_url(self):
        return reverse('lesson-single-post', kwargs={
            'subject_slug': self.module_topic_lesson.module_topic.module.course.primary_school_subject.slug,
            'course_slug': self.module_topic_lesson.module_topic.module.course.slug,
            'module_slug': self.module_topic_lesson.module_topic.module.slug,
            'topic_slug': self.module_topic_lesson.module_topic.slug,
            'lesson_slug': self.module_topic_lesson.slug,
            'exercise_slug': self.slug
        })
    def save(self, *args, **kwargs): # new
      if not self.slug:
          self.slug = slugify(self.quiz_name)
      return super().save(*args, **kwargs)


class ExerciseQuestion(models.Model):
    exercise = models.ForeignKey(Exercise, on_delete=models.CASCADE, related_name='questions')
    question_number = models.PositiveIntegerField(default=0)
    question_text = models.TextField()
    question_image = models.ImageField(upload_to='static/Images', blank=True, null=True)
    option_1 = models.CharField(max_length=100)
    option_2 = models.CharField(max_length=100)
    option_3 = models.CharField(max_length=100)
    option_4 = models.CharField(max_length=100)
    correct_answer = models.CharField(max_length=50)
    explanation = models.TextField(null=True, blank=True)
    

    class Meta:
        ordering = ['question_number']

    def __str__(self):
        return f"{self.question_text}" 
    
    def check_answer(self, answer):
        return self.correct_answer == answer




class topicQuiz(models.Model):
    module_topic = models.ForeignKey(moduleTopic, on_delete=models.CASCADE, null=True)
    topic_quiz_name = models.CharField(max_length=100)
    slug = models.SlugField(null=True, blank = True, unique=True)
    description = models.TextField()
    order = models.PositiveIntegerField(default=0)
    instructions = models.TextField(null=True, blank=True)
    quiz_duration = models.DurationField(default=timedelta(minutes=30))
    
    class Meta :
        ordering = ['order']
    
    def __str__(self):
        return f"{self.topic_quiz_name} - {self.module_topic.topic_name} - {self.module_topic.module.module_name} - {self.module_topic.module.course.course_name} - {self.module_topic.module.course.primary_school_subject.subject_name}" 
    
    def save(self, *args, **kwargs): # new
        print(f"topic_quiz_name: {self.topic_quiz_name}")
        if not self.slug:
            self.slug = slugify(self.topic_quiz_name)
        print(f"slug: {self.slug}")
        return super().save(*args, **kwargs)
    
    def get_absolute_url(self):
        return reverse('topic-quiz-single-post', kwargs={
            'subject_slug': self.module_topic.module.course.primary_school_subject.slug,
            'course_slug': self.module_topic.module.course.slug,
            'module_slug': self.module_topic.module.slug,
            'topic_slug': self.module_topic.slug,
            'quiz_slug': self.slug
            })
    
    def get_duration_display(self):
        return duration_string(self.quiz_duration)
    
    
    
class topicQuizQuestion(models.Model):
    topic_quiz = models.ForeignKey(topicQuiz, on_delete=models.CASCADE, related_name='topic_questions')
    question_number = models.PositiveIntegerField(default=0)
    question_text = models.TextField()
    question_image = models.ImageField(upload_to='static/Images', blank=True, null=True)
    option_1 = models.CharField(max_length=100)
    option_2 = models.CharField(max_length=100)
    option_3 = models.CharField(max_length=100)
    option_4 = models.CharField(max_length=100)
    correct_answer = models.CharField(max_length=50)
    explanation = models.TextField(null=True, blank=True)

    class Meta:
        ordering = ['question_number']

    def __str__(self):
        return f"{self.question_text}"


class moduleTest(models.Model):
    module = models.ForeignKey(Module, on_delete=models.CASCADE, null=True)
    test_name = models.CharField(max_length=100)
    slug = models.SlugField(null=True, blank = True, unique=True)
    description = models.TextField()
    order = models.PositiveIntegerField(default=0)
    instructions = models.TextField(null=True, blank=True)
    test_duration = models.DurationField(default=timedelta(minutes=30))
    
    class Meta :
        ordering = ['order']
    
    def __str__(self):
        return f"{self.test_name} - {self.module.module_name} - {self.module.course.course_name} - {self.module.course.primary_school_subject.subject_name}" 
    
    def save(self, *args, **kwargs): # new
        print(f"test_name: {self.test_name}")
        if not self.slug:
            self.slug = slugify(self.test_name)
        print(f"slug: {self.slug}")
        return super().save(*args, **kwargs)
    
    def get_absolute_url(self):
        return reverse('module-test-single-post', kwargs={
            'subject_slug': self.module.course.primary_school_subject.slug,
            'course_slug': self.module.course.slug,
            'module_slug': self.module.slug,
            'test_slug': self.slug
            })
    
    def get_duration_display(self):
        return duration_string(self.test_duration)

class testQuestions(models.Model):
    module_test = models.ForeignKey(moduleTest, on_delete=models.CASCADE, related_name='test_questions')
    question_number = models.PositiveIntegerField(default=0)
    question_text = models.TextField()
    question_image = models.ImageField(upload_to='static/Images', blank=True, null=True)
    option_1 = models.CharField(max_length=100)
    option_2 = models.CharField(max_length=100)
    option_3 = models.CharField(max_length=100)
    option_4 = models.CharField(max_length=100)
    correct_answer = models.CharField(max_length=50)
    explanation = models.TextField(null=True, blank=True)

    class Meta:
        ordering = ['question_number']

    def __str__(self):
        return f"{self.question_text}"                                                                                 