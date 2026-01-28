from django.contrib import admin
from .models import *

admin.site.register(User)
admin.site.register(Country)
admin.site.register(City)
admin.site.register(Amenity)
admin.site.register(Review)

class PropertyImageInline(admin.TabularInline):
    model = PropertyImage
    extra = 1

@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    list_display = ('title', 'city', 'price_per_night', 'is_active')
    list_filter = ('city', 'property_type')
    inlines = [PropertyImageInline]


