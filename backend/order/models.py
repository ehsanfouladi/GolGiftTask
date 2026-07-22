from django.utils import timezone
from django.db import models
from core.models import TimeStampedUUIDModel
from order.enums import OrderStatus, ShippmentStatus
from django.contrib.auth import get_user_model
from django.utils.translation import gettext_lazy as _
User = get_user_model()


class Order(TimeStampedUUIDModel):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="orders")
    human_readable_id = models.CharField(max_length=24, unique=True)
    status = models.CharField(choices=OrderStatus.choices, default=OrderStatus.AWAIT)
    amount = models.DecimalField(max_digits=15, decimal_places=2, verbose_name=_("Amount (Before Discount)"))
    discount_amount = models.DecimalField(max_digits=15, decimal_places=2, verbose_name=_("Discount Amount"))
    total_due = models.DecimalField(max_digits=15, decimal_places=2, verbose_name=_("Total Due (Amount - Discount)"))
    due_date = models.DateField(null=True, blank=True, verbose_name=_("Due Date"))
    paid_at = models.DateTimeField(blank=True, null=True, verbose_name=_("Paid At"))
    shippment = models.OneToOneField("Shippment", on_delete=models.CASCADE, related_name="orders", blank=True, null=True)

    class Meta:
        verbose_name = _("Order")
        verbose_name_plural = _("Orders")
        indexes = [
            models.Index(fields=("created_at",)),
            models.Index(fields=("status",))
        ]

    def save(self, *args, **kwargs):
        if not self.human_readable_id:
            self.human_readable_id = f"ORD-{timezone.now():%Y%m%d}-{str(self.id).split("-")[0].upper()}"
        return super().save(**args, **kwargs)

    def __str__(self):
        return f"{self.get_type_display()} {self.user.get_full_name}-{self.human_readable_id}"


class Shippment(TimeStampedUUIDModel):
    driver = models.ForeignKey(
        "Driver",
        on_delete=models.CASCADE,
        related_name="shippments",
        blank=True,
        null=True
        )
    status = models.CharField(choices=ShippmentStatus.choices, max_length=6)
    address = models.TextField()
    amount = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        default=0,
        )
    note = models.TextField(blank=True, null=True)
    
    class Meta:
        verbose_name = _("Shippment")
        verbose_name_plural = _("Shippments")
        indexes = [
            models.Index(fields=("created_at")),
            models.Index(fields=("updated_at")),
            models.Index(fields=("status")),
        ]

    def __str__(self):
        return f"{self.}"