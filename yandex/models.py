# Create your models here.
from django.db import models
from django.contrib.auth.models import User


class UzbTaxi(models.Model):
    title = models.CharField(max_length=100, default="UzbTaxi")
    balance = models.DecimalField(max_digits=12, decimal_places=2, default=0.0)

    def __str__(self):
        return self.title


class Car(models.Model):
    CAR_TYPE_CHOICES = [
        ('econom', 'Econom'),
        ('business', 'Business'),
        ('comfort', 'Comfort'),
    ]
    type = models.CharField(max_length=20, choices=CAR_TYPE_CHOICES)
    model_name = models.CharField(max_length=100)
    number_plate = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.model_name} ({self.type})"


class Driver(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=15)
    car = models.ForeignKey(Car, on_delete=models.SET_NULL, null=True)
    stay_place = models.CharField(max_length=100)
    grade = models.FloatField(default=0.0)
    review = models.TextField(blank=True, null=True)
    distance_traveled = models.FloatField(default=0.0)
    is_available = models.BooleanField(default=True)
    balance = models.DecimalField(max_digits=12, decimal_places=2, default=0.0)  # 🔹 qo‘shildi

    def __str__(self):
        return self.user.username



class Customer(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=15)
    city = models.CharField(max_length=50)
    balance = models.DecimalField(max_digits=10, decimal_places=2, default=0.0)

    def __str__(self):
        return self.user.username



class Order(models.Model):
    STATUS_CHOICES = [
        ('new', 'New'),
        ('waiting', 'Waiting for driver'),
        ('accepted', 'Accepted'),
        ('on_the_way', 'On the way'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    driver = models.ForeignKey(Driver, on_delete=models.SET_NULL, null=True, blank=True)
    car = models.ForeignKey(Car, on_delete=models.SET_NULL, null=True, blank=True)
    start_point = models.CharField(max_length=100)
    finish_point = models.CharField(max_length=100)
    distance = models.FloatField()
    car_type = models.CharField(max_length=20, choices=Car.CAR_TYPE_CHOICES)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    created_at = models.DateTimeField(auto_now_add=True)
    accepted_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"Order by {self.customer.user.username} - {self.status}"



class Payment(models.Model):
    order = models.OneToOneField(Order, on_delete=models.CASCADE)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    driver = models.ForeignKey(Driver, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    paid_to_driver = models.BooleanField(default=False)
    paid_to_company = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Payment for order {self.order.id}"