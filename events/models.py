from django.db import models
from django.conf import settings
from django.db.models import Q, F


class EventManager(models.Manager):
    def active_with_relations(self):
        """Resolves N+1 bottleneck using select_related() for ForeignKeys."""
        return self.select_related('category', 'organizer').filter(is_active=True)

    def budget_or_webdev(self):
        """Price < $50.00 OR category slug is 'web-dev'."""
        return self.select_related('category', 'organizer').filter(
            Q(price__lt=50.00) | Q(category__slug='web-dev')
        )

    def overbooked(self):
        """Registered attendees exceed max_capacity."""
        return self.select_related('category', 'organizer').filter(
            registered_attendees__gt=F('max_capacity')
        )


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True, db_index=True)

    def __str__(self):
        return self.name


class Event(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    category = models.ForeignKey(
        Category, on_delete=models.CASCADE, related_name='events'
    )
    organizer = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='organized_events'
    )
    price = models.DecimalField(max_digits=8, decimal_places=2, default=0.00)
    max_capacity = models.PositiveIntegerField()
    registered_attendees = models.PositiveIntegerField(default=0)
    event_date = models.DateTimeField()
    is_active = models.BooleanField(default=True, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)

    objects = EventManager()

    def __str__(self):
        return self.title