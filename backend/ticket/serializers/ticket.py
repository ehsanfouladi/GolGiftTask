from rest_framework import serializers
from order.models import Order
from ticket.services import TicketService
from ticket.models import Ticket
from ticket.serializers.message import MessageSerializer


class TicketCreateSerializer(serializers.Serializer):
    order = serializers.PrimaryKeyRelatedField(queryset=Order.objects.all())
    body = serializers.CharField()
    attachments = serializers.ListField(
        child=serializers.ImageField(),
        required=False,
        allow_empty=True,
    )

    def create(self, validated_data):
        request = self.context["request"]
        return TicketService.create_ticket(
            customer=request.user,
            **validated_data,
        )


class TicketListSerializer(serializers.ModelSerializer):

    order = serializers.CharField(source="order.human_readable_id", read_only=True)

    class Meta:
        model = Ticket
        fields = [
            "id",
            "human_readable_id",
            "order",
            "status",
            "last_message_at",
            "created_at",
        ]


class TicketDetailSerializer(serializers.ModelSerializer):

    messages = MessageSerializer(
        many=True,
        read_only=True,
    )
    order_human = serializers.CharField(source="order.human_readable_id", read_only=True)

    class Meta:
        model = Ticket
        fields = [
            "id",
            "human_readable_id",
            "order_human",
            "order",
            "status",
            "last_message_at",
            "created_at",
            "messages",
        ]
