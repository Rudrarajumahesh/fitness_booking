from django.urls import path
from .views import ClassListAPIView, BookingCreateAPIView, BookingListByEmailAPIView

urlpatterns = [
    path('classes/', ClassListAPIView.as_view()),
    path('book/',BookingCreateAPIView.as_view()),
    path('bookings/', BookingListByEmailAPIView.as_view()),
]