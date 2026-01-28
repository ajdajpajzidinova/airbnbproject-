from modeltranslation.translator import register, TranslationOptions
from .models import  *

@register(Country)
class CountryTranslationOptions(TranslationOptions):
    fields = ('country_name',)

@register(City)
class CityTranslationOptions(TranslationOptions):
    fields = ('city_name',)

@register(Amenity)
class AmenityTranslationOptions(TranslationOptions):
    fields = ('name',)

@register(Property)
class PropertyTranslationOptions(TranslationOptions):
    fields = ('title', 'description')

@register(Review)
class ReviewTranslationOptions(TranslationOptions):
    fields = ('comment',)
