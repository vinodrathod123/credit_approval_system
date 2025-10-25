from django.test import TestCase
from .models import Applicant, CreditApplication

class BasicTests(TestCase):
    def test_create_applicant(self):
        a = Applicant.objects.create(first_name='Test', email='t@example.com')
        self.assertEqual(str(a), 'Test ')

