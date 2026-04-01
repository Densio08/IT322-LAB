from django.urls import path
from .views import IntegratedStudentView

urlpatterns = [
    path('summary/<str:student_id>/', IntegratedStudentView.as_view(), name='student-summary'),
]