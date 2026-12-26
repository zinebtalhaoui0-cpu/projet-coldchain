# Projet Cold Chain - Zineb Talhaoui
import telebot
from django.conf import settings
from django.core.mail import send_mail
from rest_framework import generics
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Dht11, Incident
from .serializers import DHT11serialize, IncidentSerializer

@api_view(['GET'])
def Dlist(request):
    all_data = Dht11.objects.all()
    data = DHT11serialize(all_data, many=True).data
    return Response({'data': data})


class Dhtviews(generics.CreateAPIView):
    queryset = Dht11.objects.all()
    serializer_class = DHT11serialize

    def perform_create(self, serializer):
        # 1. Enregistrer la mesure
        data = serializer.save()
@api_view(['POST'])
def save_incident(request):
    serializer = IncidentSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"status": "ok", "id": serializer.instance.id}, status=201)
    return Response(serializer.errors, status=400)

@api_view(['POST'])
def save_incident(request):
    serializer = IncidentSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"status": "ok", "id": serializer.instance.id}, status=201)
    print("Incident validation errors:", serializer.errors)
    return Response(serializer.errors, status=400)