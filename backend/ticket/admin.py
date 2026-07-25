from django.contrib import admin

# Register your models here.
from .models import Ticket, TicketMessage, Attachment

@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    pass

@admin.register(TicketMessage)
class TicketMessageAdmin(admin.ModelAdmin):
    pass


@admin.register(Attachment)
class AttachmentAdmin(admin.ModelAdmin):
    pass