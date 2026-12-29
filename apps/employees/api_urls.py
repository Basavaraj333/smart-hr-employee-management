from rest_framework.routers import DefaultRouter
from .api import EmployeeViewSet
router=DefaultRouter(); router.register("employees",EmployeeViewSet)
urlpatterns=router.urls
