from django.conf import settings
from django.core.mail import send_mail
from django.utils import timezone


def genrate_body(appointment_ID, Date, client_name):
    if hasattr(Date, 'strftime'):
        formatted_date = timezone.localtime(Date).strftime('%d %b %Y, %I:%M %p IST')
    else:
        formatted_date = str(Date)

    name = client_name or 'Client'
    return (
        f"Hello {name},\n\n"
        f"This is a reminder for your upcoming appointment.\n\n"
        f"Appointment ID: {appointment_ID}\n"
        f"Date & Time: {formatted_date}\n\n"
        f"Best regards,\n"
        f"Appointment Management Team"
    )

def send_email_reminder(data:dict): 
    body = genrate_body(data.appointment_ID,data.Date,data.name)
    subject = "This is Email reminder for your appointment"
    to_email = data.email 
    try : 
        response = send_mail(
            subject=subject,                      
            message=body,                       
            from_email=settings.DEFAULT_FROM_EMAIL,  
            recipient_list=[to_email],            
            fail_silently=False,                 
        )
    except Exception as e : 
        response = e 

    return response