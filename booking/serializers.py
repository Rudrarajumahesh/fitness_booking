from rest_framework import serializers
from .models import FitnessClass, Booking
import re
from .validators import NameEmailValidation


class FitnessClassSerializer(serializers.ModelSerializer):
    class Meta:
        model = FitnessClass
        fields = '__all__'

class BookingSerializer(NameEmailValidation, serializers.ModelSerializer):
    client_name = serializers.CharField()
    client_email = serializers.EmailField()
    class Meta:
        model = Booking
        fields = '__all__'
        read_only_fields = ['booked_at']


