from rest_framework import serializers
from .models import StudentModel


class StudentSerializers(serializers.ModelSerializer):
    class Meta:
        model=StudentModel
        fields='__all__'






















# class CourseSerializer(serializers.ModelSerializer):
#     class Meta:
#         model=models.Courses
#         fields=['name', 'description']
        

# class StudentSerializer(serializers.ModelSerializer):
#     class Meta:
#         model=models.Students
#         fields=['student_name', 'course']
        
#     def create(self, validated_data):
#         try:
#             student_name=User.objects.get(username=validated_data.get("student_name"))
#             course=models.Courses.objects.get(name=course)
        
#         except Exception as e:
#             raise serializers.ValidationError("user or course not found")
        
#         return models.Students.objects.create(student_name=student_name, course=course)
    
# class UserSerializer(serializers.ModelSerializer):
#     class Meta:
#         model=User
#         fields=['username','password']
    
#         def create(self, validated_data):
#             user=User.objects.create_user(username=validated_data.get("username"),
#                                  password=validated_data.get("password"))
#             return user
        
            
            
        