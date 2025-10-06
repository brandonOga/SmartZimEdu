from django.contrib import admin
from.models import PrimarySchoolSubject
from.models import Course
from.models import Module
from.models import moduleTopic
from.models import moduleTopicLesson
from.models import Exercise
from.models import ExerciseQuestion
from.models import topicQuiz
from.models import topicQuizQuestion
from.models import moduleTest
from.models import testQuestions
# Register your models here.
admin.site.register(PrimarySchoolSubject)
admin.site.register(Course)
admin.site.register(Module)
admin.site.register(moduleTopic)
admin.site.register(moduleTopicLesson)
admin.site.register(Exercise)
admin.site.register(ExerciseQuestion)
admin.site.register(topicQuiz)
admin.site.register(topicQuizQuestion)
admin.site.register(moduleTest)
admin.site.register(testQuestions)


