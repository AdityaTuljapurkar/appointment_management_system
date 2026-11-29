from django.core.mail import send_mail

def send_email(subject="Test Email",message="If you can read this, SMTP works checking as test function.",email=["rishav.pandey.info@gmail.com"]):
    send_mail(
        subject,
        message,
        None,                                   # None means use DEFAULT_FROM_EMAIL
        email,
        fail_silently=False,                    # shows the real error instead of hiding it
    )


