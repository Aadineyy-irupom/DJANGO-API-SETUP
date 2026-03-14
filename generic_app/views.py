from rest_framework.generics import GenericAPIView
from rest_framework.response import Response

from .models import Student
from .serializers import StudentSerializer


class StudentGenericAPIView(GenericAPIView):

    queryset = Student.objects.all()
    serializer_class = StudentSerializer


    def get(self, request):

        students = self.get_queryset()
        serializer = self.get_serializer(students, many=True)

        return Response(serializer.data)