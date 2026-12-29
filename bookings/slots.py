from datetime import datetime, time, timedelta
from django.utils import timezone
from .models import Booking


def slot_bounds(day):
    return (
        timezone.make_aware(datetime.combine(day, time.min)),
        timezone.make_aware(datetime.combine(day + timedelta(days=1), time.min)),
    )


def occupied(space, start, end):
    return Booking.objects.filter(
        space=space,
        status__in=[Booking.PENDING, Booking.CONFIRMED],
        start_time__lt=end,
        end_time__gt=start,
    ).exists()


def available_slots(space, day):
    first, last = slot_bounds(day)
    busy = list(Booking.objects.filter(
        space=space, status__in=[Booking.PENDING, Booking.CONFIRMED],
        start_time__lt=last, end_time__gt=first,
    ).values_list("start_time", "end_time"))
    now = timezone.now()
    slots = []
    for hour in range(8, 22):
        start = timezone.make_aware(datetime.combine(day, time(hour)))
        end = start + timedelta(hours=1)
        free = start > now and not any(a < end and b > start for a, b in busy)
        slots.append({
            "value": f"{day.isoformat()}T{hour:02d}:00",
            "label": f"{timezone.localtime(start):%I:%M %p} – {timezone.localtime(end):%I:%M %p}",
            "available": free,
        })
    return slots
