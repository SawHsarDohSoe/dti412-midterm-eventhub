from django.urls import path
from .views import CategoryListCreateView, EventListCreateView, EventDetailView

urlpatterns = [
    path('api/v1/categories/', CategoryListCreateView.as_view(), name='category-list-create'),
    path('api/v1/events/', EventListCreateView.as_view(), name='event-list-create'),
    path('api/v1/events/<int:pk>/', EventDetailView.as_view(), name='event-detail'),
]