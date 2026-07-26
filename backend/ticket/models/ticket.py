from django.db import models
from django.contrib.auth import get_user_model
from django.utils.translation import gettext_lazy as _
from django.utils import timezone
from core.models import TimeStampedUUIDModel
from order.models import Order
from ticket.enums import TicketStatus
from rest_framework.exceptions import ValidationError

User = get_user_model()


class Ticket(TimeStampedUUIDModel):
    customer = models.ForeignKey(User, on_delete=models.CASCADE, related_name="tickets")
    order = models.OneToOneField(Order, on_delete=models.CASCADE, related_name="ticket")
    status = models.CharField(
        max_length=7, choices=TicketStatus.choices, default=TicketStatus.OPEN
    )
    last_message_at = models.DateTimeField(blank=True, null=True)
    human_readable_id = models.CharField(
        max_length=20,
        unique=True,
        editable=False,
    )
    last_customer_activity = models.DateTimeField(blank=True, null=True)
    reopened_count = models.PositiveIntegerField(default=0)
    closed_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        verbose_name = _("Ticket")
        verbose_name_plural = _("Tickets")
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=("customer",)),
            models.Index(fields=("order",)),
            models.Index(fields=("status",)),
            models.Index(fields=("last_message_at",)),
        ]

    @property
    def is_open(self) -> bool:
        return self.status == TicketStatus.OPEN

    @property
    def is_closed(self) -> bool:
        return self.status == TicketStatus.CLOSED

    @property
    def can_be_reopened(self) -> bool:
        return self.is_closed and self.order.is_reopenable

    @property
    def awaiting_customer(self) -> bool:
        return self.status == TicketStatus.PENDING

    def close(self):
        if self.is_closed:
            return
        self.status = TicketStatus.CLOSED
        self.closed_at = timezone.now()
        return self

    def reopen(self):
        if not self.is_closed:
            raise ValidationError({"detail": _("Only closed tickets can be reopened!")})
        self.status = TicketStatus.OPEN
        self.closed_at = None
        self.reopened_count += 1
        return self

    def mark_pending(self):
        if self.is_closed:
            raise ValidationError({"detail": _("This ticket is closed!")})
        self.status = TicketStatus.PENDING
        return self

    def mark_open(self):

        if self.is_closed:
            raise ValidationError({"detail": _("This ticket is closed!")})
        self.status = TicketStatus.OPEN
        return self

    def save(self, *args, **kwargs):
        if not self.human_readable_id:
            self.human_readable_id = f"TCK-{self.id.hex[:8].upper()}"
            # update_fields = kwargs.get("update_fields")
            # if update_fields is not None:
            #     kwargs["update_fields"] = set(update_fields) | {"human_readable_id"}
        return super().save(*args, **kwargs)

    def __str__(self):
        return f"Ticket #{self.order.human_readable_id}"
