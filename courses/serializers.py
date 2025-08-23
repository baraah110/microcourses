from rest_framework import serializers
from .models import Category , Course , Module , Lesson , Enrollment

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'



class LessonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = '__all__'

        

class ModuleSerializer(serializers.ModelSerializer):
    lessons = LessonSerializer(many=True , read_only=True)
    class Meta:
        model = Module
        fields = '__all__'

        

class CourseSerializer(serializers.ModelSerializer):
    categories = serializers.PrimaryKeyRelatedField(
        queryset = Category.objects.all(),
        many = True
    )
    thumbnail = serializers.ImageField(required = False)
    modules = ModuleSerializer(many=True , read_only=True)
    class Meta:
        model = Course
        fields = '__all__'
        read_only_fields = ["instructor" , "modules"] 


class EnrollmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Enrollment
        fields = '__all__'

        
