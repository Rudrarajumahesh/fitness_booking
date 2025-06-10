from django.core.management.base import BaseCommand
from booking.models import Booking,FitnessClass


class Command(BaseCommand):
    help = 'Delete all bookings and reset class slots'
    def handle(self, *args, **kwargs):
        Booking.objects.all().delete()
        for fitness_class in FitnessClass.objects.all():
            fitness_class.available_slots = 10
            fitness_class.save()
        self.stdout.write(self.style.SUCCESS('All bookings deleted and reset to 10'))