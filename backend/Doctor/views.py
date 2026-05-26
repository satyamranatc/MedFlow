# Rest api:
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Doctor
from .serializers import DoctorSerializer


@api_view(['GET'])
def getAll(request):
    allDov = Doctor.objects.all()
    data = DoctorSerializer(allDov, many=True).data
    return Response({"message": "Success", "data": data})

@api_view(['GET'])
def getById(request, id):
    try:
        doc = Doctor.objects.get(id=id)
        data = DoctorSerializer(doc).data
        return Response({"message": "Success", "data": data})
    except Doctor.DoesNotExist:
        return Response({"message": "Not Found", "data": {}})

@api_view(['POST'])
def addDoctor(request):
    newDoc = request.data
    doc = DoctorSerializer(data=newDoc)
    if doc.is_valid():
        doc.save()
        return Response({"message": "Success", "data": doc.data})
    return Response({"message": "Error", "data": doc.errors})

@api_view(['PUT'])
def updateDoctor(request, id):
    try:
        doc = Doctor.objects.get(id=id)
        serializer = DoctorSerializer(doc, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Success", "data": serializer.data})
        return Response({"message": "Error", "data": serializer.errors})
    except Doctor.DoesNotExist:
        return Response({"message": "Error", "data": "Doctor not found"})

@api_view(['DELETE'])
def deleteDoctor(request, id):
    try:
        doc = Doctor.objects.get(id=id)
        doc.delete()
        return Response({"message": "Success", "data": {}})
    except Doctor.DoesNotExist:
        return Response({"message": "Error", "data": "Doctor not found"})
