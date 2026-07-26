from rest_framework.viewsets import ReadOnlyModelViewSet
from rest_framework.permissions import IsAuthenticated
from order.serializers import OrderDetailSerializer, OrderListSerializer
from order.models import Order


class OrderViewSet(ReadOnlyModelViewSet):
    permission_classes = [
        IsAuthenticated,
    ]
    queryset = Order.objects.all()

    def get_queryset(self):
        queryset = self.queryset
        if not self.request.user.is_staff:
            queryset = queryset.filter(customer=self.request.user)
        return queryset

    def get_serializer_class(self):
        if self.action == "list":
            return OrderListSerializer
        return OrderDetailSerializer
