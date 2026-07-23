from ticket.models import Ticket
from accounts.models import User
from order.models import Order
from ticket.services.message_service import MessageService
from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import UploadedFile
from django.db import transaction
from django.utils.translation import gettext_lazy as _
from order.enums import OrderStatus


class TicketService:
    @classmethod
    def _validate_initial_message(
        cls,
        *,
        order: Order,
        body: str,
        attachments: list[UploadedFile] | None
    ) -> None:
        if not body.strip():
            raise ValidationError(_("Cannot create ticket with empty message!"))
        if order.status == OrderStatus.DELIVERED and not attachments:
            raise ValidationError(_("Tickets for delivered order must include attachments"))

    @classmethod
    @transaction.atomic
    def create_ticket(
        cls,
        *,
        customer: User,
        order: Order,
        body: str,
        attachments: list[UploadedFile] | None = None
    ) -> Ticket:
        cls._validate_initial_message(
            order=order,
            body=body,
            attachments=attachments
        )
        if order.customer != customer:
            raise ValidationError(
                _("This order does not belong to this customer")
            )
        ticket = Ticket.objects.filter(order=order).first()
        if ticket:
            if ticket.is_closed:
                if not ticket.can_be_reopened:
                    raise ValidationError(
                        _("This ticket is closed and cannot be reopened")
                    )
                cls.reopen_ticket(ticket=ticket)

        else:
            ticket = Ticket.objects.create(
                customer=customer,
                order=order,
            )
        MessageService.send_customer_message(
            ticket=ticket,
            author=customer,
            body=body,
            attachments=attachments
        )
        return ticket

    @classmethod
    @transaction.atomic
    def close_ticket(cls, *, ticket: Ticket) -> Ticket:
        ticket.close()
        ticket.save(
            update_fields=[
                "status",
                "closed_at"
            ]
        )
        return ticket

    @classmethod
    @transaction.atomic
    def reopen_ticket(
        cls,
        *,
        ticket: Ticket,
            ) -> Ticket:
        if not ticket.can_be_reopened:
            raise ValidationError(
                _("This ticket can no longer be reopened")
            )
        ticket.reopen()
        ticket.save(
            update_fields=[
                "status",
                "closed_at",
                "reopened_count",
            ]
        )
        return ticket
