from django.contrib import admin
from .models import Category , Course , Module , Lesson , Enrollment

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["name" , "created_at"]



@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ["title" , "instructor" , "status" , "created_at"]
    list_filter = ["status" , "instructor"]
    search_fields = ["title" , "description"]




@admin.register(Module)
class ModuleAdmin(admin.ModelAdmin):
    list_display = ["title" , "course" , "order"]



@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ["title" , "module" , "order"]


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ["student" , "course" , "enrolled_at" , "completed"]
    list_filter = ["completed"]