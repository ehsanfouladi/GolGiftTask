from datetime import timedelta
import random

from django.core.management.base import BaseCommand
from django.utils import timezone
from django.contrib.auth import get_user_model

from order.models import Order, Shipment, Driver
from order.enums import OrderStatus, ShipmentStatus, VehiclePlateLetter

from ticket.models import Ticket, TicketMessage
from ticket.enums import TicketStatus, SenderType

User = get_user_model()


class Command(BaseCommand):
    help = "Create demo data for ticket system"

    def handle(self, *args, **options):

        self.stdout.write("Creating demo data...")

        # -----------------------
        # Customers
        # -----------------------

        customers = []

        for i in range(5):
            user, created = User.objects.get_or_create(
                email=f"customer{i}@example.com",
                defaults={
                    "first_name": f"Customer{i}",
                    "last_name": "Demo",
                    "phone_number": f"0912000000{i}",
                },
            )

            if created:
                user.set_password("password")
                user.save()

            customers.append(user)

        # -----------------------
        # Drivers
        # -----------------------

        drivers = []

        for i in range(5):

            driver = Driver.objects.create(
                full_name=f"Driver {i}",
                phone_number=f"0900000000{i}",
                vehicle_type="Toyota Corolla",
                vehicle_color="Black",
                plate_region=26,
                plate_prefix=48 + i,
                plate_letter=VehiclePlateLetter.BE,
                plate_suffix=100 + i,
            )

            drivers.append(driver)

        # -----------------------
        # Orders
        # -----------------------

        orders = []

        statuses = [
            OrderStatus.AWAIT_PAYMENT,
            OrderStatus.PAID,
            OrderStatus.IN_PREPARATION,
            OrderStatus.SHIPPED,
            OrderStatus.DELIVERED,
        ]

        for i in range(25):

            customer = random.choice(customers)
            status = random.choice(statuses)

            shipment = None

            if status in [OrderStatus.SHIPPED, OrderStatus.DELIVERED]:
                shipment = Shipment.objects.create(
                    driver=random.choice(drivers),
                    status=(
                        ShipmentStatus.DELIVERED
                        if status == OrderStatus.DELIVERED
                        else ShipmentStatus.IN_TRANSIT
                    ),
                    address="Demo address",
                    amount=100000,
                )

            order = Order.objects.create(
                customer=customer,
                status=status,
                delivered_at=(
                    timezone.now() - timedelta(days=3)
                    if status == OrderStatus.DELIVERED
                    else None
                ),
                shipment=shipment,
            )

            orders.append(order)

        # -----------------------
        # Tickets
        # -----------------------

        for order in orders[:15]:

            ticket = Ticket.objects.create(
                customer=order.customer,
                order=order,
                status=random.choice(
                    [
                        TicketStatus.OPEN,
                        TicketStatus.PENDING,
                        TicketStatus.CLOSED,
                    ]
                ),
                last_message_at=timezone.now(),
                last_customer_activity=timezone.now(),
            )

            # customer message

            TicketMessage.objects.create(
                ticket=ticket,
                author=order.customer,
                sender_type=SenderType.CUSTOMER,
                body="I have a question about my order.",
            )

            # support reply sometimes

            if random.choice([True, False]):

                staff = User.objects.filter(is_staff=True).first()

                if not staff:
                    staff = User.objects.create(
                        email="support@example.com",
                        first_name="Support",
                        last_name="User",
                        is_staff=True,
                        is_superuser=True,
                    )
                    staff.set_password("password")
                    staff.save()

                TicketMessage.objects.create(
                    ticket=ticket,
                    author=staff,
                    sender_type=SenderType.SUPPORT,
                    body="Our support team checked your request.",
                )

        self.stdout.write(self.style.SUCCESS("Demo data created successfully."))
