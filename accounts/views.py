
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.db.models import Q

from .models import User


def register(request):
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        email = request.POST.get("email", "").strip()
        password = request.POST.get("password", "")
        confirm_password = request.POST.get("confirm_password", "")
        role = request.POST.get("role", "SEEKER")
        phone = request.POST.get("phone", "").strip()

        if not username or not email or not password:
            messages.error(request, "Please fill in all required fields.")
            return redirect("register")

        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return redirect("register")

        if len(password) < 8:
            messages.error(request, "Password must contain at least 8 characters.")
            return redirect("register")

        if role not in ["OWNER", "SEEKER", "BOTH"]:
            messages.error(request, "Please select a valid account type.")
            return redirect("register")

        if User.objects.filter(username__iexact=username).exists():
            messages.error(request, "Username already exists.")
            return redirect("register")

        if User.objects.filter(email__iexact=email).exists():
            messages.error(request, "Email already registered.")
            return redirect("register")

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            role=role,
            phone=phone
        )

        login(request, user)

        messages.success(request, "Registration successful! Welcome to ParkShare.")

        return redirect("my_spaces")

    return render(request, "accounts/register.html")


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)

            messages.success(request, "Welcome back to ParkShare!")

            return redirect("my_spaces")

        messages.error(request, "Invalid username or password.")

    return render(request, "accounts/login.html")


@require_POST
@login_required
def logout_view(request):
    logout(request)

    messages.success(request, "You have logged out successfully.")

    return redirect("home")
