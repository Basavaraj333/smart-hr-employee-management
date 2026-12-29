from django.urls import path
from . import views
urlpatterns=[path("workforce.csv",views.workforce_csv,name="workforce_csv")]
