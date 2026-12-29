from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from apps.accounts.decorators import roles_required
from apps.employees.models import Employee
from .models import PayrollRecord
from .forms import PayrollForm
@login_required
def payroll_list(request):
    role=getattr(getattr(request.user,"profile",None),"role","EMPLOYEE")
    qs=PayrollRecord.objects.select_related("employee")
    if role=="EMPLOYEE":
        emp=Employee.objects.filter(user=request.user).first(); qs=qs.filter(employee=emp) if emp else qs.none()
    return render(request,"payroll/list.html",{"records":qs,"can_edit":role in ("ADMIN","HR")})
@roles_required("ADMIN","HR")
def payroll_add(request):
    form=PayrollForm(request.POST or None)
    if form.is_valid(): form.save(); return redirect("payroll_list")
    return render(request,"form.html",{"form":form,"heading":"Add payroll record"})
@login_required
def payslip(request,pk):
    record=get_object_or_404(PayrollRecord.objects.select_related("employee"),pk=pk)
    role=getattr(getattr(request.user,"profile",None),"role","EMPLOYEE")
    if role=="EMPLOYEE" and record.employee.user_id != request.user.id:
        from django.core.exceptions import PermissionDenied
        raise PermissionDenied
    return render(request,"payroll/payslip.html",{"record":record})
