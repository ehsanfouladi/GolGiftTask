from django.db import models
from core.models import TimeStampedUUIDModel
from ticket.models.message import TicketMessage


class Attachment(TimeStampedUUIDModel):
    message = models.ForeignKey(
        TicketMessage, on_delete=models.CASCADE, related_name="attachments"
    )
    file = models.FileField(upload_to="/message_attachments")
    original_file_name = models.CharField(max_length=255)
    mime_type = models.CharField(max_length=100)
    size = models.PositiveIntegerField()
