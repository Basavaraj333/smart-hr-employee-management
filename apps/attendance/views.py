from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from apps.accounts.decorators import roles_required
from .models import Attendance
from .forms import AttendanceForm
from apps.employees.models import Employee
@login_required
def attendance_list(request):
    role=getattr(getattr(request.user,"profile",None),"role","EMPLOYEE")
    qs=Attendance.objects.select_related("employee")
    if role=="EMPLOYEE":
        emp=Employee.objects.filter(user=request.user).first()
        qs=qs.filter(employee=emp) if emp else qs.none()
    return render(request,"attendance/list.html",{"records":qs[:300],"can_edit":role in ("ADMIN","HR")})
@roles_required("ADMIN","HR")
def attendance_add(request):
    form=AttendanceForm(request.POST or None)
    if form.is_valid(): form.save(); return redirect("attendance_list")
    return render(request,"form.html",{"form":form,"heading":"Record attendance"})
