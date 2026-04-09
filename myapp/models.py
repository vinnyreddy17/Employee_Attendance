from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone

# Create your models here.

class Employee(AbstractUser):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.username

class Attendance(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    punch_in_time = models.DateTimeField(null=True,blank=True)
    punch_out_time = models.DateTimeField(null=True,blank=True)
    work_duration = models.DurationField(null=True,blank=True)

    def save(self, *args, **kwargs):
        if self.punch_in_time and self.punch_out_time:
            self.work_duration = (self.punch_in_time - self.punch_out_time)
        super().save(*args,**kwargs)
    def __str__(self):
        return self.employee.username

