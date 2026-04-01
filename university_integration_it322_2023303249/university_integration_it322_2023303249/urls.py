from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from student_app.views import StudentViewSet
from library_app.views import LibraryRecordViewSet
from payment_app.views import PaymentViewSet

router = DefaultRouter()
router.register(r'students', StudentViewSet)
router.register(r'library', LibraryRecordViewSet)
router.register(r'payments', PaymentViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),

    # Add this line for the Integration Hub:
    path('integration/', include('integration_hub.urls')),
]