from django.urls import path
from . import views

urlpatterns = [
    path("students/", view=views.students, name="students"),
    path("students/<int:pk>", view=views.studentView, name="student"),

    path("employees/", view=views.Employees.as_view(), name="Employees")
]
