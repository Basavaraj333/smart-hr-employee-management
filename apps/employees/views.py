import csv
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import HttpResponse
from apps.accounts.decorators import roles_required
from .models import Employee, Department
from .forms import EmployeeForm, DepartmentForm
@roles_required("ADMIN","HR")
def employee_list(request):
    q=request.GET.get("q","")
    employees=Employee.objects.select_related("department").all()
    if q: employees=employees.filter(first_name__icontains=q) | employees.filter(employee_id__icontains=q) | employees.filter(email__icontains=q)
    return render(request,"employees/list.html",{"employees":employees,"q":q})
@roles_required("ADMIN","HR")
def employee_create(request):
    form=EmployeeForm(request.POST or None)
    if form.is_valid(): form.save(); messages.success(request,"Employee created."); return redirect("employee_list")
    return render(request,"form.html",{"form":form,"heading":"Add employee"})
@roles_required("ADMIN","HR")
def employee_edit(request,pk):
    obj=get_object_or_404(Employee,pk=pk); form=EmployeeForm(request.POST or None,instance=obj)
    if form.is_valid(): form.save(); messages.success(request,"Employee updated."); return redirect("employee_list")
    return render(request,"form.html",{"form":form,"heading":"Edit employee"})
@roles_required("ADMIN","HR")
def department_list(request):
    form=DepartmentForm(request.POST or None)
    if request.method=="POST" and form.is_valid(): form.save(); return redirect("department_list")
    return render(request,"employees/departments.html",{"departments":Department.objects.all(),"form":form})
@roles_required("ADMIN","HR")
def employee_export(request):
    response=HttpResponse(content_type="text/csv"); response["Content-Disposition"]='attachment; filename="employees.csv"'
    w=csv.writer(response); w.writerow(["Employee ID","Name","Email","Department","Job title","Joining date","Status"])
    for e in Employee.objects.select_related("department"): w.writerow([e.employee_id,e.first_name+" "+e.last_name,e.email,e.department or "",e.job_title,e.joining_date,e.employment_status])
    return response
