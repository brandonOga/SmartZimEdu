from django.contrib import admin
from.models import HighSchoolSubject
from.models import FormLevel
from.models import subjectModule
from.models import moduleTopic
from.models import moduleTopicLesson
from.models import LessonPracticeQuestion
from.models import moduleQuizzes
from.models import moduleTest
# Register your models here.
admin.site.register(HighSchoolSubject)
admin.site.register(FormLevel)
admin.site.register(subjectModule)
admin.site.register(moduleTopic)
admin.site.register(moduleTopicLesson)
admin.site.register(LessonPracticeQuestion)
admin.site.register(moduleQuizzes)
admin.site.register(moduleTest)


