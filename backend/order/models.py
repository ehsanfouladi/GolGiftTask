from django.utils import timezone
from django.db import models
from core.models import TimeStampedUUIDModel
from order.enums import OrderStatus, ShipmentStatus, VehiclePlateLetter
from django.contrib.auth import get_user_model
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils.translation import gettext_lazy as _

User = get_user_model()


class Order(TimeStampedUUIDModel):
    customer = models.ForeignKey(User, on_delete=models.CASCADE, related_name="orders")
    human_readable_id = models.CharField(max_length=24, unique=True)
    status = models.CharField(
        choices=OrderStatus.choices, default=OrderStatus.AWAIT_PAYMENT, max_length=17
    )
    delivered_at = models.DateTimeField(
        blank=True, null=True, verbose_name=_("Delivered At")
    )
    shipment = models.OneToOneField(
        "Shipment",
        on_delete=models.CASCADE,
        related_name="order",
        blank=True,
        null=True,
    )

    # amount = models.DecimalField(max_digits=15, decimal_places=2, verbose_name=_("Amount (Before Discount)"))
    # discount_amount = models.DecimalField(max_digits=15, decimal_places=2, verbose_name=_("Discount Amount"))
    # total_due = models.DecimalField(max_digits=15, decimal_places=2, verbose_name=_("Total Due (Amount - Discount)"))
    # due_date = models.DateField(null=True, blank=True, verbose_name=_("Due Date"))
    # paid_at = models.DateTimeField(blank=True, null=True, verbose_name=_("Paid At"))

    class Meta:
        verbose_name = _("Order")
        verbose_name_plural = _("Orders")
        indexes = [
            models.Index(fields=("created_at",)),
            models.Index(fields=("status",)),
            models.Index(fields=("customer",)),
        ]

    def save(self, *args, **kwargs):
        if not self.human_readable_id:
            self.human_readable_id = (
                f"ORD-{timezone.now():%Y%m%d}-{str(self.id).split("-")[0].upper()}"
            )
        return super().save(**args, **kwargs)

    @property
    def is_reopenable(self):
        if self.status != OrderStatus.DELIVERED:
            return False
        if not self.delivered_at:
            return False
        return (timezone.now() - self.delivered_at).days <= 7

    def __str__(self):
        return self.human_readable_id


class Shipment(TimeStampedUUIDModel):
    driver = models.ForeignKey(
        "Driver",
        on_delete=models.CASCADE,
        related_name="shipments",
        blank=True,
        null=True,
    )
    status = models.CharField(choices=ShipmentStatus.choices, max_length=15)
    address = models.TextField()
    amount = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        default=0,
    )
    note = models.TextField(blank=True, null=True)

    class Meta:
        verbose_name = _("Shipment")
        verbose_name_plural = _("Shipments")
        indexes = [
            models.Index(fields=("status",)),
            models.Index(fields=("driver",)),
        ]


class Driver(TimeStampedUUIDModel):
    full_name = models.CharField(max_length=250)
    phone_number = models.CharField(max_length=20)
    vehicle_type = models.CharField(max_length=150)
    vehicle_color = models.CharField(max_length=50)
    plate_region = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(10), MaxValueValidator(100)]
    )
    plate_prefix = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(10), MaxValueValidator(100)]
    )
    plate_letter = models.CharField(choices=VehiclePlateLetter.choices, max_length=5)
    plate_suffix = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(100), MaxValueValidator(1000)]
    )

    @property
    def plate_number(self):
        return (
            f"ایران {self.plate_region} | "
            f"{self.plate_prefix:02d}"
            f"{self.plate_letter}"
            f"{self.plate_suffix:03d}"
        )

    def __str__(self):
        return f"{self.full_name} - {self.vehicle_type}"
