from django.urls import path, include
from ticket.views import TicketViewSet, MessageCreateAPIView
from rest_framework.routers import DefaultRouter

router = DefaultRouter()

router.register("", TicketViewSet, basename="ticket")

urlpatterns = [
    path("", include(router.urls)),
    path(
        "<uuid:ticket_id>/messages/",
        MessageCreateAPIView.as_view(),
        name="ticket-message",
    ),
]
