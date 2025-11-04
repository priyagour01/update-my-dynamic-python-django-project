from django.db import models


# Create your models here.

# class CarRentalUser(models.Model):
#     name = models.CharField(max_length=100)
#     email = models.EmailField(unique=True)
#     contact = models.CharField(max_length=15)
#     image = models.ImageField(upload_to="user_images/")
#     document = models.FileField(upload_to="user_documents/")
#     password = models.CharField(max_length=100)   # (Note: hashing बेहतर रहेगा)
#     is_admin = models.BooleanField(default=False)

#     def __str__(self):
#         return self.name


class CarRentalUser(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    contact = models.CharField(max_length=15)
    image = models.ImageField(upload_to="user_images/")
    document = models.FileField(upload_to="user_documents/")
    password = models.CharField(max_length=100)
    is_admin = models.BooleanField(default=False)

    def __str__(self):
        return self.name
    

class UserRegister(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    contact = models.CharField(max_length=15)
    image = models.ImageField(upload_to='profile/', blank=True, null=True)
    document = models.FileField(upload_to='documents/', blank=True, null=True)
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.name

# booking 
class Booking(models.Model):
    TRIP_CHOICES = (
        ('hourly', 'Per Hour'),
        ('daily', 'Per Day'),
    )
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    trip_type = models.CharField(max_length=20, choices=TRIP_CHOICES)
    limousine = models.CharField(max_length=100)
    date = models.DateField()
    time = models.TimeField()
    passengers = models.IntegerField()
    special_request = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.limousine}"





# FIRST FORM 
class CarRequestt(models.Model):
    location = models.CharField(max_length=100)
    date = models.DateField()
    time = models.TimeField()
    drop_off = models.CharField(max_length=200)

    def __str__(self):
        return f"{self.location} - {self.date} - {self.time}"






# luxury form
class Booking1(models.Model):
    CAR_CHOICES = [
        ('sedan', 'Sedan'),
        ('suv', 'SUV'),
        ('luxury', 'Luxury'),
        ('bmw', 'BMW X2 M35i'),
        ('ferrari', 'Ferrari 364 GTB4 Daytona'),
        ('mercedes', 'Mercedes G Class'),
        ('porche', 'Porche Taycan'),
        ('rangerover', 'Range Rover'),
    ]

    car = models.CharField(max_length=50, choices=CAR_CHOICES)
    pickup_location = models.CharField(max_length=200)
    pickup_date = models.DateField()
    pickup_time = models.TimeField()
    drop_location = models.CharField(max_length=200)
    drop_date = models.DateField()
    drop_time = models.TimeField()

    def __str__(self):
        return f"{self.car} - {self.pickup_location} to {self.drop_location}"

# Comments section
class Comment(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    website = models.URLField(blank=True, null=True)
    comment = models.TextField()
    profile_image = models.ImageField(upload_to="file/")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name








