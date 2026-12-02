from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.serializers import Serializer

from woo_app.models import WooModel
from woo_app.serializers import WooSerializer

@api_view(["GET", "POST", "DELETE"])
def studentsView(request):
    if request.method == "GET":
        students = WooModel.objects.all()
        serializer = WooSerializer(students, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == 'POST':
        serializer = WooSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
