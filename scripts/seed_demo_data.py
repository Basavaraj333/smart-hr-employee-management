import os
os.environ.setdefault("DJANGO_SETTINGS_MODULE","config.settings")
import django
django.setup()
from django.contrib.auth import get_user_model
from apps.accounts.models import UserProfile
from apps.employees.models import Department,Employee
from apps.attendance.models import Attendance
from apps.leave_management.models import LeaveRequest
from apps.payroll.models import PayrollRecord
from datetime import date, time
from decimal import Decimal
User=get_user_model()
def user(username,email,password,role):
    u,_=User.objects.get_or_create(username=username,defaults={"email":email})
    u.email=email; u.set_password(password); u.save()
    p,_=UserProfile.objects.get_or_create(user=u); p.role=role; p.save()
    return u
admin=user("admin","admin@example.com","Admin@12345","ADMIN"); hr=user("hr","hr@example.com","Hr@12345","HR")
emp_user=user("employee","employee@example.com","Employee@12345","EMPLOYEE")
dept,_=Department.objects.get_or_create(name="Engineering",defaults={"description":"Product engineering"})
emp,_=Employee.objects.get_or_create(employee_id="EMP001",defaults={"user":emp_user,"first_name":"Demo","last_name":"Employee","email":"employee@example.com","department":dept,"job_title":"Python Developer","joining_date":date(2025,1,15)})
if not emp.user_id: emp.user=emp_user; emp.save()
Attendance.objects.get_or_create(employee=emp,date=date.today(),defaults={"check_in":time(9,30),"status":"PRESENT"})
LeaveRequest.objects.get_or_create(employee=emp,leave_type="ANNUAL",start_date=date(2027,1,5),end_date=date(2027,1,6),defaults={"reason":"Demo leave request"})
PayrollRecord.objects.get_or_create(employee=emp,period=date.today().replace(day=1),defaults={"basic_salary":Decimal("30000"),"allowances":Decimal("5000"),"deductions":Decimal("2000")})
print("Demo data ready. Logins: admin/Admin@12345, hr/Hr@12345, employee/Employee@12345")
