from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Notification


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('event', 'appointment', 'recipient_email',
                    'email_status', 'whatsapp_status', 'created_at')
    list_filter = ('event', 'email_status', 'whatsapp_status')
    search_fields = ('recipient_email', 'recipient_phone', 'appointment__appointment_id')
    readonly_fields = ('created_at', 'sent_at')