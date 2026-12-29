from decimal import Decimal
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.db import transaction
from parking.models import ParkingSpace


# Approximate building-area coordinates. Bays and prices are fictional.
SPOTS = [
    ("Lodha World One", "Senapati Bapat Marg, Lower Parel", "18.9946", "72.8235", "70"),
    ("Rustomjee Seasons", "Kala Nagar, Bandra East", "19.0650", "72.8540", "90"),
    ("Oberoi Sky City", "Dattapada Road, Borivali East", "19.2213", "72.8650", "55"),
]


class Command(BaseCommand):
    help = "Create fictional demo parking bays near Mumbai residential buildings."

    def add_arguments(self, parser):
        parser.add_argument("--confirm-demo", action="store_true", help="Allow creating demo listings in this database.")

    @transaction.atomic
    def handle(self, *args, **options):
        if not options["confirm_demo"]:
            self.stdout.write("No changes made. Run with --confirm-demo on your demo database.")
            return
        user, created = get_user_model().objects.get_or_create(
            username="parkshare_mumbai_demo",
            defaults={"role": "OWNER"},
        )
        if created:
            user.set_unusable_password()
            user.save(update_fields=["password"])
        else:
            self.stdout.write("Demo owner already exists; existing account left unchanged.")
        count = 0
        for building, address, lat, lng, price in SPOTS:
            _, added = ParkingSpace.objects.get_or_create(
                owner=user, title=f"DEMO - {building} parking",
                defaults={
                    "address": address, "city": "Mumbai",
                    "description": "Fictional demonstration bay near this building. No real parking access is offered. Coordinates are approximate.",
                    "vehicle_type": "Four Wheeler", "price_per_hour": Decimal(price),
                    "latitude": Decimal(lat), "longitude": Decimal(lng), "is_available": True,
                },
            )
            count += int(added)
        self.stdout.write(self.style.SUCCESS(f"Created {count} demo parking listings."))
