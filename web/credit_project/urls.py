from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from credit import views
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

router = routers.DefaultRouter()
router.register(r'applicants', views.ApplicantViewSet, basename='applicant')
router.register(r'applications', views.CreditApplicationViewSet, basename='application')

urlpatterns = [
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]
