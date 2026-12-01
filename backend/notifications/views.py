import datetime
from django.shortcuts import render
from rest_framework.decorators import api_view , permission_classes
from rest_framework.response import Response
from rest_framework import status
from .models import Notification 
from appointments.models import Appointment
from clients.models import Clients
from .serializers import NotificationSerializer
from rest_framework.permissions import (
    AllowAny,
    IsAuthenticated,
    IsAdminUser,
    IsAuthenticatedOrReadOnly
)
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def process_notification(request):
    appointment_ID =request.data.get('appointment_id')
    appoint_obj = Appointment.objects.select_related('client').filter(appointment_id=appointment_ID).first()
    if not appoint_obj:
            return Response({"error": "Appointment not found."}, status=status.HTTP_404_NOT_FOUND)
    appointment_date = appoint_obj.appointment_date
    
    if not appoint_obj.client:
            return Response({"error": "This appointment has no client linked."}, status=status.HTTP_400_BAD_REQUEST)
    client = appoint_obj.client 

    client_name = client.client_name
    client_email = client.email
    client_phone = client.cutomer_phoneNumber
    
    email_status= "initalized"
    created_at =appoint_obj.created_at 
    sent_at = None 
    try : 
        notification = Notification.objects.create(
            appointment=appoint_obj,
            recipient_email=client.email ,
            recipient_phone=client.cutomer_phoneNumber,
            sent_at=None,
        )
        return Response(
            {'message':'Notification request has been created'},status=status.HTTP_201_CREATED
        )
    except Exception as e : 
        print(f"[DB:notifications] error while saving Data {e}")
        return Response({"error":"unable to process request try again later"},status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    
