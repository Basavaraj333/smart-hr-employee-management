from django.conf import settings
from django.db import models
from apps.employees.models import Employee
class LeaveRequest(models.Model):
    TYPES=[("ANNUAL","Annual"),("SICK","Sick"),("PERSONAL","Personal"),("UNPAID","Unpaid")]
    STATES=[("PENDING","Pending"),("APPROVED","Approved"),("REJECTED","Rejected")]
    employee=models.ForeignKey(Employee,on_delete=models.CASCADE,related_name="leave_requests")
    leave_type=models.CharField(max_length=10,choices=TYPES)
    start_date=models.DateField(); end_date=models.DateField()
    reason=models.TextField()
    status=models.CharField(max_length=10,choices=STATES,default="PENDING")
    approver_note=models.TextField(blank=True)
    decided_by=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.SET_NULL,null=True,blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self): return f"{self.employee} - {self.leave_type} ({self.status})"
    def clean(self):
        from django.core.exceptions import ValidationError
        if self.end_date and self.start_date and self.end_date < self.start_date: raise ValidationError("End date must be on or after start date.")
