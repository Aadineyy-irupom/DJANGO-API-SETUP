from django.urls import path
from .views import StudentMixinView

urlpatterns = [
    path('students/', StudentMixinView.as_view()),
]