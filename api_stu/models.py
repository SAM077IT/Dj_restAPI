from django.db import models

# Create your models here.


class Student(models.Model):
    FRESHMAN = "FR"
    JUNIOR = "JR"
    SENIOR = "SR"
    GRADUATE = "GR"
    STUDENT_LEVEL_CHOICES = {
        FRESHMAN: "Freshman",
        JUNIOR: "Junior",
        SENIOR: "Senior",
        GRADUATE: "Graduate",
    }
    stu_id = models.IntegerField(primary_key=True)
    Name = models.CharField(max_length=255)
    assigned_course = models.CharField(max_length=255)
    current_level = models.CharField(
        max_length=2, choices=STUDENT_LEVEL_CHOICES, default=FRESHMAN)

    def __str__(self):
        return self.Name
