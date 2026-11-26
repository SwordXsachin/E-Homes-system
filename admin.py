from django.contrib import admin
from .models import User, PropertyCategory, City, Property, RentedProperty, SoldProperty, Reviews, FavoriteProperty

# Register your models here.


class showUser(admin.ModelAdmin):
    list_display = ['Email', 'Password', 'Phone', 'Firstname', 'Lastname']
admin.site.register(User, showUser)


class showPropertyCategory(admin.ModelAdmin):
    list_display = ['CATEGORY_NAME']
admin.site.register(PropertyCategory, showPropertyCategory)


class showCity(admin.ModelAdmin):
    list_display = ['CITY_NAME']
admin.site.register(City, showCity)


class showProperty(admin.ModelAdmin):
    list_display = ['PROPERTY_NAME', 'PROPERTY_DESCRIPTION', 'PROPERTY_CATEGORY', 'LOCATION', 'SELLER', 'PRICE', 'BEDROOMS', 'CITY_ID']
admin.site.register(Property, showProperty)


class showRentedProperty(admin.ModelAdmin):
    list_display = ['PROPERTY', 'USER', 'START_DATE', 'END_DATE', 'TRANSACTION_DATE', 'AMOUNT', 'STATUS']
admin.site.register(RentedProperty, showRentedProperty)


class showSoldProperty(admin.ModelAdmin):
    list_display = ['PROPERTY', 'USER', 'TRANSACTION_DATE', 'AMOUNT']
admin.site.register(SoldProperty, showSoldProperty)


class showReviews(admin.ModelAdmin):
    list_display = ['PROPERTY', 'USER', 'RATING', 'COMMENT', 'DATE_POSTED']
admin.site.register(Reviews, showReviews)


class showFavoriteProperty(admin.ModelAdmin):
    list_display = ['USER', 'PROPERTY']
admin.site.register(FavoriteProperty, showFavoriteProperty)
