from rest_framework import serializers
from order.models import Order, Driver, Shipment


class OrderListSerializer(serializers.ModelSerializer):

    has_ticket = serializers.SerializerMethodField(read_only=True)
    ticket_status = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Order
        fields = ["id", "human_readable_id", "status", "has_ticket", "ticket_status"]

    def get_has_ticket(self, obj):
        try:
            if obj.ticket:
                return True
        except Exception:
            return False

    def get_ticket_status(self, obj):
        try:
            if obj.ticket:
                return obj.ticket.status
        except Exception:
            return None


class DriverSerializer(serializers.ModelSerializer):
    class Meta:
        model = Driver
        fields = "__all__"


class ShipmentSerializer(serializers.ModelSerializer):
    driver = DriverSerializer(read_only=True)

    class Meta:
        model = Shipment
        fields = [
            "driver",
            "status",
            "address",
            "amount",
            "note",
        ]


class OrderDetailSerializer(serializers.ModelSerializer):
    shipment = ShipmentSerializer(read_only=True)
    ticket_id = serializers.SerializerMethodField(read_only=True)
    has_ticket = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Order
        fields = [
            "id",
            "human_readable_id",
            "status",
            "shipment",
            "has_ticket",
            "ticket_id",
        ]

    def get_ticket_id(self, obj):
        try:
            if obj.ticket:
                return obj.ticket.id
        except Exception:
            return None

    def get_has_ticket(self, obj):
        try:
            if obj.ticket:
                return True
        except Exception:
            return False
