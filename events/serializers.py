from rest_framework import serializers
from .models import Category, Event


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'slug']


class EventSerializer(serializers.ModelSerializer):
    category_detail = CategorySerializer(source='category', read_only=True)
    organizer_email = serializers.ReadOnlyField(source='organizer.email')

    class Meta:
        model = Event
        fields = [
            'id',
            'title',
            'description',
            'category',
            'category_detail',
            'organizer',
            'organizer_email',
            'price',
            'max_capacity',
            'registered_attendees',
            'event_date',
            'is_active',
            'created_at',
        ]
        read_only_fields = ['id', 'organizer', 'created_at']

    def validate(self, data):
        price = data.get('price', getattr(self.instance, 'price', 0))
        if price is not None and price < 0:
            raise serializers.ValidationError({'price': 'Price cannot be negative.'})
        return data