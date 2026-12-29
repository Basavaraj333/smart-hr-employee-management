from django.db import models
from apps.employees.models import Employee
class PayrollRecord(models.Model):
    employee=models.ForeignKey(Employee,on_delete=models.CASCADE,related_name="payroll_records")
    period=models.DateField(help_text="Use the first day of the payroll month.")
    basic_salary=models.DecimalField(max_digits=12,decimal_places=2)
    allowances=models.DecimalField(max_digits=12,decimal_places=2,default=0)
    deductions=models.DecimalField(max_digits=12,decimal_places=2,default=0)
    paid=models.BooleanField(default=False)
    created_at=models.DateTimeField(auto_now_add=True)
    class Meta: unique_together=("employee","period"); ordering=["-period"]
    @property
    def net_salary(self): return self.basic_salary+self.allowances-self.deductions
