
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST

from bookings.models import Booking
from .models import Payment

@login_required
def pay_booking(request, booking_id):
    booking = get_object_or_404(
        Booking,
        id=booking_id,
        seeker=request.user
    )

    if booking.status != "CONFIRMED":
        messages.error(request, "Only confirmed bookings can be paid.")
        return redirect("my_bookings")

    payment, created = Payment.objects.get_or_create(
        booking=booking,
        defaults={
            "amount": booking.total_amount,
            "status": "PENDING"
        }
    )

    if request.method == "POST":
        payment.status = "SUCCESS"
        payment.save()

        messages.success(
            request,
            "Demo payment completed successfully!"
        )
        return redirect("my_bookings")

    return render(
        request,
        "payments/pay.html",
        {"booking": booking, "payment": payment}
    )