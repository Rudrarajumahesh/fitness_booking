from django.core.management.base import BaseCommand
from booking.models import FitnessClass
from django.utils import timezone
from datetime import timedelta


class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        FitnessClass.objects.all().delete()
        now = timezone.now()
        classes = [
            {"name": "Yoga", "instructor": "Deepak", "time": now + timedelta(days=1)},
            {"name": "Zumba", "instructor": "Ravi", "time": now + timedelta(days=2)},
            {"name": "HIIT", "instructor": "Meera", "time": now + timedelta(days=3)},
        ]
        for cls in classes:
            FitnessClass.objects.create(name=cls["name"],
                                        instructor=cls["instructor"],
                                        datetime=cls["time"],
                                        available_slots=10)
        self.stdout.write("seed data created")