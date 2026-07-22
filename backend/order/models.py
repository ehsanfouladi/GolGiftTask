from django.utils import timezone
from django.db import models
from core.models import TimeStampedUUIDModel
from order.enums import OrderStatus
from django.contrib.auth import get_user_model
from django.utils.translation import gettext_lazy as _
User = get_user_model()


class Order(TimeStampedUUIDModel):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="orders")
    human_readable_id = models.CharField(max_length=24, unique=True)
    status = models.CharField(choices=OrderStatus.choices, default=OrderStatus.AWAIT)
    amount = models.BigIntegerField(verbose_name=_("Amount (Before Discount)"))
    discount_amount = models.BigIntegerField(verbose_name=_("Discount Amount"))
    total_due = models.BigIntegerField(verbose_name=_("Total Due (Amount - Discount)"))
    due_date = models.DateField(null=True, blank=True, verbose_name=_("Due Date"))
    paid_at = models.DateTimeField(blank=True, null=True, verbose_name=_("Paid At"))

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
