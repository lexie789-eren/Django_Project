from django.contrib import admin
from .models import *
# Register your models here.

admin.site.register(Category)
admin.site.register(Pizza)
admin.site.register(Customer)
admin.site.register(Order)
admin.site.register(OrderItem)
admin.site.register(Contact)
admin.site.register(Topping)
admin.site.register(Pizzasize)
admin.site.register(OrderItemTopping)