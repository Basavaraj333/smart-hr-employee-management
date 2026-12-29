from django import forms
from .models import Attendance
class AttendanceForm(forms.ModelForm):
    class Meta:
        model=Attendance; fields=["employee","date","check_in","check_out","status","notes"]
        widgets={"date":forms.DateInput(attrs={"type":"date"}),"check_in":forms.TimeInput(attrs={"type":"time"}),"check_out":forms.TimeInput(attrs={"type":"time"})}
