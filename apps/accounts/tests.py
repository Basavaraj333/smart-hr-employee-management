from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import UserProfile

class ProfileSignalTests(TestCase):
    def test_new_user_gets_employee_profile(self):
        user = get_user_model().objects.create_user(username="test-user", password="Testpass123!")
        self.assertTrue(UserProfile.objects.filter(user=user).exists())
