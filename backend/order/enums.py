from django.utils.translation import gettext_lazy as _
from django.db import models


class OrderStatus(models.TextChoices):
    AWAIT_PAYMENT = "awaiting_payments", _("Awaiting payments")
    PAID = "paid", _("Paid")
    IN_PREPARATION = "in_preparation", _("In preparation")
    SHIPPED = "shipped", _("Shipped")
    DELIVERED = "delivered", _("Delivered")


class ShipmentStatus(models.TextChoices):
    ORDER_RECIVED = "order_recieved", _("Order Recieved")
    PROCESSING = "processing", _("Processing")
    IN_TRANSIT = "in_transit", _("In Transit")
    DELIVERED = "delivered", _("Delivered")
    DELAYED = "delayed", _("Delayed")
    EXCEPTION = "exception", _("Exception")


class VehiclePlateLetter(models.TextChoices):
    BE = "ب", "ب"
    JIM = "ج", "ج"
    DAAL = "د", "د"
    SIN = "س", "س"
    SAAD = "ص", "ص"
    TA = "ط", "ط"
    GHAAF = "ق", "ق"
    LAAM = "ل", "ل"
    MIM = "م", "م"
    NOON = "ن", "ن"
    VAAV = "و", "و"
    HE = "هـ", "هـ"
    ZH = "ژ‍‍", "ژ‍‍"
    ALEF = "الف", "الف"
    PE = "پ", "پ"
    TE = "ت", "ت"
    SE = "ث", "ث"
    ZE = "ز", "ز"
    SHIN = "ش", "ش"
    AIN = "ع", "ع"
    FE = "ف", "ف"
    KAAF = "ک", "ک"
    GAAF = "گ", "گ"
