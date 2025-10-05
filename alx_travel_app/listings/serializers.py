from rest_framework import serializers
from .models import Listing, Booking


class ListingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Listing
        fields = ["id", "title", "description", "created_at"]


class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = [
            "id",
            "listing",
            "user",
            "check_in_date",
            "check_out_date",
            "guests",
            "status",
            "total_price",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["created_at", "updated_at"]
