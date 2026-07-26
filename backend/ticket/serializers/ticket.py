
from django.db.models import Count, OuterRef, Q, Subquery
from ticket.models import TicketMessage
from ticket.enums import SenderType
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
    unanswered_message_count = serializers.SerializerMethodField(read_only=True)
    customer_name = serializers.CharField(source="customer.get_full_name")

    class Meta:
        model = Ticket
        fields = [
            "id",
            "human_readable_id",
            "customer_name",
            "order",
            "status",
            "last_message_at",
            "created_at",
            "can_be_reopened",
            "unanswered_message_count",
        ]

    def get_unanswered_message_count(self, obj):
        last_support_message = (
            obj.messages
            .filter(sender_type=SenderType.SUPPORT)
            .order_by("-created_at")
            .first()
        )

        queryset = obj.messages.filter(
            sender_type=SenderType.CUSTOMER
        )

        if last_support_message:
            queryset = queryset.filter(
                created_at__gt=last_support_message.created_at
            )

        return queryset.count()
    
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
            "can_be_reopened"
        ]
