from rest_framework import generics, permissions
from django.db.models import Q, F
from .models import Category, Event
from .serializers import CategorySerializer, EventSerializer


class CategoryListCreateView(generics.ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.AllowAny]


class EventListCreateView(generics.ListCreateAPIView):
    serializer_class = EventSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        queryset = Event.objects.active_with_relations()

        category_slug = self.request.query_params.get('category')
        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)

        if self.request.query_params.get('filter') == 'budget_or_webdev':
            queryset = queryset.filter(Q(price__lt=50.00) | Q(category__slug='web-dev'))

        if self.request.query_params.get('filter') == 'overbooked':
            queryset = queryset.filter(registered_attendees__gt=F('max_capacity'))

        return queryset

    def perform_create(self, serializer):
        serializer.save(organizer=self.request.user)


class EventDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Event.objects.select_related('category', 'organizer').all()
    serializer_class = EventSerializer
    permission_classes = [permissions.AllowAny]