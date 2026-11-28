from django.core.mail import send_mail

send_mail(
    "Test email",
    "If you can read this, SMTP works checking as test function.",
    None,                                   # None means use DEFAULT_FROM_EMAIL
    ["rishav.pandey.info@gmail.com"],
    fail_silently=False,                    # shows the real error instead of hiding it
)


