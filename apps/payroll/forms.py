from django import forms
from .models import PayrollRecord
class PayrollForm(forms.ModelForm):
    class Meta:
        model=PayrollRecord; fields=["employee","period","basic_salary","allowances","deductions","paid"]
        widgets={"period":forms.DateInput(attrs={"type":"date"})}
