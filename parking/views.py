
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q

from .models import ParkingSpace
from .forms import ParkingSpaceForm


def home(request):
    spaces = ParkingSpace.objects.filter(is_available=True)[:6]

    return render(request, "parking/home.html", {
        "spaces": spaces
    })


def search_spaces(request):
    spaces = ParkingSpace.objects.filter(is_available=True)

    location = request.GET.get("location", "").strip()
    vehicle = request.GET.get("vehicle", "").strip()
    max_price = request.GET.get("max_price", "").strip()

    if location:
        spaces = spaces.filter(
            Q(city__icontains=location) |
            Q(address__icontains=location) |
            Q(title__icontains=location)
        )

    if vehicle:
        spaces = spaces.filter(
            Q(vehicle_type=vehicle) |
            Q(vehicle_type="Any")
        )

    if max_price:
        try:
            from decimal import Decimal, InvalidOperation
            price = Decimal(max_price)
            if not price.is_finite() or price < 0:
                raise InvalidOperation
            spaces = spaces.filter(price_per_hour__lte=price)
        except (InvalidOperation, ValueError):
            messages.error(request, "Please enter a valid maximum price.")

    return render(request, "parking/search.html", {
        "spaces": spaces,
        "location": location,
        "vehicle": vehicle,
        "max_price": max_price,
    })


@login_required
def add_space(request):
    if request.method == "POST":
        form = ParkingSpaceForm(request.POST)

        if form.is_valid():
            space = form.save(commit=False)
            space.owner = request.user
            space.save()

            messages.success(
                request,
                "Your parking space has been listed successfully!"
            )
            return redirect("my_spaces")

    else:
        form = ParkingSpaceForm()

    return render(request, "parking/add_space.html", {
        "form": form
    })


@login_required
def my_spaces(request):
    spaces = ParkingSpace.objects.filter(owner=request.user)

    return render(request, "parking/my_spaces.html", {
        "spaces": spaces
    })


@login_required
def edit_space(request, space_id):
    space = get_object_or_404(
        ParkingSpace,
        id=space_id,
        owner=request.user
    )

    if request.method == "POST":
        form = ParkingSpaceForm(request.POST, instance=space)

        if form.is_valid():
            form.save()
            messages.success(request, "Parking space updated.")
            return redirect("my_spaces")

    else:
        form = ParkingSpaceForm(instance=space)

    return render(request, "parking/add_space.html", {
        "form": form,
        "editing": True
    })


@login_required
def delete_space(request, space_id):
    space = get_object_or_404(
        ParkingSpace,
        id=space_id,
        owner=request.user
    )

    if request.method == "POST":
        space.delete()
        messages.success(request, "Parking listing deleted.")
        return redirect("my_spaces")

    return render(request, "parking/confirm_delete.html", {
        "space": space
    })
