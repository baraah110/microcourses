from django.urls import path 
from .views import (
    CategoryListCreateView , CategoryDetailView , CourseListCreateView , CourseDetailView , EnrollCourseView 
)

urlpatterns = [
    # Categories
    path("categories/", CategoryListCreateView.as_view(), name="category_list_create"),
    path("categories/<int:pk>/", CategoryDetailView.as_view(), name="category_detail"),
    
    # Coursees
    path("", CourseListCreateView.as_view(), name="course_list_create"),
    path("<int:pk>/", CourseDetailView.as_view(), name="course_detail"),
    
    # Enrollment
    path("<int:pk>/enroll/", EnrollCourseView.as_view(), name="course_enroll"),
]