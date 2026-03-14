from rest_framework import mixins
from rest_framework.generics import GenericAPIView

from .models import Student
from .serializers import StudentSerializer


class StudentMixinView(
        mixins.ListModelMixin,
        mixins.CreateModelMixin,
        GenericAPIView):

    queryset = Student.objects.all()
    serializer_class = StudentSerializer


    def get(self, request):
        return self.list(request)

    def post(self, request):
        return self.create(request)