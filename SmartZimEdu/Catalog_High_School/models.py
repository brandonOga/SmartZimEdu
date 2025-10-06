from django.db import models
from django.urls import reverse
from django.template.defaultfilters import slugify
from django.core.validators import FileExtensionValidator


# Create your models here.
class HighSchoolSubject(models.Model):
    subjectName = models.CharField(max_length=100)
    shortDescription = models.TextField()
    slug = models.SlugField(null=True, blank = True, unique=True)
    subjectThumbnail = models.ImageField(upload_to='static/Images', blank=True, null=True)
    featuredImage =  models.FileField(upload_to="static/Images",blank=True, null=True, validators=[FileExtensionValidator(['pdf', 'doc', 'svg', 'png', 'jpg', 'jpeg', 'gif'])])
    subjectIcon = models.CharField(max_length=100)
    enrollments = models.IntegerField(default=0)
    
    def __str__(self):
        return self.subjectName

    
    def get_absolute_url(self):
        return reverse('subject-single-post', kwargs={'slug': self.slug})

class FormLevel(models.Model):
    form_level = models.CharField(max_length=100)
    formDescription = models.TextField()
    subject = models.ForeignKey(HighSchoolSubject, on_delete=models.CASCADE, null=True)
    slug = models.SlugField(null=True, blank = True, unique=True)

    
    def __str__(self):
        return f"{self.form_level} - {self.subject.subjectName}"


    
    def get_absolute_url(self):
        return reverse('form-single-post', kwargs={'subject_slug': self.subject.slug, 'form_slug': self.slug})
    
    def save(self, *args, **kwargs): # new
      if not self.slug:
          self.slug = slugify(self.subjectName)
      return super().save(*args, **kwargs)


class subjectModule(models.Model):
    gradeLevel = models.ForeignKey(FormLevel, on_delete=models.CASCADE, null=True)
    moduleName = models.CharField(max_length=100)
    slug = models.SlugField(null=True, blank = True, unique=True)
    order = models.PositiveIntegerField(default=0) 
    moduleDescription = models.TextField()
    moduleObjectives = models.TextField(null=True, blank = True,)
    
    

    class Meta:
       ordering = ['order']
   
    def __str__(self):
        return f"{self.moduleName} - {self.gradeLevel.grade_name} - {self.gradeLevel.subject.subjectName}"
    
    def get_absolute_url(self):
        return reverse('module-single-post', kwargs={'grade_slug': self.gradeLevel.slug, 'module_slug': self.slug})

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.moduleName)
        return super().save(*args, **kwargs)


class moduleTopic(models.Model):
    subjectModule = models.ForeignKey(subjectModule, on_delete=models.CASCADE, null=True)
    topicName = models.CharField(max_length=100)
    order = models.PositiveIntegerField(default=0)
    slug = models.SlugField(null=True, blank = True, unique=True)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.topicName} - {self.subjectModule.moduleName} - {self.subjectModule.gradeLevel.grade_name} - {self.subjectModule.gradeLevel.subject.subjectName}"

    def get_absolute_url(self):
        return reverse('topic-single-post', kwargs={'module_slug': self.subjectModule.slug, 'topic_slug': self.slug})
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.moduleTopic.topicName)
        return super().save(*args, **kwargs)

class moduleTopicLesson(models.Model):
    moduleTopic = models.ForeignKey(moduleTopic, on_delete=models.CASCADE, null=True)
    order = models.PositiveIntegerField(default=0)
    lesson_title = models.CharField(blank=True, max_length=100)
    slug = models.SlugField(null=True, blank = True, unique=True)
    textLesson_content = models.TextField(blank=True)
    videoLesson_url = models.URLField(blank=True)

    ICON_CHOICES = (
        ('-select-', '-select-'),
         ('slideshow', 'slideshow'),
        ('article', 'article'),
    )
    
    lesson_icon = models.CharField(max_length=20, choices= ICON_CHOICES, default='draft')

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.lesson_title} - {self.moduleTopic.topicName} - {self.moduleTopic.subjectModule.moduleName} - {self.moduleTopic.subjectModule.gradeLevel.grade_name} - {self.moduleTopic.subjectModule.gradeLevel.subject.subjectName}"

    def get_absolute_url(self):
        return reverse("lesson-single-post",  kwargs={'topic_slug': self.moduleTopic.slug, 'lesson_slug': self.slug})
    
    def save(self, *args, **kwargs):
        # Assigns a unique slug if none is provided.
        if not self.slug:
            self.slug = slugify(self.lesson_title) + "-" + str(self.id)
        
        return super().save(*args, **kwargs)
    
    

class LessonPracticeQuestion(models.Model):
    moduleTopiclesson = models.ForeignKey(moduleTopicLesson, on_delete=models.CASCADE, null=True)
    Practice_question_title = models.CharField(max_length=100)
    slug = models.SlugField(null=True, blank = True, unique=True)
    question = models.TextField()
    image_quiz = models.ImageField(upload_to='static/Images', blank=True, null=True)
    option_1 = models.CharField(max_length=100)
    option_2 = models.CharField(max_length=100)
    option_3 = models.CharField(max_length=100)
    correct_answer = models.CharField(max_length=50)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']
        
    
    def __str__(self):
        return f"{self.Practice_question_title} - {self.moduleTopiclesson}  "

    def get_absolute_url(self):
        from django.urls import reverse
        return reverse("practise-question-single", kwargs={'topic_slug': self.practiceLesson.moduleTopic.slug, 'lesson_slug': self.practiceLesson.slug, 'question_slug': self.slug})
       
    
    def save(self, *args, **kwargs): # new
      if not self.slug:
          self.slug = slugify(self.Practice_question_title)
      return super().save(*args, **kwargs)



class moduleQuizzes(models.Model):
    subjectModule = models.ForeignKey(subjectModule, on_delete=models.CASCADE, null=True)
    quiz_title = models.CharField(max_length=100)
    slug = models.SlugField(null=True, blank=True, unique=True)
    order = models.PositiveIntegerField(default=0)
    default_image = models.ImageField(default = 'Images/quiz bubble.png')
    quiz_description = models.TextField()
    question = models.TextField()
    option_1 = models.CharField(max_length=100)
    option_2 = models.CharField(max_length=100)
    option_3 = models.CharField(max_length=100)
    option_4 = models.CharField(max_length=100)
    correct_answer = models.CharField(max_length=50)
    explanation = models.TextField(null=True, blank=True)
    

    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return self.quiz_title + " - " + self.subjectModule.moduleName  + " - " + self.subjectModule.gradeLevel.grade_name + " - " + self.subjectModule.gradeLevel.subject.subjectName
    
    def get_absolute_url(self):
        return reverse('quiz-single-post', kwargs={'module_slug': self.subjectModule.slug, 'quiz_slug': self.slug})
    
    
    def save(self, *args, **kwargs): # new
      if not self.slug:
          self.slug = slugify(self.quiz_title)
      return super().save(*args, **kwargs)
    

class moduleTest(models.Model):
    subjectModule = models.ForeignKey(subjectModule, on_delete=models.CASCADE, null=True)
    test_title = models.CharField(max_length=100)
    test_description = models.TextField()
    slug = models.SlugField(null=True, blank = True, unique=True)
    default_image = models.ImageField(default = 'Images/test-image.png')
    question = models.TextField()
    option_1 = models.CharField(max_length=100)
    option_2 = models.CharField(max_length=100)
    option_3 = models.CharField(max_length=100)
    option_4 = models.CharField(max_length=100)
    correct_answer = models.CharField(max_length=50)
    explanation = models.TextField(null=True, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.test_title} - {self.subjectModule.moduleName} - {self.subjectModule.gradeLevel.grade_name} - {self.subjectModule.gradeLevel.subject.subjectName}"

    def get_absolute_url(self):
        return reverse('topic-detail', kwags={'module_slug': self.subjectModule.slug, 'test_slug': self.slug})


    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.test_title) + "-" + str(self.pk)
        return super(moduleTest, self).save(*args, **kwargs)