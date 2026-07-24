from rest_framework import serializers
from order.models import Order, Driver, Shipment


class OrderListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ["id", "human_readable_id", "status",]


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

    class Meta:
        model = Order
        fields = ["id", "human_readable_id", "status", "shipment"]
