from django.core.management.base import BaseCommand
from credit.models import Applicant, CreditApplication

class Command(BaseCommand):
    help = 'Seed database with sample applicant and application'

    def handle(self, *args, **options):
        applicant, created = Applicant.objects.get_or_create(
            email='john.doe@example.com',
            defaults={
                'first_name': 'John',
                'last_name': 'Doe',
                'date_of_birth': '1990-01-01'
            }
        )
        app, created = CreditApplication.objects.get_or_create(
            applicant=applicant,
            amount=25000,
            defaults={ 'purpose': 'Car Loan', 'score': 750, 'status': 'APPROVED' }
        )
        self.stdout.write(self.style.SUCCESS('Seeded sample data: applicant %s application %s' % (applicant.email, app.id)))
