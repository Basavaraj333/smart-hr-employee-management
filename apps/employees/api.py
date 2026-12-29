from rest_framework.viewsets import ReadOnlyModelViewSet
from apps.accounts.decorators import roles_required
from rest_framework.permissions import IsAuthenticated
from .models import Employee
from .serializers import EmployeeSerializer
class EmployeeViewSet(ReadOnlyModelViewSet):
    queryset=Employee.objects.select_related("department").all()
    serializer_class=EmployeeSerializer
    permission_classes=[IsAuthenticated]
