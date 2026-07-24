import logging

from django.tasks import task

from ticket.models import Ticket

logger = logging.getLogger(__name__)


@task
def send_email_notification(ticket_id: str):
    ticket = Ticket.objects.select_related("customer").get(pk=ticket_id)

    logger.info(
        "EMAIL | ticket=%s | customer=%s",
        ticket.human_readable_id,
        ticket.customer.email,
    )


@task
def send_sms_notification(ticket_id: str):
    ticket = Ticket.objects.select_related("customer").get(pk=ticket_id)

    logger.info(
        "SMS | ticket=%s | customer=%s",
        ticket.human_readable_id,
        ticket.customer.phone_number,
    )
