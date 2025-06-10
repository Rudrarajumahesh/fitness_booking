
# 🧘‍♀️ Fitness Class Booking API (Django + DRF)

This is a backend API project built with Django REST Framework for booking fitness classes.  
It allows clients to:
- View all available classes
- Book a class
- Retrieve bookings by email

## ✅ Features

- Django REST Framework
- SQLite as the database
- API for class listing and booking
- Field-level validation
- Overbooking prevention
- Logging using Django’s built-in logging system
- Unit tests using `unittest` and `APIClient`

---

## 🏗️ Tech Stack

- Python 3.10+
- Django 4.x
- Django REST Framework
- SQLite (default)
- Postman for testing
- Logging using `logging` module

---

## 🚀 Setup Instructions

1. **Clone the repo**  
```bash
git clone https://github.com/yourname/fitness-booking-api.git
cd fitness-booking-api
```

2. **Create a virtual environment**  
```bash
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
```

3. **Install dependencies**  
```bash
pip install -r requirements.txt
```

4. **Apply migrations**  
```bash
python manage.py migrate
```

5. **Run the development server**  
```bash
python manage.py runserver
```

---

## 📡 API Endpoints

| Method | Endpoint           | Description                        |
|--------|--------------------|------------------------------------|
| GET    | `/classes/`        | List all fitness classes           |
| POST   | `/book/`           | Book a class                       |
| GET    | `/bookings/?email=example@email.com` | Get bookings by email |

---

## 🛂 Request Body for Booking

```json
{
  "fitness_class": 1,
  "client_name": "Mahesh",
  "client_email": "mahesh@example.com"
}
```

---

## 🧪 Running Tests

To run the unit tests:

```bash
python manage.py test booking
```

All core functionality including booking, overbooking prevention, and validation is tested.

---

## 📄 Logging

All major actions are logged to `booking.log` (created in the project root).

Example:

```
[2025-06-10 17:03:22,102] INFO booking: POST /book - Attempted booking
[2025-06-10 17:03:22,145] INFO booking: Booking successful for mahesh@example.com
[2025-06-10 17:12:03,501] WARNING booking: Overbooking attempt for class ID 1
```

---

## 📁 Project Structure

```
fitness_booking/
├── booking/
│   ├── views.py
│   ├── models.py
│   ├── serializers.py
│   ├── urls.py
│   ├── validators.py
│   ├── tests.py
├── fitness_booking/
│   ├── settings.py
│   ├── urls.py
├── db.sqlite3
├── booking.log
```

---

## 📜 License

MIT License (Optional – add only if needed for submission)
