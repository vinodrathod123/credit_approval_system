from django.contrib import admin
from .models import Applicant

@admin.register(Applicant)
class ApplicantAdmin(admin.ModelAdmin):
    list_display = ('id','name','income','credit_score','loan_amount','loan_term','approved','prediction','created_at')
    list_filter = ('approved','created_at','employment_status')
    search_fields = ('name','employment_status')
