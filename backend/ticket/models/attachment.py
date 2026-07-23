import os
import uuid
from django.db import models
from django.utils.translation import gettext_lazy as _
from core.models import TimeStampedUUIDModel
from ticket.models.message import TicketMessage
from ticket.validators import validate_image_size, validate_image_type


def _upload_to(instance, filename):
    ext = os.path.splitext(filename)[1]
    return (
        f"tickets/"
        f"{instance.message.ticket.id}/"
        f"{uuid.uuid4().hex}{ext}"
        )


class Attachment(TimeStampedUUIDModel):
    message = models.ForeignKey(
        TicketMessage, on_delete=models.CASCADE, related_name="attachments",
        validators=[
            validate_image_size,
            validate_image_type,
        ]
    )
    file = models.FileField(upload_to=_upload_to)
    original_filename = models.CharField(max_length=255)
    mime_type = models.CharField(max_length=100)
    file_size = models.PositiveIntegerField()
    
    class Meta:
        verbose_name = _("Attachment")
        verbose_name_plural = _("Attachments")
        ordering = ["created_at"]
        
    def __str__(self):
        return self.original_filename
    
