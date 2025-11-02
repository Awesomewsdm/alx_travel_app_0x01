from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Listing, Booking
from .serializers import ListingSerializer, BookingSerializer


class ListingViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing Listing objects.
    Provides CRUD operations: list, create, retrieve, update, delete
    """

    queryset = Listing.objects.all()
    serializer_class = ListingSerializer


from .tasks import send_booking_confirmation_email


class BookingViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing Booking objects.
    Provides CRUD operations: list, create, retrieve, update, delete
    """

    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    # Uncomment the line below if you want to require authentication for bookings
    # permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        booking = serializer.save()
        # Prepare email details (customize as needed)
        to_email = getattr(booking, "user_email", None) or "user@example.com"
        subject = "Booking Confirmation"
        message = f"Thank you for your booking! Your booking ID is {booking.id}."
        send_booking_confirmation_email.delay(to_email, subject, message)
