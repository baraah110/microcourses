from django.db import models
from django.conf import settings
from django.utils.translation import gettext_lazy as _

User = settings.AUTH_USER_MODEL

class Category(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Course(models.Model):
    class Status(models.TextChoices):
        DRAFT = "draft" , _("Draft")
        PUBLISHED = "published" , _("Published")
        ARCHIVED = "archived" , _("Archived")

    title = models.CharField(max_length=200)
    description = models.TextField()
    instructor = models.ForeignKey(User , on_delete=models.CASCADE, related_name="courses")
    categories = models.ManyToManyField(Category , related_name="courses" , blank=True) 
    status = models.CharField(max_length=20 , choices=Status.choices , default=Status.DRAFT)
    thumbnail = models.ImageField(upload_to="course_thumbnails/", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now_add=True)          

    def __str__(self):
        return self.title

class Module(models.Model):
    course = models.ForeignKey(Course , on_delete=models.CASCADE , related_name="modules") 
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField(blank=True)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return f"{self.course.title} - {self.title}"

class Lesson(models.Model):
    module = models.ForeignKey(Module , on_delete=models.CASCADE , related_name="lessons")
    title = models.CharField(max_length=200)
    content = models.TextField(blank=True) 
    video_url = models.URLField(blank=True)
    pdf_file = models.FileField(upload_to="lesson_pdfs/" , blank=True , null=True)                 
    order = models.PositiveIntegerField(default=1)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return f"{self.module.title} - {self.title}"

class Enrollment(models.Model):
    student = models.ForeignKey(User , on_delete=models.CASCADE , related_name="enrollments")
    course = models.ForeignKey(Course , on_delete=models.CASCADE , related_name="enrollments")
    enrolled_at = models.DateTimeField(auto_now_add=True)
    completed = models.BooleanField(default=False)

    class Meta:
        unique_together = ("student" , "course")

    def __str__(self):
        return f"{self.student} -> {self.course}"            