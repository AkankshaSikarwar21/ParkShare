# 🚗 ParkShare – Peer-to-Peer Parking Marketplace

**Find parking. Book your space. Earn from unused parking.**

ParkShare is a Django-based peer-to-peer parking marketplace that connects parking space owners with people looking for convenient parking.

The platform allows owners to list available parking spaces and seekers to search for suitable spaces based on location, vehicle type, and price.

---

## 📌 Project Overview

Finding safe and affordable parking can be difficult, especially in crowded residential and commercial areas.

ParkShare aims to solve this problem by allowing people to share unused parking spaces with others.

### 🎯 Objectives

- Make parking spaces easier to discover.
- Help parking owners earn money from unused spaces.
- Provide a simple parking search and booking experience.
- Build a responsive and user-friendly web application.

---

## ✨ Features

### Implemented / Core Functionality

- User registration and login.
- User roles for parking owners and seekers.
- Add and manage parking spaces.
- View your listed parking spaces.
- Search parking spaces by location.
- Filter spaces by vehicle type.
- Filter spaces by maximum hourly price.
- Edit and delete parking listings.

### Additional Modules

- Booking management.
- Payment module.
- Complaint management.

*The additional modules are part of the project structure; their complete workflows and integrations are still being developed and tested.*

### Planned Enhancements

- Interactive map and location-based search.
- GPS-based nearby parking discovery.
- Camera integration.
- Real-time parking availability.
- Email and in-app notifications.
- Parking reviews and ratings.
- Payment gateway integration.
- Owner and seeker dashboards.

---

## 🛠️ Technology Stack

| Category | Technology |
|---|---|
| Backend | Python, Django |
| Frontend | HTML, CSS, JavaScript, Bootstrap |
| Database | SQLite (development), PostgreSQL (deployment) |
| Static Files | WhiteNoise |
| Version Control | Git, GitHub |
| Deployment | Render |
| API / Server | Django, Gunicorn |

---

## 📁 Project Structure

```text
ParkShare/
│
├── accounts/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── parking/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── bookings/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── payments/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   └── admin.py
│
├── complaints/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   └── admin.py
│
├── notifications/
├── reviews/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── templates/
│   ├── accounts/
│   └── parking/
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── manage.py
├── requirements.txt
├── requirements-dev.txt
├── .gitignore
├── .env.example
└── README.md
```

---

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/AkankshaSikarwar21/ParkShare.git
```

### 2. Open the project directory

```bash
cd ParkShare
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a reference.

Add your own secret key and local development settings.

### 7. Apply database migrations

```bash
python manage.py migrate
```

### 8. Run the development server

```bash
python manage.py runserver
```

Open your browser:

http://127.0.0.1:8000/

---

## 🔐 Environment Variables

The project uses environment variables for configuration.

| Variable | Purpose |
|---|---|
| SECRET_KEY | Django secret key |
| DEBUG | Development or production mode |
| ALLOWED_HOSTS | Allowed website hosts |
| CSRF_TRUSTED_ORIGINS | Trusted website origins |
| DATABASE_URL | PostgreSQL database connection |

Never upload your `.env` file or secret keys to GitHub.

---

## 🧪 Development

Run Django system checks:

```bash
python manage.py check
```

Create migrations after model changes:

```bash
python manage.py makemigrations
```

Apply migrations:

```bash
python manage.py migrate
```

Collect static files:

```bash
python manage.py collectstatic --noinput
```

---

## 🚀 Deployment

ParkShare is being prepared for deployment using:

- GitHub for source code.
- Render for hosting.
- PostgreSQL for the production database.
- Gunicorn as the application server.
- WhiteNoise for static file serving.

Deployment configuration and production testing are in progress.

---

## 🔮 Future Scope

- Live parking availability.
- GPS-based discovery.
- Interactive maps.
- Secure online payments.
- Booking confirmations and notifications.
- Reviews and ratings.
- Advanced analytics for parking owners.

---

## 👩‍💻 Developer

**Akanksha Sikarwar**

B.Tech – Artificial Intelligence and Data Science

Samrat Ashok Technological Institute, Vidisha

GitHub: https://github.com/AkankshaSikarwar21

---

## 📄 License

This project is currently developed for educational and portfolio purposes.
