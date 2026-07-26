from rest_framework.viewsets import ModelViewSet
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from ticket.models import Ticket
from ticket.services import TicketService
from django.contrib.auth import get_user_model
from ticket.serializers import (
    TicketCreateSerializer,
    TicketDetailSerializer,
    TicketListSerializer,
)

User = get_user_model()


class TicketViewSet(ModelViewSet):

    queryset = Ticket.objects.select_related(
        "customer",
        "order",
    ).prefetch_related("messages")

    permission_classes = [
        IsAuthenticated,
    ]

    http_method_names = [
        "get",
        "post",
    ]

    def get_queryset(self):
        if self.request.user.is_staff:
            return self.queryset
        return self.queryset.filter(customer=self.request.user)

    def get_serializer_class(self):
        if self.action == "create":
            return TicketCreateSerializer

        if self.action == "retrieve":
            return TicketDetailSerializer

        return TicketListSerializer

    def create(self, request, *args, **kwargs):

        serializer = self.get_serializer(data=request.data)

        serializer.is_valid(raise_exception=True)
        ticket = serializer.save()
        output_serializer = TicketDetailSerializer(
            ticket,
            context=self.get_serializer_context(),
        )

        return Response(output_serializer.data, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=["post"])
    def close(self, request, pk=None):
        ticket = self.get_object()
        TicketService.close_ticket(ticket=ticket)
        serializer = TicketDetailSerializer(ticket)
        return Response(serializer.data, status=status.HTTP_200_OK)
