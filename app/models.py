import uuid
import random
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone
from django.conf import settings

class CustomUser(AbstractUser):
    phone = models.CharField(max_length=15, blank=True, null=True)

class Subject(models.Model):
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=100)
    image = models.ImageField(upload_to='subjects/', blank=True, null=True)

    def __str__(self):
        return self.name

class Exam(models.Model):
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='exams')
    title = models.CharField(max_length=200)
    start_date = models.DateTimeField() # Req 2
    end_date = models.DateTimeField()   # Req 2
    duration_minutes = models.PositiveIntegerField() # Req 4
    question_display_limit = models.PositiveIntegerField(default=25) # Req 5

    def is_currently_available(self):
        now = timezone.now()
        return self.start_date <= now <= self.end_date

    def __str__(self):
        return f"{self.subject.name} - {self.title}"

class Question(models.Model):
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE, related_name='questions')
    text = models.TextField(blank=True)
    image = models.ImageField(upload_to='questions/', blank=True, null=True) # Req 7
    
    # Options 1-4 (Text or Image)
    option1 = models.CharField(max_length=200, blank=True)
    option1_img = models.ImageField(upload_to='options/', blank=True, null=True)
    option2 = models.CharField(max_length=200, blank=True)
    option2_img = models.ImageField(upload_to='options/', blank=True, null=True)
    option3 = models.CharField(max_length=200, blank=True)
    option3_img = models.ImageField(upload_to='options/', blank=True, null=True)
    option4 = models.CharField(max_length=200, blank=True)
    option4_img = models.ImageField(upload_to='options/', blank=True, null=True)
    
    correct_option = models.IntegerField(choices=[(1, '1'), (2, '2'), (3, '3'), (4, '4')])

class ExamResult(models.Model):
    # Req 5 & 6: Unique Exam ID
    result_uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE)
    score = models.FloatField()
    completed_at = models.DateTimeField(auto_now_add=True)