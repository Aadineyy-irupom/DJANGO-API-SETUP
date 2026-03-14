from django.urls import path
from .views import StudentGenericAPIView

urlpatterns = [
    path('students/', StudentGenericAPIView.as_view()),
]