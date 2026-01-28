from django.contrib.auth.models import AbstractUser
from django.db import models

# =========================
#  USER
# =========================
class User(AbstractUser):
    ROLE_CHOICES = (
        ('guest', 'Guest'),
        ('host', 'Host'),
        ('admin', 'Admin'),
    )

    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='guest')
    phone_number = models.CharField(max_length=20, blank=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)

    def __str__(self):
        return self.username

# =========================
# Country
# =========================
class Country(models.Model):
    country_image = models.ImageField(upload_to='country/', blank=True, null=True)
    country_name = models.CharField(max_length=40, unique=True, blank=True, default='')

    def __str__(self):
        return self.country_name

# =========================
# City
# =========================
class City(models.Model):
    city_image = models.ImageField(upload_to='cities/', blank=True, null=True)
    city_name = models.CharField(max_length=100)

    def __str__(self):
        return self.city_name


# =========================
# Amenity
# =========================
class Amenity(models.Model):
    name = models.CharField(max_length=100)
    icon = models.ImageField(upload_to='amenities/', blank=True)

    def __str__(self):
        return self.name



# =========================
# Property
# =========================
class Property(models.Model):
    PROPERTY_TYPES = (
        ('apartment', 'Apartment'),
        ('house', 'House'),
        ('studio', 'Studio'),
    )

    title = models.CharField(max_length=255)
    description = models.TextField()

    price_per_night = models.DecimalField(max_digits=10, decimal_places=2)

    country = models.ForeignKey(
        Country,
        on_delete=models.CASCADE,
        related_name='properties'
    )
    city = models.ForeignKey(
        City,
        on_delete=models.CASCADE,
        related_name='properties'
    )

    property_type = models.CharField(max_length=20, choices=PROPERTY_TYPES)

    max_guests = models.PositiveIntegerField()
    bedrooms = models.PositiveIntegerField()
    bathrooms = models.PositiveIntegerField()

    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='properties'
    )

    amenities = models.ManyToManyField(Amenity, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class PropertyImage(models.Model):
    property = models.ForeignKey(
        Property,
        on_delete=models.CASCADE,
        related_name='images'
    )
    image = models.ImageField(upload_to='properties/')

# =========================
# Booking
# =========================
class Booking(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('cancelled', 'Cancelled'),
    )

    property = models.ForeignKey(
        Property,
        on_delete=models.CASCADE,
        related_name='bookings'
    )
    guest = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='bookings'
    )

    check_in = models.DateField()
    check_out = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

# =========================
# Review
# =========================
class Review(models.Model):
    property = models.ForeignKey(
        Property,
        on_delete=models.CASCADE,
        related_name='reviews'
    )
    guest = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='reviews'
    )

    rating = models.PositiveIntegerField()
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
