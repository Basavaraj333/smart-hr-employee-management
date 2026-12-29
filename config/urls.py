from django.contrib import admin
from django.urls import path, include
from apps.accounts import views as account_views
urlpatterns = [
    path("admin/", admin.site.urls),
    path("", account_views.home, name="home"),
    path("accounts/", include("django.contrib.auth.urls")),
    path("", include("apps.employees.urls")),
    path("attendance/", include("apps.attendance.urls")),
    path("leave/", include("apps.leave_management.urls")),
    path("payroll/", include("apps.payroll.urls")),
    path("reports/", include("apps.reports.urls")),
    path("api/", include("apps.employees.api_urls")),
]
