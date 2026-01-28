from django.urls import path
from .views import *

urlpatterns = [
    path('country/', CountryListAPIView.as_view()),
    path('country/<int:pk>/', CountryDetailAPIView.as_view()),

    path('city/', CityListAPIView.as_view()),
    path('city/<int:pk>/', CityDetailAPIView.as_view()),

    # Property
    path('properties/', PropertyListAPIView.as_view(), name='property-list'),
    path('properties/<int:pk>/', PropertyDetailAPIView.as_view(), name='property-detail'),

    # Booking
    path('bookings/', BookingListAPIView.as_view(), name='booking-list'),
    path('bookings/<int:pk>/', BookingDetailAPIView.as_view(), name='booking-detail'),

    # Review
    path('reviews/', ReviewListAPIView.as_view(), name='review-list'),
    path('reviews/<int:pk>/', ReviewDetailAPIView.as_view(), name='review-detail'),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
]
