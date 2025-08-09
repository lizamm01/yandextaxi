
from django.contrib import admin
from .models import Customer, Driver, Order, UzbTaxi

admin.site.register([Customer,Driver,Order,UzbTaxi])