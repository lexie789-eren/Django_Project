from django.shortcuts import render,redirect,get_object_or_404
from ..models import *
from ..form import *
from django.db.models import ProtectedError
from django.db import transaction
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from ..decorators import *


def product_detail(request, pk):
    pizza = Pizza.objects.get(id=pk)
    topping = Topping.objects.filter(pizza = pizza)
    sizes = Pizzasize.objects.filter(pizza = pizza)
    context = {
        "pizza": pizza,
        "topping":topping,
        "sizes":sizes
    }

    return render(request, "Ui/product_detail/product_detail.html", context)

from django.shortcuts import get_object_or_404, redirect
from ..models import Pizza, Pizzasize, Topping

@login_required(login_url="login")
def add_to_cart(request, pk):
    pizza = get_object_or_404(Pizza, id=pk)

    if request.method =="POST":
        quantity = int(request.POST.get("quantity", 1))
        customer = Customer.objects.get(user=request.user)
        price = pizza.price

        size = None
        size_id = request.POST.get("size")

        if size_id:
            size = Pizzasize.objects.get(id=size_id, pizza=pizza)
            price += size.extra_price

        topping_ids = request.POST.getlist("toppings")
        toppings = Topping.objects.filter(id__in=topping_ids, pizza=pizza)
        for topping in toppings:
            price = price + topping.price

        try:
            order = Order.objects.get(customer=customer, status="cart")
            created = False      # found it, so nothing new
        except Order.DoesNotExist:
            order = Order.objects.create(customer=customer, status="cart")
            created = True       # had to make it    

        items = OrderItem.objects.filter(
            order=order,
            pizza=pizza,
            size=size,
            price=price
        )

        item = None

        selected_toppings = set(toppings.values_list("id", flat=True))

        for existing in items:
            old_toppings = set(
                existing.toppings.values_list("id", flat=True)
            )

            if old_toppings == selected_toppings:
                item = existing
                break

        if item:
            item.quantity += quantity
            item.save()
        else:
            item = OrderItem.objects.create(
                order=order,
                pizza=pizza,
                size=size,
                quantity=quantity,
                base_price=pizza.price,
                size_extra_price=size.extra_price if size else 0,
                price=price,
            )

            item.toppings.set(toppings)

    return redirect("product_detail", pk=pk)


def cart_remove(request,pk):

    if request.method == "POST":
        customer = Customer.objects.get(user=request.user)
        order = Order.objects.get(customer = customer, status="cart")
        items = OrderItem.objects.get(id=pk, order=order)

        items.delete()
    return redirect("homepage")

def checkout(request):
    customer = Customer.objects.get(user = request.user)
    order = Order.objects.filter(customer=customer,status="cart").first()

    if not order:
        messages('This card isnt exist!')
        return redirect("homepage")

    cart = order.items.all()
    total = sum(item.line_total() for item in cart)
    if not cart.exists():
        messages('This card isnt exist!')
        return redirect("homepage")

    if request.method == "POST":
        with transaction.atomic():

            order.status = "new"
            order.save()

            messages.success(request, "Your order has been placed successfully!")

        return redirect("homepage")
    
    context = {
        "order": order,
        "cart": cart,
        "total": total,
        "customer": customer,
    }

    return render(
        request,
        "Ui/checkout.html",
        context
    )
        