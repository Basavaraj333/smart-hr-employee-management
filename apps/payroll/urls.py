from django.urls import path
from . import views
urlpatterns=[path("",views.payroll_list,name="payroll_list"),path("add/",views.payroll_add,name="payroll_add"),path("<int:pk>/payslip/",views.payslip,name="payslip")]
