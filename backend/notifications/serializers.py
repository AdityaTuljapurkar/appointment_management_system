from rest_framework import serializers

from .models import Notification


class NotificationSerializer(serializers.ModelSerializer):
    # Client's name, read through notification -> appointment -> client.
    # default=None keeps it safe when the appointment or client is empty.
    client_name = serializers.CharField(
        source='appointment.client.client_name',
        read_only=True,
        default=None,
    )

    class Meta:
        model = Notification
        fields = [
            'id',
            'appointment',
            'client_name',
            'event',
            'recipient_email',
            'recipient_phone',
            'email_status',
            'email_error',
            'whatsapp_status',
            'whatsapp_error',
            'created_at',
            'sent_at',
        ]
        # Only the send function should set these, never the API caller.
        read_only_fields = [
            'id',
            'client_name',
            'email_status',
            'email_error',
            'whatsapp_status',
            'whatsapp_error',
            'created_at',
            'sent_at',
        ]