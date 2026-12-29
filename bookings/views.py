
from datetime import datetime
from decimal import Decimal, InvalidOperation

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.views.decorators.http import require_POST

from parking.models import ParkingSpace
from .models import Booking

@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(
        seeker=request.user
    ).select_related("space")

    return render(
        request,
        "bookings/booking_history.html",
        {"bookings": bookings}
    )

@login_required
def create_booking(request, parking_id):
    from datetime import date, timedelta
    from django.db import transaction
    from .slots import available_slots, occupied

    space = get_object_or_404(ParkingSpace, id=parking_id, is_available=True)
    if space.owner == request.user:
        messages.error(request, "You cannot book your own parking space.")
        return redirect("search_spaces")

    if request.method == "POST":
        try:
            value = request.POST.get("slot_start", "")
            local_start = datetime.strptime(value, "%Y-%m-%dT%H:%M")
            if local_start.strftime("%Y-%m-%dT%H:%M") != value or local_start.minute != 0 or not 8 <= local_start.hour < 22:
                raise ValueError
            start = timezone.make_aware(local_start)
            end = start + timedelta(hours=1)
            with transaction.atomic():
                space = get_object_or_404(
                    ParkingSpace.objects.select_for_update(), id=parking_id, is_available=True
                )
                if space.owner == request.user or start <= timezone.now() or occupied(space, start, end):
                    raise ValueError
                Booking.objects.create(
                    seeker=request.user, space=space, start_time=start, end_time=end,
                    total_amount=space.price_per_hour,
                )
        except (TypeError, ValueError, OverflowError):
            messages.error(request, "That slot is invalid or no longer available. Please choose another.")
            return redirect("create_booking", parking_id=parking_id)
        messages.success(request, "Your booking request has been submitted.")
        return redirect("my_bookings")

    today = timezone.localdate()
    try:
        day = date.fromisoformat(request.GET.get("date", today.isoformat()))
        if day < today or day == date.max:
            raise ValueError
    except ValueError:
        day = today
        messages.error(request, "Please choose today or a future date.")
    destination = f"{space.address}, {space.city}"
    return render(request, "bookings/booking_form.html", {
        "space": space, "today": today.isoformat(), "selected_date": day.isoformat(),
        "slots": available_slots(space, day), "destination": destination,
    })


@login_required
@require_POST
def cancel_booking(request, booking_id):

    booking = get_object_or_404(
        Booking,
        id=booking_id,
        seeker=request.user
    )

    if booking.status in [Booking.PENDING, Booking.CONFIRMED]:

        booking.status = Booking.CANCELLED
        booking.save(update_fields=["status"])

        messages.success(request, "Booking cancelled successfully.")

    else:
        messages.error(request, "This booking cannot be cancelled.")

    return redirect("my_bookings")

@login_required
@require_POST
def update_booking_status(request, booking_id, status):

    booking = get_object_or_404(
        Booking,
        id=booking_id,
        space__owner=request.user
    )

    if booking.status != Booking.PENDING:
        messages.error(request, "This booking has already been processed.")
        return redirect("dashboard")

    if status not in [Booking.CONFIRMED, Booking.REJECTED]:
        messages.error(request, "Invalid booking status.")
        return redirect("dashboard")

    booking.status = status
    booking.save(update_fields=["status"])

    messages.success(
        request,
        f"Booking {status.lower()} successfully."
    )

    return redirect("dashboard")