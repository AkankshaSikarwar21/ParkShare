
import csv
from pathlib import Path
from datetime import datetime
from decimal import Decimal

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils import timezone

from accounts.models import User
from parking.models import ParkingSpace
from bookings.models import Booking
from payments.models import Payment
from complaints.models import Complaint


class Command(BaseCommand):
    help = "Import fictional ParkShare demo data from CSV files."

    def read_csv(self, filename):
        path = Path("datasets") / filename

        if not path.exists():
            raise CommandError(f"Dataset file not found: {path}")

        with path.open(encoding="utf-8-sig", newline="") as file:
            return list(csv.DictReader(file))

    def parse_datetime(self, value):
        dt = datetime.fromisoformat(value.strip())

        if timezone.is_naive(dt):
            dt = timezone.make_aware(
                dt, timezone.get_current_timezone()
            )

        return dt

    def handle(self, *args, **options):
        try:
            users = self.read_csv("users_demo.csv")
            spaces = self.read_csv("parking_spaces_demo.csv")
            bookings = self.read_csv("bookings_demo.csv")
            payments = self.read_csv("payments_demo.csv")
            complaints = self.read_csv("complaints_demo.csv")

            user_map = {}
            space_map = {}
            booking_map = {}

            counts = {
                "users_created": 0,
                "spaces_created": 0,
                "bookings_created": 0,
                "payments_created": 0,
                "complaints_created": 0,
                "skipped": 0,
            }

            with transaction.atomic():

                # 1. Import demo users
                for row in users:
                    external_id = row["user_id"]
                    username = f"parkshare_demo_{external_id.lower()}"

                    user, created = User.objects.get_or_create(
                        username=username,
                        defaults={
                            "first_name": row["full_name"][:150],
                            "email": row["email"],
                            "phone": row["phone"],
                            "role": row["role"],
                        },
                    )

                    user_map[external_id] = user

                    if created:
                        user.set_unusable_password()
                        user.save(update_fields=["password"])
                        counts["users_created"] += 1

                # 2. Import parking spaces
                for row in spaces:
                    owner = user_map.get(row["owner_user_id"])

                    if not owner:
                        counts["skipped"] += 1
                        continue

                    vehicle = row["vehicle_type"].upper()

                    if vehicle in ("CAR", "SUV"):
                        vehicle_type = "Four Wheeler"
                    elif vehicle == "BIKE":
                        vehicle_type = "Two Wheeler"
                    else:
                        vehicle_type = "Any"

                    available = (
                        row["availability_status"].upper() == "AVAILABLE"
                        and row["approval_status"].upper() == "APPROVED"
                    )

                    space, created = ParkingSpace.objects.get_or_create(
                        owner=owner,
                        title=row["title"],
                        address=row["address"],
                        defaults={
                            "description": row["description"],
                            "city": row["city"],
                            "vehicle_type": vehicle_type,
                            "price_per_hour": Decimal(
                                row["price_per_hour_inr"]
                            ),
                            "is_available": available,
                        },
                    )

                    space_map[row["space_id"]] = space

                    if created:
                        counts["spaces_created"] += 1

                # 3. Import bookings
                for row in bookings:
                    seeker = user_map.get(row["seeker_user_id"])
                    space = space_map.get(row["space_id"])

                    if not seeker or not space:
                        counts["skipped"] += 1
                        continue

                    source_status = row["booking_status"].upper()

                    if source_status == "COMPLETED":
                        status = "CONFIRMED"
                    elif source_status in (
                        "PENDING", "CONFIRMED", "CANCELLED", "REJECTED"
                    ):
                        status = source_status
                    else:
                        status = "PENDING"

                    start_time = self.parse_datetime(
                        row["start_datetime"]
                    )
                    end_time = self.parse_datetime(
                        row["end_datetime"]
                    )

                    if end_time <= start_time:
                        counts["skipped"] += 1
                        continue

                    booking, created = Booking.objects.get_or_create(
                        seeker=seeker,
                        space=space,
                        start_time=start_time,
                        end_time=end_time,
                        defaults={
                            "total_amount": Decimal(
                                row["total_amount_inr"]
                            ),
                            "status": status,
                        },
                    )

                    booking_map[row["booking_id"]] = booking

                    if created:
                        counts["bookings_created"] += 1

                
                # 4. Skip demo payments
                # Demo transactions are fictional and must not appear
                # in live financial reports.
                self.stdout.write(
                    self.style.WARNING(
                        "Skipping demo payments to protect live revenue."
                    )
                )


                # 5. Import complaints
                category_map = {
                    "ACCESS_ISSUE": "PARKING",
                    "CLEANLINESS": "PARKING",
                    "PAYMENT_ISSUE": "PAYMENT",
                    "SAFETY": "OTHER",
                    "OTHER": "OTHER",
                }

                valid_statuses = {
                    "OPEN", "IN_PROGRESS", "RESOLVED", "REJECTED"
                }

                for row in complaints:
                    user = user_map.get(row["raised_by_user_id"])

                    if not user:
                        counts["skipped"] += 1
                        continue

                    category = category_map.get(
                        row["category"].upper(), "OTHER"
                    )

                    status = row["status"].upper()

                    if status not in valid_statuses:
                        status = "OPEN"

                    subject = f"[Demo {row['complaint_id']}] {category}"

                    complaint, created = Complaint.objects.get_or_create(
                        user=user,
                        subject=subject,
                        defaults={
                            "category": category,
                            "description": row["description"],
                            "status": status,
                        },
                    )

                    if created:
                        counts["complaints_created"] += 1

            self.stdout.write("")
            self.stdout.write(
                self.style.SUCCESS("ParkShare demo import completed!")
            )

            for name, value in counts.items():
                self.stdout.write(f"{name}: {value}")

            self.stdout.write(
                self.style.SUCCESS(
                    "Existing records were preserved. "
                    "You can safely run this importer again."
                )
            )

        except Exception as error:
            raise CommandError(
                f"Demo import failed. Database transaction rolled back: {error}"
            ) from error
