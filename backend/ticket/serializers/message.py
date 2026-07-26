from rest_framework import serializers
from ticket.models import TicketMessage, Attachment
from ticket.services import MessageService


class MessageCreateSerializer(serializers.Serializer):

    body = serializers.CharField()
    attachments = serializers.ListField(
        child=serializers.ImageField(),
        required=False,
        allow_empty=True,
    )

    def create():
        raise NotImplementedError


class CustomerMessageCreateSerializer(MessageCreateSerializer):

    def create(self, validated_data):
        ticket = self.context["ticket"]
        return MessageService.send_customer_message(
            ticket=ticket,
            author=self.context["request"].user,
            **validated_data,
        )


class SupportMessageCreateSerializer(MessageCreateSerializer):

    def create(self, validated_data):
        ticket = self.context["ticket"]
        return MessageService.send_support_message(
            ticket=ticket,
            author=self.context["request"].user,
            **validated_data,
        )


class AttachmentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Attachment
        fields = (
            "id",
            "file",
            "original_filename",
        )


class MessageSerializer(serializers.ModelSerializer):

    author_name = serializers.SerializerMethodField(read_only=True)
    attachments = AttachmentSerializer(
        many=True,
        read_only=True,
    )

    class Meta:
        model = TicketMessage
        fields = [
            "id",
            "author_name",
            "sender_type",
            "body",
            "created_at",
            "attachments",
        ]

    def get_author_name(self, obj):
        return obj.author.get_full_name()
