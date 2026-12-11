
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_POST

from .models import Complaint

@login_required
def create_complaint(request):

    if request.method == "POST":

        category = request.POST.get("category")
        subject = request.POST.get("subject", "").strip()
        description = request.POST.get("description", "").strip()

        if not category or not subject or not description:
            messages.error(request, "Please complete all complaint fields.")
            return redirect("create_complaint")

        if category not in dict(Complaint.CATEGORY_CHOICES):
            messages.error(request, "Please select a valid category.")
            return redirect("create_complaint")

        Complaint.objects.create(
            user=request.user,
            category=category,
            subject=subject,
            description=description
        )

        messages.success(request, "Your complaint has been submitted.")
        return redirect("my_complaints")

    return render(request, "complaints/create.html")

@login_required
def my_complaints(request):

    complaints = Complaint.objects.filter(user=request.user)

    return render(
        request,
        "complaints/my_complaints.html",
        {"complaints": complaints}
    )

@login_required
def complaint_detail(request, complaint_id):

    complaint = get_object_or_404(
        Complaint,
        id=complaint_id,
        user=request.user
    )

    return render(
        request,
        "complaints/detail.html",
        {"complaint": complaint}
    )

@login_required
@require_POST
def delete_complaint(request, complaint_id):

    complaint = get_object_or_404(
        Complaint,
        id=complaint_id,
        user=request.user
    )

    if complaint.status == "OPEN":
        complaint.delete()
        messages.success(request, "Complaint deleted successfully.")
    else:
        messages.error(request, "Only open complaints can be deleted.")

    return redirect("my_complaints")