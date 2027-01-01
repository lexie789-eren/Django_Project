from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=30)

    def __str__(self):
            return self.name

class Customer(models.Model):
      user = models.OneToOneField(User, related_name="customer", on_delete=models.CASCADE)
      cusname = models.CharField(max_length=50)
      address = models.CharField(max_length=100)
      phone = models.CharField(max_length=20)

      def __str__(self):
            return self.cusname

class Pizza(models.Model):
      category = models.ForeignKey(
              Category, related_name="pizzas", on_delete=models.PROTECT, null=True, blank=True
          )
      name = models.CharField(max_length=100)
      description = models.CharField(max_length=200)
      price = models.DecimalField(max_digits=5, decimal_places=2)
      img = models.URLField(max_length=300)
      available = models.BooleanField(default=True)

      def __str__(self):
            return self.name

class Order(models.Model):
      STATUS_CHOICES = [
              ("cart", "Cart"),           # add this line
              ("new", "New"),
              ("preparing", "Preparing"),
              ("delivered", "Delivered"),
          ]
      customer = models.ForeignKey(Customer,related_name="customer", on_delete=models.PROTECT)

      date = models.DateField(auto_now=True)
      status = models.CharField(max_length=20,choices=STATUS_CHOICES,default="new")
      @property
      def total(self):
              total = 0
              for item in self.items.all():
                  total = total + item.line_total()
              return total
      
      def __str__(self):
              return "Order #" + str(self.id) + " - " + self.customer.cusname

class Pizzasize(models.Model):
      pizza = models.ForeignKey(Pizza, related_name="sizes", on_delete=models.CASCADE)
      name = models.CharField(max_length=20)
      extra_price = models.DecimalField(max_digits=5, decimal_places=2, default=0)
      available = models.BooleanField(default=True)

      def __str__(self):
         return self.pizza.name + " - " + self.name

class Topping(models.Model):
    pizza = models.ForeignKey(Pizza, related_name="toppings", on_delete=models.CASCADE)
    name = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    available = models.BooleanField(default=True)

    def __str__(self):
        return self.pizza.name + " - " + self.name

class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name="items", on_delete=models.CASCADE)
    pizza = models.ForeignKey(Pizza, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField(default=1)
    # The price is copied here, so old orders keep their price
    # even if you change the pizza price later.
    toppings = models.ManyToManyField("Topping", blank=True)
    # Selected size
    size = models.ForeignKey(
        Pizzasize,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    # Save the original prices at the time of ordering
    base_price = models.DecimalField(max_digits=7, decimal_places=2)
    size_extra_price = models.DecimalField(max_digits=7, decimal_places=2, default=0)

    # Final price per pizza, including size and toppings
    price = models.DecimalField(max_digits=7, decimal_places=2)

    


    
    def line_total(self):
        return self.price * self.quantity

    def __str__(self):
        return str(self.quantity) + " x " + self.pizza.name

class OrderItemTopping(models.Model):
    order_item = models.ForeignKey(
        OrderItem,
        related_name="selected_toppings",
        on_delete=models.CASCADE
    )

    topping = models.ForeignKey(
        Topping,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    topping_name = models.CharField(max_length=50)
    topping_price = models.DecimalField(max_digits=7, decimal_places=2)

class Contact(models.Model):
       user = models.ForeignKey(User, on_delete=models.SET_NULL,blank=True,null=True)
       name = models.CharField(max_length=100)
       email = models.EmailField()
       message = models.TextField()
       created_at = models.DateTimeField(auto_now_add=True)

       def __str__(self):
            return self.name + " - " + self.email

