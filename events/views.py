from django.shortcuts import render
from .models import Event
from django.db.models import Q, F
from rest_framework import generics
from .serializers import EventSerializer

# Create your views here.
def active_events():
    return Event.objects.filter(is_active=True).select_related(
        'category',
        'organizer'
    )
def cheap_or_web_events():
    return Event.objects.filter(
        Q(price__lt=50) | Q(category__slug='web-dev')
    )
def over_capacity_events():
    return Event.objects.filter(
        attendees__gt=F('max_capacity')
    )
class EventListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = EventSerializer

    def get_queryset(self):
        queryset = Event.objects.all()

        category = self.request.query_params.get('category')
        is_active = self.request.query_params.get('is_active')

        if category:
            queryset = queryset.filter(category__slug=category)

        if is_active is not None:
            if is_active.lower() == 'true':
                queryset = queryset.filter(is_active=True)
            elif is_active.lower() == 'false':
                queryset = queryset.filter(is_active=False)
        return queryset
    
class EventDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Event.objects.all()
    serializer_class = EventSerializer