from django.shortcuts import render
from rest_framework import generics,status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import FitnessClass, Booking
from .serializers import FitnessClassSerializer, BookingSerializer
import logging
# Create your views here.

# Get logger for the 'booking' app
logger = logging.getLogger('booking')


'''
API view to list all fitness classes
Route: GET /classes/
'''
class ClassListAPIView(generics.ListAPIView):
    logger.info("GET /classes - Fetching all fitness classes")
    queryset = FitnessClass.objects.all()
    serializer_class = FitnessClassSerializer


'''
API view to handle booking a fitness class
Route: POST /book/
Request data: {
    "fitness_class": <int>,
    "client_name": <str>,
    "client_email": <str>,
    }
'''
class BookingCreateAPIView(APIView):
    def post(self, request):
        logger.info(f"POST /book - Attempted booking: {request.data}")
        class_id = request.data.get('fitness_class')
        try:
            fitness_class = FitnessClass.objects.get(id=class_id)
        except FitnessClass.DoesNotExist:
            logger.warning(f"Class ID {class_id} does not exist")
            return Response({'error': 'Class not found'}, status=status.HTTP_404_NOT_FOUND)

        # check for slot availability
        if fitness_class.available_slots == 0:
            logger.warning(f"Overbooking attempted booking for class ID")
            return Response({'error': 'No available slots'}, status=status.HTTP_404_NOT_FOUND)

        # Validate and save booking
        serializer = BookingSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            fitness_class.available_slots -= 1
            fitness_class.save()
            logger.info(f"Booking successful for {request.data.get('client_email')}")
            return Response({'message': 'Booking successful'}, status=status.HTTP_201_CREATED)
        logger.info(f"Booking failed: {serializer.errors}")
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


'''
API View to get all bookings by a specific email
Route: GET /bookings/?email=<client_email>
'''
class BookingListByEmailAPIView(APIView):
    def get(self, request):
        email = request.query_params.get('email')
        if not email:
            logger.warning(f"GET /bookings - Missing 'email' query param")
            return Response({'error': 'Email is required'}, status=status.HTTP_400_BAD_REQUEST)
        bookings = Booking.objects.filter(client_email=email)
        logger.debug(f"{len(bookings)} bookings found for {email}")
        return Response(BookingSerializer(bookings, many=True).data, status=status.HTTP_200_OK)


