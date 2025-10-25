from django.db import models
from django.contrib.auth.models import User

class Applicant(models.Model):
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other')
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=120)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    age = models.PositiveIntegerField()
    income = models.FloatField()
    credit_score = models.PositiveIntegerField()
    employment_status = models.CharField(max_length=100)
    loan_amount = models.FloatField()
    loan_term = models.PositiveIntegerField(help_text="Term in months")
    approved = models.BooleanField(default=False)
    prediction = models.CharField(max_length=20, blank=True, default='')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Applicant'
        verbose_name_plural = 'Applicants'

    def __str__(self):
        return f"{self.name} ({self.id})"
