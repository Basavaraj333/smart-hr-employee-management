from django import forms
from .models import LeaveRequest
class LeaveForm(forms.ModelForm):
    class Meta:
        model=LeaveRequest; fields=["leave_type","start_date","end_date","reason"]
        widgets={"start_date":forms.DateInput(attrs={"type":"date"}),"end_date":forms.DateInput(attrs={"type":"date"})}
class DecisionForm(forms.ModelForm):
    class Meta: model=LeaveRequest; fields=["status","approver_note"]
