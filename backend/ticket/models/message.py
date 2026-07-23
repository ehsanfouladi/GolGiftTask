from django.db import models
from core.models import TimeStampedUUIDModel
from ticket.models.ticket import Ticket
from django.contrib.auth import get_user_model
from ticket.enums import SenderType
from django.utils.translation import gettext_lazy as _

User = get_user_model()


class TicketMessage(TimeStampedUUIDModel):
    ticket = models.ForeignKey(
        Ticket, on_delete=models.CASCADE, related_name="messages"
    )
    author = models.ForeignKey(
        User, on_delete=models.PROTECT, related_name="messages", blank=True, null=True
    )
    sender_type = models.CharField(choices=SenderType.choices)
    body = models.TextField()

    class Meta:
        verbose_name = _("Ticket Message")
        verbose_name_plural = "Ticket Messages"
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=("ticket", "created_at")),
            models.Index(fields=("sender_type",)),
        ]

    def __str__(self):
        return f"{self.ticket.human_readable_id} - {self.sender_type}"
