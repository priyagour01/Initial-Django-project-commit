from django.db import models

# Create your models here.
from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    contact = models.CharField(max_length=15, null=True, blank=True)
    details = models.TextField(blank=True, null=True)
    passw = models.CharField(max_length=15, null=True)

    GENDER_CHOICES = [
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other'),
    ]
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, null=True)

    qualification = models.JSONField(null=True)

    EDUCATION_CHOICES = [
        ('bsc', 'B.Sc'),
        ('ba', 'B.A'),
        ('btech', 'B.Tech'),
        ('mca', 'MCA'),
        ('ma', 'M.A'),
        ('mtech', 'M.Tech'),
        ('mba', 'MBA'),
        ('phd', 'PhD'),
    ]
    education = models.CharField(max_length=10, choices=EDUCATION_CHOICES, blank=True, null=True)

    profile_pic = models.ImageField(upload_to='uploads/images/', blank=True, null=True)
    document = models.FileField(upload_to='uploads/docs/', blank=True, null=True)
    audio = models.FileField(upload_to='uploads/audios/', blank=True, null=True)
    video = models.FileField(upload_to='uploads/videos/', blank=True, null=True)

    class Meta:
        db_table = "Student"
    
    def __str__(self):
        return self.name
