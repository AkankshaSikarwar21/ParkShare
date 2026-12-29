
from datetime import timedelta

from django.contrib.auth.decorators import user_passes_test
from django.db.models import Sum, Count
from django.db.models.functions import TruncDate
from django.shortcuts import render
from django.utils import timezone

from accounts.models import User
from parking.models import ParkingSpace
from bookings.models import Booking
from payments.models import Payment
from complaints.models import Complaint


def admin_required(user):
    return user.is_authenticated and user.is_staff


@user_passes_test(admin_required, login_url="login")
def dashboard(request):

    total_users = User.objects.count()
    total_spaces = ParkingSpace.objects.count()
    available_spaces = ParkingSpace.objects.filter(
        is_available=True
    ).count()

    total_bookings = Booking.objects.count()

    pending_bookings = Booking.objects.filter(
        status="PENDING"
    ).count()

    confirmed_bookings = Booking.objects.filter(
        status="CONFIRMED"
    ).count()

    cancelled_bookings = Booking.objects.filter(
        status="CANCELLED"
    ).count()

    total_revenue = Payment.objects.filter(
        status="SUCCESS"
    ).aggregate(total=Sum("amount"))["total"] or 0

    total_payments = Payment.objects.count()

    successful_payments = Payment.objects.filter(
        status="SUCCESS"
    ).count()

    open_complaints = Complaint.objects.filter(
        status__in=["OPEN", "IN_PROGRESS"]
    ).count()

    total_complaints = Complaint.objects.count()

    recent_bookings = Booking.objects.select_related(
        "seeker", "space"
    ).order_by("-created_at")[:5]

    recent_payments = Payment.objects.select_related(
        "booking", "booking__seeker"
    ).order_by("-created_at")[:5]

    recent_complaints = Complaint.objects.select_related(
        "user"
    ).order_by("-created_at")[:5]

    today = timezone.localdate()
    start_date = today - timedelta(days=6)

    booking_trends = (
        Booking.objects.filter(created_at__date__gte=start_date)
        .annotate(day=TruncDate("created_at"))
        .values("day")
        .annotate(total=Count("id"))
        .order_by("day")
    )

    trend_lookup = {
        item["day"]: item["total"]
        for item in booking_trends
    }

    chart_labels = []
    chart_data = []

    for day_offset in range(7):
        current_day = start_date + timedelta(days=day_offset)
        chart_labels.append(current_day.strftime("%d %b"))
        chart_data.append(trend_lookup.get(current_day, 0))

    context = {
        "total_users": total_users,
        "total_spaces": total_spaces,
        "available_spaces": available_spaces,
        "total_bookings": total_bookings,
        "pending_bookings": pending_bookings,
        "confirmed_bookings": confirmed_bookings,
        "cancelled_bookings": cancelled_bookings,
        "total_revenue": total_revenue,
        "total_payments": total_payments,
        "successful_payments": successful_payments,
        "open_complaints": open_complaints,
        "total_complaints": total_complaints,
        "recent_bookings": recent_bookings,
        "recent_payments": recent_payments,
        "recent_complaints": recent_complaints,
        "chart_labels": chart_labels,
        "chart_data": chart_data,
    }

    return render(request, "admin_panel/dashboard.html", context)
