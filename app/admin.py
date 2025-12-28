from django.contrib import admin
from .models import CustomUser, Subject, Exam, Question, ExamResult

class QuestionInline(admin.StackedInline):
    model = Question
    extra = 5

@admin.register(Exam)
class ExamAdmin(admin.ModelAdmin):
    inlines = [QuestionInline]
    list_display = ('title', 'subject', 'start_date', 'end_date', 'question_display_limit')
    list_filter = ('subject', 'start_date')

admin.site.register(Subject)
admin.site.register(CustomUser)
admin.site.register(ExamResult)

# Register your models here.
