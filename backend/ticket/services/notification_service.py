import logging
from ticket.tasks import send_email_notification, send_sms_notification

logger = logging.getLogger(__name__)


class NotificationService:
    """
    Placeholder notification service.

    In production this service would integrate with an email
    provider and an SMS gateway. For this assessment we simply
    log notification events.
    """

    @classmethod
    def notify_customer(cls, ticket):
        send_email_notification.enqueue(str(ticket.pk))
        send_sms_notification.enqueue(str(ticket.pk))
