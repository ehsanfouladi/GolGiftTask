from ticket.models import Ticket, TicketMessage, Attachment
from accounts.models import User
from ticket.enums import SenderType
from django.core.files.uploadedfile import UploadedFile
from django.utils import timezone
from ticket.services.notification_service import NotificationService
from django.db import transaction


class MessageService:

    @classmethod
    def _create_message(
        cls,
        *,
        ticket: Ticket,
        author: User,
        sender_type: SenderType,
        body: str,
        attachments: list[UploadedFile] | None = None,
    ) -> TicketMessage:
        message = TicketMessage.objects.create(
            author=author, ticket=ticket, sender_type=sender_type, body=body
        )
        if attachments:
            for uploaded_file in attachments:
                Attachment.objects.create(
                    message=message,
                    file=uploaded_file,
                    original_filename=uploaded_file.name,
                    mime_type=uploaded_file.content_type,
                    file_size=uploaded_file.size,
                )
        return message

    @classmethod
    @transaction.atomic
    def send_customer_message(
        cls,
        *,
        ticket: Ticket,
        author: User,
        body: str,
        attachments: list[UploadedFile] | None = None,
    ) -> TicketMessage:
        message = cls._create_message(
            ticket=ticket,
            author=author,
            sender_type=SenderType.CUSTOMER,
            body=body,
            attachments=attachments,
        )
        now = timezone.now()
        ticket.last_message_at = now
        ticket.last_customer_activity = now
        ticket.mark_open()
        ticket.save(
            update_fields=[
                "status",
                "last_message_at",
                "last_customer_activity",
            ]
        )

        NotificationService.notify_customer(message.ticket)

        return message

    @classmethod
    @transaction.atomic
    def send_support_message(
        cls,
        *,
        ticket: Ticket,
        author: User,
        body: str,
        attachments: list[UploadedFile] | None = None,
    ) -> TicketMessage:
        message = cls._create_message(
            ticket=ticket,
            author=author,
            sender_type=SenderType.SUPPORT,
            body=body,
            attachments=attachments,
        )
        ticket.last_message_at = timezone.now()
        ticket.mark_pending()
        ticket.save(
            update_fields=[
                "status",
                "last_message_at",
            ]
        )

        NotificationService.notify_customer(message.ticket)
        return message
