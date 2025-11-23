import mongoengine as me
from datetime import datetime

class Location(me.EmbeddedDocument):
    lat = me.FloatField(required=True)
    lng = me.FloatField(required=True)
    name = me.StringField(required=True)

class Trip(me.Document):
    driver_name = me.StringField(required=True)
    co_driver_name = me.StringField()
    carrier_name = me.StringField(required=True)
    truck_number = me.StringField(required=True)
    trailer_number = me.StringField(required=True)
    current_location = me.EmbeddedDocumentField(Location, required=True)
    pickup_location = me.EmbeddedDocumentField(Location, required=True)
    dropoff_location = me.EmbeddedDocumentField(Location, required=True)
    current_cycle_used = me.IntField(default=0)
    status = me.StringField(choices=("planned", "in-progress", "completed"), default="planned")
    created_at = me.DateTimeField(default=datetime.now)
    updated_at = me.DateTimeField(default=datetime.now)

    meta = {'collection': 'trips'}

    def save(self, *args, **kwargs):
        self.updated_at = datetime.now()
        return super(Trip, self).save(*args, **kwargs)
