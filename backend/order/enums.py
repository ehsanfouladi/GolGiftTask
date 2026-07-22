from django.utils.translation import gettext_lazy as _
from django.db import models


class OrderStatus(models.TextChoices):
    AWAIT = "awaiting_payments", _("Awaiting payments")
    PAID = "paid", _("Paid")
    PREP = "in_preparation", _("In preparation")
    SHIPD = "shipped", _("Shipped")
    DLVRD = "delivered", _("Delivered")


class ShippmentStatus(models.TextChoices):
    RCVD = "order_recieved", _("Order Recieved")
    PRCSS = "processing", _("Processing")
    INTRNS = "in_transit", _("In Transit")
    DLVRD = "delivered", _("Delivered")
    DLYD = "delayed", _("Delayed")
    EXCPT = "exception", _("Exception")