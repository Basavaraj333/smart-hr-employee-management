from django.conf import settings
from django.db import models
class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    def __str__(self): return self.name
class Employee(models.Model):
    EMPLOYMENT = [("ACTIVE","Active"),("INACTIVE","Inactive"),("ON_LEAVE","On leave")]
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name="employee")
    employee_id = models.CharField(max_length=20, unique=True)
    first_name = models.CharField(max_length=80)
    last_name = models.CharField(max_length=80, blank=True)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, blank=True)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, blank=True, related_name="employees")
    job_title = models.CharField(max_length=100, blank=True)
    joining_date = models.DateField()
    employment_status = models.CharField(max_length=12, choices=EMPLOYMENT, default="ACTIVE")
    def __str__(self): return f"{self.employee_id} - {self.first_name} {self.last_name}"
