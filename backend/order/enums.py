from django.utils.translation import gettext_lazy as _
from django.db import models


class OrderStatus(models.TextChoices):
    AWAIT = "awaiting_payments", _("Awaiting payments")
    PAID = "paid", _("Paid")
    PREP = "in_preparation", _("In preparation")
    SHIPD = "shipped", _("Shipped")
    DLVRD = "delivered", _("Delivered")
