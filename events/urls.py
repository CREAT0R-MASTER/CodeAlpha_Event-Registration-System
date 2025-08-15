from django.urls import path
from .views import EventListView, EventDetailView, RegisterEventView, MyRegistrationsView, CancelRegistrationView

urlpatterns = [
    path('', EventListView.as_view(), name='event-list'),
    path('<int:pk>/', EventDetailView.as_view(), name='event-detail'),
    path('register/', RegisterEventView.as_view(), name='register-event'),
    path('my-registrations/', MyRegistrationsView.as_view(), name='my-registrations'),
    path('cancel/<int:pk>/', CancelRegistrationView.as_view(), name='cancel-registration'),
]
