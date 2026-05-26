# Rest api:
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Patents
from .serializers import PatentsSerializer


@api_view(['GET'])
def getAll(request):
    allPatents = Patents.objects.all()
    data = PatentsSerializer(allPatents, many=True).data
    return Response({"message": "Success", "data": data})

@api_view(['GET'])
def getById(request, id):
    try:
        Patents = Patents.objects.get(id=id)
        data = PatentsSerializer(Patents).data
        return Response({"message": "Success", "data": data})
    except Patents.DoesNotExist:
        return Response({"message": "Not Found", "data": {}})

@api_view(['POST'])
def addPatents(request):
    newPatents = request.data
    Patents = PatentsSerializer(data=newPatents)
    if newPatents.is_valid():
        newPatents.save()
        return Response({"message": "Success", "data": newPatents.data})
    return Response({"message": "Error", "data": newPatents.errors})

@api_view(['PUT'])
def updatePatents(request, id):
    try:
        Patents = Patents.objects.get(id=id)
        serializer = PatentsSerializer(Patents, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Success", "data": serializer.data})
        return Response({"message": "Error", "data": serializer.errors})
    except Patents.DoesNotExist:
        return Response({"message": "Error", "data": "Patents not found"})

@api_view(['DELETE'])
def deletePatents(request, id):
    try:
        Patents = Patents.objects.get(id=id)
        Patents.delete()
        return Response({"message": "Success", "data": {}})
    except Patents.DoesNotExist:
        return Response({"message": "Error", "data": "Patents not found"})
