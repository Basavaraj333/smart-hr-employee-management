from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from apps.employees.models import Employee, Department
from apps.attendance.models import Attendance
from apps.leave_management.models import LeaveRequest
from apps.payroll.models import PayrollRecord
def home(request):
    if request.user.is_authenticated: return redirect("dashboard")
    return redirect("login")
@login_required
def dashboard(request):
    role = getattr(getattr(request.user, "profile", None), "role", "EMPLOYEE")
    employee = Employee.objects.filter(user=request.user).first()
    context = {"role": role, "employee": employee}
    if role in ("ADMIN","HR"):
        context.update({"headcount": Employee.objects.count(), "departments": Department.objects.count(),
            "pending_leaves": LeaveRequest.objects.filter(status="PENDING").count(),
            "attendance_today": Attendance.objects.filter(date=__import__("django").utils.timezone.localdate()).count(),
            "department_data": Department.objects.annotate(total=Count("employees")).order_by("name")})
    else:
        context.update({"my_attendance": Attendance.objects.filter(employee=employee).order_by("-date")[:5] if employee else [],
            "my_leaves": LeaveRequest.objects.filter(employee=employee).order_by("-created_at")[:5] if employee else [],
            "my_payslips": PayrollRecord.objects.filter(employee=employee).order_by("-period")[:5] if employee else []})
    return render(request, "dashboard.html", context)
