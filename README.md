# ParkShare

A Django parking marketplace for discovering, listing and requesting parking spaces. Built with Python, Django, JavaScript, Bootstrap and CSS.

## What it does

- Owners can create, edit and remove parking listings with hourly rates, vehicle types and optional coordinates.
- Seekers can filter listings by location, vehicle type and maximum price.
- The Mumbai city guide features a scroll-driven vehicle tour, landmark stops, parking pins, map controls and light/dark themes.
- The booking page offers one-hour slots, shows unavailable times and checks for overlapping pending or confirmed bookings.
- A local animated street scene previews car, bike and bus traffic. Destination directions open in Google Maps.
- Booking history supports cancellation. Owners can process booking requests through the application.

The illustrated map works locally. Street tiles use OpenFreeMap and optional road routing uses the public OSRM demo service. These external services require internet access and have no uptime guarantee. The city tour and traffic scene are illustrative, not live vehicle tracking.

## Run locally

Use Python 3.13 and Git.

```powershell
git clone https://github.com/AkankshaSikarwar21/ParkShare.git
cd ParkShare
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Copy `.env.example` to `.env` and configure local settings. Set `DEBUG=True`, a local `SECRET_KEY` and `ALLOWED_HOSTS=localhost,127.0.0.1`. Leave `DATABASE_URL` unset to use SQLite.

```powershell
python manage.py migrate
python manage.py seed_mumbai_demo --confirm-demo
python manage.py runserver
```

Open http://127.0.0.1:8000/ . Register a seeker account, search for a listing and choose an available slot. The seed command creates fictional demo bays near real Mumbai buildings with approximate coordinates and sample prices. Run it only against a demo database.

## Checks

```powershell
python manage.py check
python manage.py test bookings
```

## Deployment

For a hosted environment, configure a Python service with PostgreSQL and set `SECRET_KEY`, `DEBUG=False`, `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS` and `DATABASE_URL` in the host's environment settings. Use your actual HTTPS origin for the trusted origin.

Build with `python -m pip install -r requirements.txt` and `python manage.py collectstatic --noinput`. Apply migrations against the intended database with `python manage.py migrate`. Start the service with `gunicorn config.wsgi:application`.

Hosted deployment and a public URL depend on your hosting account. Keep demo seeding separate from a production database.

## Project highlights

**ParkShare | Django, Python, JavaScript, PostgreSQL, OpenStreetMap**

- Developed a peer-to-peer parking marketplace with owner listings, filtered discovery and time-slot booking.
- Built a scroll-driven Mumbai map experience with interactive parking markers, animated vehicles and responsive light/dark themes.
- Implemented booking overlap checks, hourly pricing and cancellation workflows using Django models and views.

## Developer

Akanksha Sikarwar · [GitHub](https://github.com/AkankshaSikarwar21)

Developed for educational and portfolio purposes.
