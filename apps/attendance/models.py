from django.db import models
from apps.employees.models import Employee
class Attendance(models.Model):
    STATUS=[("PRESENT","Present"),("ABSENT","Absent"),("HALF_DAY","Half day"),("LEAVE","Leave")]
    employee=models.ForeignKey(Employee,on_delete=models.CASCADE,related_name="attendance")
    date=models.DateField()
    check_in=models.TimeField(null=True,blank=True); check_out=models.TimeField(null=True,blank=True)
    status=models.CharField(max_length=10,choices=STATUS,default="PRESENT")
    notes=models.CharField(max_length=250,blank=True)
    class Meta: unique_together=("employee","date"); ordering=["-date"]
    def __str__(self): return f"{self.employee} - {self.date}"
