from django.contrib import admin
from .models import Applicant, CreditApplication

@admin.register(Applicant)
class ApplicantAdmin(admin.ModelAdmin):
    list_display = ('id','first_name','last_name','email')

@admin.register(CreditApplication)
class CreditApplicationAdmin(admin.ModelAdmin):
    list_display = ('id','applicant','amount','status','created_at')
