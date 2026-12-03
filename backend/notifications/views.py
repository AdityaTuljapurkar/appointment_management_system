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
from django.utils import timezone
from .services import send_email_reminder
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
        try : 
            notification = Notification.objects.create(
                appointment=appoint_obj,
                recipient_email=client.email ,
                recipient_phone=client.cutomer_phoneNumber,
                sent_at=None,
            )
            # return Response(
            #     {'message':'Notification request has been created'},status=status.HTTP_201_CREATED
            # )
        except Exception as e : 
            print(f"[DB:notifications] error while saving Data {e}")
            return Response({"error":"unable to process request try again later"},status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        try : 
            email_data = {
    'appointment_ID': appoint_obj.appointment_id,
    'Date': appointment_date,
    'name': client_name,
    'email': client_email,
}
            email_response = send_email_reminder(email_data)
            if email_response == 1:
                return Response(
                    {"message": "Notification sent.", "data": NotificationSerializer(notification).data},
                    status=status.HTTP_201_CREATED,
                )
            else:
                print(f"[send_email_reminder]:{email_response}")
                return Response(
                    {"error": "Unable to send notification.", "data": NotificationSerializer(notification).data},
                    status=status.HTTP_500_INTERNAL_SERVER_ERROR,
                )

        except Exception as e : 
            print([f"[send_email_reminder]:{e}"])
            notification.email_status = 'pending'
            notification.email_error = str(e)
            notification.save(update_fields=['email_status', 'email_error'])
            return Response(
                {"error": "Failed to send email."},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
    except Exception as e : 
        print(f"[process_notification]:{e}")
        return Response(
            {"error": "Internal server error."},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )
        