from django.db import models

# Create your models here.


class Employee(models.Model):
    SUPERVISOR = "SV"
    MANAGER = "MR"
    OPERATOR = "OR"
    TRAINEE = "TE"
    EMP_LEVEL_CHOICES = {
        SUPERVISOR: "Supervisor",
        MANAGER: "Manager",
        OPERATOR: "Operator",
        TRAINEE: "Trainee",
    }
    emp_id = models.IntegerField(primary_key=True)
    Name = models.CharField(max_length=255)
    assigned_dept = models.CharField(max_length=255)
    current_designation = models.CharField(
        max_length=2, choices=EMP_LEVEL_CHOICES, default=TRAINEE)

    def __str__(self):
        return self.Name
