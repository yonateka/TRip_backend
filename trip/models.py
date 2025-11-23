import mongoengine as me

class Book(me.Document):
    title = me.StringField(required=True)
    author = me.StringField(required=True)