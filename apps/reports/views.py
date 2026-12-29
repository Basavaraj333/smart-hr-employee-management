import csv
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from apps.accounts.decorators import roles_required
from apps.employees.models import Employee
from apps.attendance.models import Attendance
from apps.leave_management.models import LeaveRequest
@roles_required("ADMIN","HR")
def workforce_csv(request):
    response=HttpResponse(content_type="text/csv"); response["Content-Disposition"]='attachment; filename="workforce_report.csv"'
    w=csv.writer(response); w.writerow(["Employee ID","Employee","Department","Attendance records","Leave requests"])
    for e in Employee.objects.select_related("department"):
        w.writerow([e.employee_id,e.first_name+" "+e.last_name,e.department or "",Attendance.objects.filter(employee=e).count(),LeaveRequest.objects.filter(employee=e).count()])
    return response
