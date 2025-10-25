from rest_framework import viewsets, status
from rest_framework.response import Response
from .models import Applicant, CreditApplication
from .serializers import ApplicantSerializer, CreditApplicationSerializer

class ApplicantViewSet(viewsets.ModelViewSet):
    queryset = Applicant.objects.all()
    serializer_class = ApplicantSerializer

class CreditApplicationViewSet(viewsets.ModelViewSet):
    queryset = CreditApplication.objects.select_related('applicant').all().order_by('-created_at')
    serializer_class = CreditApplicationSerializer

    def create(self, request, *args, **kwargs):
        # Simple scoring demo: auto-fill score and status based on amount
        data = request.data.copy()
        applicant = data.get('applicant')
        serializer = self.get_serializer(data=data)
        serializer.is_valid(raise_exception=True)
        # create will handle the nested applicant
        application = serializer.save()
        # simple rule: if amount <= 50000 approve, else pending with score
        if application.amount <= 50000:
            application.status = 'APPROVED'
            application.score = 800
        else:
            application.status = 'PENDING'
            application.score = 600
        application.save()
        headers = self.get_success_headers(serializer.data)
        return Response(self.get_serializer(application).data, status=status.HTTP_201_CREATED, headers=headers)
