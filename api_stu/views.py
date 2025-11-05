# from django.shortcuts import render
# from django.http import JsonResponse
from .serializers import StudentSerializer, EmployeeSerializer
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.views import APIView
from . import models
from api_emp.models import Employee
# Create your views here.


@api_view(['GET', 'POST'])
def students(request):
    if request.method == "GET":
        stu_info = models.Student.objects.all()
        serialized_obj = StudentSerializer(stu_info, many=True)
        return Response(serialized_obj.data, status.HTTP_200_OK)
    if request.method == 'POST':
        serialized_obj = StudentSerializer(
            data=request.data)
        if serialized_obj.is_valid():
            serialized_obj.save()
            return Response(serialized_obj.data, status.HTTP_201_CREATED)
        print(serialized_obj.errors)
        return Response(serialized_obj.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
def studentView(request, pk):
    try:
        stu_info = models.Student.objects.get(pk=pk)
    except models.Student.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    if request.method == "GET":
        serialized_obj = StudentSerializer(stu_info)
        return Response(serialized_obj.data, status.HTTP_200_OK)

    if request.method == "PUT":
        serialized_obj = StudentSerializer(stu_info, data=request.data)
        if serialized_obj.is_valid():
            serialized_obj.save()
            return Response(serialized_obj.data, status.HTTP_202_ACCEPTED)
        print(serialized_obj.errors)
        return Response(serialized_obj.errors, status=status.HTTP_400_BAD_REQUEST)

    if request.method == "DELETE":
        stu_info.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class Employees(APIView):
    def get(self, request):
        emp_info = Employee.objects.all()
        serialized_obj = EmployeeSerializer(emp_info, many=True)
        return Response(serialized_obj.data, status.HTTP_200_OK)
