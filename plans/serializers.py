from rest_framework import serializers
from .models import Trip, Location
from mongoengine.errors import ValidationError

# Helper function to map camelCase to snake_case for nested Locations
def map_location(data):
    return {
        "lat": data.get("lat"),
        "lng": data.get("lng"),
        "name": data.get("name")
    }

class LocationSerializer(serializers.Serializer):
    lat = serializers.FloatField()
    lng = serializers.FloatField()
    name = serializers.CharField()

    def to_internal_value(self, data):
        # accept camelCase keys (lat, lng, name are same)
        return super().to_internal_value(data)

    def to_representation(self, instance):
        # return camelCase for frontend
        return {
            "lat": instance.lat,
            "lng": instance.lng,
            "name": instance.name
        }

class TripSerializer(serializers.Serializer):
    id = serializers.CharField(read_only=True)
    driverName = serializers.CharField(source="driver_name")
    coDriverName = serializers.CharField(source="co_driver_name", allow_blank=True, required=False)
    carrierName = serializers.CharField(source="carrier_name")
    truckNumber = serializers.CharField(source="truck_number")
    trailerNumber = serializers.CharField(source="trailer_number")
    currentCycleUsed = serializers.IntegerField(source="current_cycle_used")
    status = serializers.ChoiceField(choices=["planned", "in-progress", "completed"])
    currentLocation = LocationSerializer(source="current_location")
    pickupLocation = LocationSerializer(source="pickup_location")
    dropoffLocation = LocationSerializer(source="dropoff_location")
    createdAt = serializers.DateTimeField(source="created_at", read_only=True)
    updatedAt = serializers.DateTimeField(source="updated_at", read_only=True)

    def create(self, validated_data):
        try:
            # Extract and map nested locations
            current_location_data = validated_data.pop("current_location")
            pickup_location_data = validated_data.pop("pickup_location")
            dropoff_location_data = validated_data.pop("dropoff_location")

            trip = Trip(
                **validated_data,
                current_location=current_location_data,
                pickup_location=pickup_location_data,
                dropoff_location=dropoff_location_data
            )
            trip.save()
            return trip
        except ValidationError as e:
            raise serializers.ValidationError(str(e))

    def update(self, instance, validated_data):
        # Update nested locations
        for loc_field in ["current_location", "pickup_location", "dropoff_location"]:
            loc_data = validated_data.pop(loc_field, None)
            if loc_data:
                loc_instance = getattr(instance, loc_field)
                for attr, value in loc_data.items():
                    setattr(loc_instance, attr, value)
                # EmbeddedDocument doesn't need save, it will be saved with parent
        # Update other fields
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        return instance
