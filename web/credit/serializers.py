from rest_framework import serializers
from .models import Applicant, CreditApplication

class ApplicantSerializer(serializers.ModelSerializer):
    class Meta:
        model = Applicant
        fields = ['id','first_name','last_name','email','date_of_birth']

class CreditApplicationSerializer(serializers.ModelSerializer):
    applicant = ApplicantSerializer()
    class Meta:
        model = CreditApplication
        fields = ['id','applicant','amount','purpose','score','status','created_at']

    def create(self, validated_data):
        applicant_data = validated_data.pop('applicant')
        applicant, _ = Applicant.objects.get_or_create(email=applicant_data.get('email'), defaults=applicant_data)
        application = CreditApplication.objects.create(applicant=applicant, **validated_data)
        return application
