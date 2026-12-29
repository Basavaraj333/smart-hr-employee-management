from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.utils import timezone
from apps.accounts.decorators import roles_required
from apps.employees.models import Employee
from .models import LeaveRequest
from .forms import LeaveForm,DecisionForm
@login_required
def leave_list(request):
    role=getattr(getattr(request.user,"profile",None),"role","EMPLOYEE")
    qs=LeaveRequest.objects.select_related("employee","decided_by")
    if role=="EMPLOYEE":
        emp=Employee.objects.filter(user=request.user).first(); qs=qs.filter(employee=emp) if emp else qs.none()
    return render(request,"leave/list.html",{"leaves":qs,"can_approve":role in ("ADMIN","HR")})
@login_required
def leave_apply(request):
    emp=Employee.objects.filter(user=request.user).first()
    if not emp: messages.error(request,"Your login is not linked to an employee profile. Contact HR."); return redirect("leave_list")
    form=LeaveForm(request.POST or None)
    if form.is_valid():
        obj=form.save(commit=False); obj.employee=emp; obj.full_clean(); obj.save()
        try: send_mail("Leave request submitted",f"Your leave request is pending.",settings.DEFAULT_FROM_EMAIL,[request.user.email],fail_silently=True)
        except Exception: pass
        return redirect("leave_list")
    return render(request,"form.html",{"form":form,"heading":"Apply for leave"})
@roles_required("ADMIN","HR")
def leave_decide(request,pk):
    obj=get_object_or_404(LeaveRequest,pk=pk); form=DecisionForm(request.POST or None,instance=obj)
    if form.is_valid():
        obj=form.save(commit=False); obj.decided_by=request.user; obj.save()
        if obj.employee.email:
            send_mail("Leave request update",f"Your request status is {obj.status}. {obj.approver_note}",settings.DEFAULT_FROM_EMAIL,[obj.employee.email],fail_silently=True)
        return redirect("leave_list")
    return render(request,"form.html",{"form":form,"heading":"Review leave request"})
