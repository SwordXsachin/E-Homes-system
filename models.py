from django.db import models

# Create your models here.


class User(models.Model):
    Email = models.EmailField()
    Password = models.CharField(max_length=25)
    Phone = models.BigIntegerField()
    Firstname = models.CharField(max_length=30)
    Lastname = models.CharField(max_length=30)

    def __str__(self):
        return self.Email


class PropertyCategory(models.Model):
    CATEGORY_NAME = models.CharField(max_length=45)

    def __str__(self):
        return self.CATEGORY_NAME


class City(models.Model):
    CITY_NAME = models.CharField(max_length=25)

    def __str__(self):
        return self.CITY_NAME


class Property(models.Model):
    PROPERTY_NAME = models.CharField(max_length=25)
    PROPERTY_DESCRIPTION = models.CharField(max_length=150)
    PROPERTY_CATEGORY = models.ForeignKey(PropertyCategory, on_delete=models.CASCADE)
    LOCATION = models.TextField()
    SELLER = models.ForeignKey(User, on_delete=models.CASCADE)
    PRICE = models.DecimalField(max_digits=15, decimal_places=2)
    BEDROOMS = models.IntegerField()
    CITY_ID = models.ForeignKey(City, on_delete=models.CASCADE)

    def __str__(self):
        return self.PROPERTY_NAME


class RentedProperty(models.Model):
    STATUS_CHOICES = [
        ("confirmed", "confirmed"),
        ("cancelled", "cancelled")
    ]
    PROPERTY = models.ForeignKey(PropertyCategory, on_delete=models.CASCADE)
    USER = models.ForeignKey(User, on_delete=models.CASCADE)
    START_DATE = models.DateField()
    END_DATE = models.DateField()
    TRANSACTION_DATE = models.DateField()
    AMOUNT = models.DecimalField(max_digits=9, decimal_places=2)
    STATUS = models.CharField(max_length=22, choices=STATUS_CHOICES)


class SoldProperty(models.Model):
    PROPERTY = models.ForeignKey(PropertyCategory, on_delete=models.CASCADE)
    USER = models.ForeignKey(User, on_delete=models.CASCADE)
    TRANSACTION_DATE = models.DateField()
    AMOUNT = models.IntegerField()


class Reviews(models.Model):
    PROPERTY = models.ForeignKey(PropertyCategory, on_delete=models.CASCADE)
    USER = models.ForeignKey(User, on_delete=models.CASCADE)
    RATING = models.IntegerField()
    COMMENT = models.CharField(max_length=200)
    DATE_POSTED = models.DateField()


class FavoriteProperty(models.Model):
    USER = models.ForeignKey(User, on_delete=models.CASCADE)
    PROPERTY = models.ForeignKey(PropertyCategory, on_delete=models.CASCADE)
