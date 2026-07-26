from django.contrib import admin
from django.utils.html import format_html

from .models import Ticket, TicketMessage, Attachment


class AttachmentInline(admin.TabularInline):
    model = Attachment
    extra = 0
    readonly_fields = (
        "file",
        "original_filename",
        "mime_type",
        "file_size",
        "created_at",
    )


class TicketMessageInline(admin.StackedInline):
    model = TicketMessage
    extra = 0
    readonly_fields = (
        "author",
        "sender_type",
        "body",
        "created_at",
    )
    show_change_link = True


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = (
        "human_readable_id",
        "customer",
        "order",
        "colored_status",
        "last_message_at",
        "created_at",
        "reopened_count",
        "can_be_reopened",
    )

    list_filter = (
        "status",
        "created_at",
        "last_message_at",
    )

    search_fields = (
        "human_readable_id",
        "order__human_readable_id",
        "customer__phone_number",
        "customer__first_name",
        "customer__last_name",
    )

    ordering = ("-created_at",)

    readonly_fields = (
        "human_readable_id",
        "created_at",
        "updated_at",
        "closed_at",
        "last_message_at",
        "last_customer_activity",
        "reopened_count",
        "can_be_reopened",
    )

    autocomplete_fields = (
        "customer",
        "order",
    )

    inlines = [TicketMessageInline]

    @admin.display(description="Status", ordering="status")
    def colored_status(self, obj):
        colors = {
            "open": "#16a34a",
            "pending": "#d97706",
            "closed": "#dc2626",
        }

        return format_html(
            '<strong style="color:{};">{}</strong>',
            colors.get(obj.status, "#6b7280"),
            obj.get_status_display(),
        )
        
@admin.register(TicketMessage)
class TicketMessageAdmin(admin.ModelAdmin):
    list_display = (
        "ticket",
        "sender_type",
        "author",
        "short_body",
        "created_at",
    )

    list_filter = (
        "sender_type",
        "created_at",
    )

    search_fields = (
        "ticket__human_readable_id",
        "body",
        "author__phone_number",
        "author__first_name",
        "author__last_name",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    autocomplete_fields = (
        "ticket",
        "author",
    )

    inlines = [AttachmentInline]

    @admin.display(description="Message")
    def short_body(self, obj):
        if len(obj.body) <= 80:
            return obj.body
        return obj.body[:80] + "..."
    
@admin.register(Attachment)
class AttachmentAdmin(admin.ModelAdmin):
    list_display = (
        "original_filename",
        "message",
        "mime_type",
        "human_size",
        "created_at",
    )

    list_filter = (
        "mime_type",
        "created_at",
    )

    search_fields = (
        "original_filename",
        "message__ticket__human_readable_id",
    )

    readonly_fields = (
        "file",
        "original_filename",
        "mime_type",
        "file_size",
        "created_at",
        "updated_at",
    )

    autocomplete_fields = ("message",)

    @admin.display(description="Size")
    def human_size(self, obj):
        size = obj.file_size

        for unit in ["B", "KB", "MB", "GB"]:
            if size < 1024:
                return f"{size:.1f} {unit}"
            size /= 1024

        return f"{size:.1f} TB"