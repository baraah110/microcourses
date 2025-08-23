from rest_framework import generics, permissions
from .models import Category, Course, Module, Lesson, Enrollment
from .serializers import (
    CategorySerializer,
    CourseSerializer,
    ModuleSerializer,
    LessonSerializer,
    EnrollmentSerializer
)
from .permissions import IsInstructorOrReadOnly , IsAdminOrInstructor
from rest_framework.parsers import MultiPartParser , FormParser

class CategoryListCreateView(generics.ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAdminOrInstructor]

    def perform_create(self, serializer):
        serializer.save(instructor=self.request.user)

class CategoryDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.IsAdminUser]
        

class CourseListCreateView(generics.ListCreateAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    permission_classes = [IsAdminOrInstructor]
    parser_classes = [MultiPartParser , FormParser] # allow to upload images (thumnails for course) in swagger 

    def perform_create(self, serializer):
        if getattr(self.request.user, "role", None) != "instructor" and not self.request.user.is_staff:
            raise PermissionDenied("you have no permissions to create course")
        serializer.save(instructor=self.request.user)



class CourseDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    permission_classes = [IsInstructorOrReadOnly]


class EnrollCourseView(generics.ListCreateAPIView):
    serializer_class = EnrollmentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(student=self.request.user)
