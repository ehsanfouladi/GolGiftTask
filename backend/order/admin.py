from django.contrib import admin
from django.utils.html import format_html

from .models import Order, Shipment, Driver


class ShipmentInline(admin.StackedInline):
    model = Shipment
    extra = 0
    fk_name = "order"
    readonly_fields = (
        "status",
        "driver",
        "amount",
        "address",
        "note",
        "created_at",
    )
    can_delete = False


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        "human_readable_id",
        "customer",
        "status_badge",
        "shipment_driver",
        "created_at",
        "delivered_at",
        "is_reopenable",
    )

    list_filter = (
        "status",
        "created_at",
        "delivered_at",
    )

    search_fields = (
        "human_readable_id",
        "customer__phone_number",
        "customer__first_name",
        "customer__last_name",
    )

    autocomplete_fields = (
        "customer",
        "shipment",
    )

    readonly_fields = (
        "human_readable_id",
        "created_at",
        "updated_at",
        "delivered_at",
        "is_reopenable",
    )

    ordering = ("-created_at",)

    @admin.display(description="Status", ordering="status")
    def status_badge(self, obj):
        colors = {
            "await_payment": "#d97706",
            "paid": "#2563eb",
            "shipped": "#7c3aed",
            "delivered": "#16a34a",
            "cancelled": "#dc2626",
        }

        return format_html(
            '<strong style="color:{};">{}</strong>',
            colors.get(obj.status, "#6b7280"),
            obj.get_status_display(),
        )

    @admin.display(description="Driver")
    def shipment_driver(self, obj):
        if obj.shipment and obj.shipment.driver:
            return obj.shipment.driver.full_name
        return "-"

@admin.register(Shipment)
class ShipmentAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "driver",
        "status",
        "amount",
        "order_link",
        "created_at",
    )

    list_filter = (
        "status",
        "driver",
    )

    search_fields = (
        "driver__full_name",
        "driver__phone_number",
        "order__human_readable_id",
    )

    autocomplete_fields = ("driver",)

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    @admin.display(description="Order")
    def order_link(self, obj):
        return getattr(obj.order, "human_readable_id", "-")
    
@admin.register(Driver)
class DriverAdmin(admin.ModelAdmin):
    list_display = (
        "full_name",
        "phone_number",
        "vehicle_type",
        "vehicle_color",
        "plate_number",
        "shipment_count",
    )

    search_fields = (
        "full_name",
        "phone_number",
        "vehicle_type",
    )

    list_filter = (
        "vehicle_type",
        "vehicle_color",
    )

    readonly_fields = (
        "plate_number",
        "created_at",
        "updated_at",
    )

    @admin.display(description="Shipments")
    def shipment_count(self, obj):
        return obj.shipments.count()