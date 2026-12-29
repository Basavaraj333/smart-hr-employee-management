from django.urls import path
from . import views
from apps.accounts import views as account_views
urlpatterns=[path("dashboard/",account_views.dashboard,name="dashboard"),path("employees/",views.employee_list,name="employee_list"),
path("employees/add/",views.employee_create,name="employee_create"),path("employees/<int:pk>/edit/",views.employee_edit,name="employee_edit"),
path("departments/",views.department_list,name="department_list"),path("employees/export/",views.employee_export,name="employee_export")]
