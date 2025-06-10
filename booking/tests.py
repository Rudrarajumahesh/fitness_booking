from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from .models import FitnessClass, Booking
from django.utils import timezone
from datetime import timedelta
# Create your tests here.


class BookingAPITestCase(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.class1 = FitnessClass.objects.create(
            name = "Yoga",
            datetime = timezone.now() + timedelta(days=1),
            instructor = "Deepak",
            available_slots = 2
        )
        self.valid_booking_data = {
            "fitness_class": self.class1.id,
            "client_name": "mahesh",
            "client_email": "mahesh@example.com",
        }
    def test_get_classes(self):
        response = self.client.get("/classes/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.json()),1)
    def test_successful_booking(self):
        response = self.client.post("/book/",
        self.valid_booking_data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Booking.objects.count(), 1)
    def test_overbooking(self):
        self.client.post("/book/",self.valid_booking_data, format="json")
        self.client.post("/book/", {
            "fitness_class":self.class1.id,
            "client_name": "Users",
            "client_email": "user2@example.com",
        }, format="json")
        response = self.client.post("/book/", {
            "fitness_class":self.class1.id,
            "client_name": "User",
            "client_email": "user3@example.com",
        }, format="json")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        data = response.json()
        self.assertIn("error", data)
        self.assertEqual(data["error"], "No available slots")
    def test_get_bookings_by_email(self):
        self.client.post("/book/",self.valid_booking_data, format="json")
        response = self.client.get("/bookings/", {"email": "mahesh@example.com"})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        data = response.json()
        self.assertEqual(len(data),1)
        self.assertEqual(data[0]["client_name"], "mahesh")
    def test_invalid_client_name(self):
        response = self.client.post("/book/",{
            "fitness_class":self.class1.id,
            "client_name": "1234",
            "client_email": "mahesh@example.com"
        }, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("client_name", response.json())
        self.assertEqual(response.json()["client_name"][0], "Client name should contain only letters")
    def test_invalid_client_email(self):
        response = self.client.post("/book/",{
            "fitness_class":self.class1.id,
            "client_name": "mahesh",
            "client_email":"invalid-email"
        },format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("client_email", response.json())
        self.assertEqual(response.json()["client_email"][0], "Enter a valid email address.")

