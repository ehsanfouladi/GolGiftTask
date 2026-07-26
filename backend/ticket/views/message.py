from rest_framework.generics import CreateAPIView
from ticket.models import TicketMessage, Ticket
from ticket.serializers import (
    CustomerMessageCreateSerializer,
    SupportMessageCreateSerializer,
    MessageSerializer,
)
import traceback
# from rest_framework.views import APIView
from django.shortcuts import get_object_or_404
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status


class MessageCreateAPIView(CreateAPIView):
    queryset = TicketMessage.objects.all()
    permission_classes = [IsAuthenticated]

    def get_serializer_class(self):
        if self.request.user.is_staff:
            return SupportMessageCreateSerializer
        return CustomerMessageCreateSerializer

    def get_serializer_context(self):
        context = super().get_serializer_context()
        if self.request.user.is_staff:
            ticket = get_object_or_404(Ticket, pk=self.kwargs["ticket_id"])
        else:
            ticket = get_object_or_404(
                Ticket, pk=self.kwargs["ticket_id"], customer=self.request.user
            )
        context["ticket"] = ticket
        return context

    def create(self, request, *args, **kwargs):
        print("FILES:", request.FILES)
        print("DATA:", request.data)
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        message = serializer.save()

        return Response(
            MessageSerializer(message).data,
            status=status.HTTP_201_CREATED,
        )

    def dispatch(self, request, *args, **kwargs):
        try:
            return super().dispatch(request, *args, **kwargs)
        except Exception:
            traceback.print_exc()
            raise
