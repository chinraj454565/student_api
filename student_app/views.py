from django.shortcuts import render
from .models import StudentModel
from rest_framework.viewsets import ModelViewSet
from .serializers import StudentSerializers
from django.contrib.auth.models import User

from rest_framework import permissions
from rest_framework import filters
from django.views import View

# Create your views here.

class StudentView(ModelViewSet):
    queryset=StudentModel.objects.all()
    serializer_class=StudentSerializers
    permission_classes=[permissions.IsAuthenticated]
    filter_backends=[filters.SearchFilter, filters.OrderingFilter]
    search_fields=['age','yearofJoining']
    ordering_fields=['age','yearofJoining']
    
    
class StudentFormView(View):
    def get(self, request):
        return render(request,"student_app/studentform.html")
    def post(self, request):
        validated_array=request.POST
        student=StudentModel.objects.create(**validated_array)
        student.save()
        return render(request,"student_app/success.html")
    
    
        
    





















        