from django.db import models


class Notification(models.Model):
    EVENT_CHOICES = [
        ('scheduled', 'Appointment scheduled'),
        ('rescheduled', 'Appointment rescheduled'),
        ('cancelled', 'Appointment cancelled'),
        ('reminder', 'Reminder'),
    ]
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('sent', 'Sent'),
        ('failed', 'Failed'),
    ]

    # Link to the appointment (log survives if the appointment is deleted)
    appointment = models.ForeignKey(
        'appointments.Appointment',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='notifications',
    )

    # Why this notification was sent
    event = models.CharField(max_length=20, choices=EVENT_CHOICES)

    # Who it was sent to, copied at send time
    recipient_email = models.EmailField(blank=True)
    recipient_phone = models.CharField(max_length=17, blank=True)

    # Content
    subject = models.CharField(max_length=255)
    message = models.TextField()

    # Email result
    email_status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    email_error = models.TextField(blank=True)

    # WhatsApp result
    whatsapp_status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    whatsapp_error = models.TextField(blank=True)

    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    sent_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.event} -> {self.recipient_email or self.recipient_phone} (email: {self.email_status}, whatsapp: {self.whatsapp_status})"