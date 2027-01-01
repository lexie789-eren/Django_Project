from django.shortcuts import render,redirect,get_object_or_404
from ..models import *
from ..form import *
from django.db.models import ProtectedError
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.forms import UserCreationForm
from ..decorators import *
from django.forms import formset_factory,modelformset_factory
from django.db import transaction
# Create your views here.

def home(request):
    return render(request,"base.html")

def home_log(request):
    return render(request,"Login_regist/base_log.html")

def register(request):
    form = RegistForm()
    if request.method == "POST":
        form = RegistForm(request.POST)
        if form.is_valid():
            user = form.save()
            Customer.objects.create(
                user = user,
                cusname = form.cleaned_data['cusname'],
                address=form.cleaned_data['address'],
                phone=form.cleaned_data['phone']
            )
            return redirect("login")
    context = {"forms":form}

    return render(request,"Login_regist/register.html", context)
@unauthenticated
def login_user(request):

    if request.method=="POST":
        name = request.POST.get("username")
        pw = request.POST.get("password")
        user = authenticate(request,username=name,password=pw)

        if user is not None:
            login(request, user)
            return redirect("homepage")
        else:
            return render(request, "Login_regist/Login.html", {
                "error": "Invalid username or password"
            })
        
    return render(request,"Login_regist/Login.html")

def logout_user(request):
    logout(request)
    return redirect("login")



@admin_only
def dash_orders(request):
    orders = Order.objects.all()
    total_order = orders.count()
    context = {"orders":orders,"total_order":total_order}

    return render(request,"dashboard/Order.html",context)
@admin_only
def OrderAdd(request):
    form = Order_Form()
    if request.method == 'POST':
        form = Order_Form(request.POST)
        if form.is_valid():
            form.save()
            return redirect("dash_orders")
    context = {"form":form}
    return render(request,"dashboard/Order_add.html",context)
@admin_only
def Order_delete(request,pk):
    orders = Order.objects.get(id = pk)
    if request.method == "POST":
        try:
            orders.delete()
        except ProtectedError:
            messages.error(request, "This pizza was ordered before. Untick Available instead.")
    return redirect("dash_orders")
@admin_only
def Order_edit(request,pk):
    orders = Order.objects.get(id=pk)
    form = Order_Form(instance=orders)
    if request.method == "POST":
        form = Order_Form(request.POST,instance=orders)
        if form.is_valid():
            form.save()
            return redirect("dash_orders")
    context = {"form":form}
    return render(request,"dashboard/Order_add.html",context)
@admin_only
def order_detail(request, pk):
    order = get_object_or_404(Order, id=pk)
    form = OrderItemForm()

    if request.method == "POST":
        form = OrderItemForm(request.POST)
        if form.is_valid():
            item = form.save(commit=False)
            item.order = order
            item.base_price = item.pizza.price

            # add the size price
            if item.size:
                item.size_extra_price = item.size.extra_price

            price = item.base_price + item.size_extra_price

            # add the topping prices
            for topping in form.cleaned_data["toppings"]:
                price = price + topping.price

            item.price = price
            item.save()
            form.save_m2m()
            return redirect("dash_view", pk=order.id)

    context = {
        "order": order,
        "form": form,
        "sizes": Pizzasize.objects.filter(available=True),
        "toppings": Topping.objects.filter(available=True),
    }
    return render(request, "dashboard/Order_detail.html", context)
@admin_only
def item_delete(request, pk):
    item = OrderItem.objects.get(id=pk)
    order_id = item.order.id

    if request.method == "POST":
        item.delete()

    return redirect("dash_view", pk=order_id)
@admin_only
def Pizzas(request):
    pizza = Pizza.objects.all()
    topping = Topping.objects.all()
    sizes = Pizzasize.objects.all()
    context = {"pizza" : pizza, "topping" : topping, "sizes":sizes}
    return render(request,"dashboard/Pizza.html",context)
@admin_only
def Pizza_add(request):
    form = Pizza_Form()
    SizeSetForm = formset_factory(PizzaSizeForm, extra=1,can_delete=True)
    ToppingSetForm = formset_factory(ToppingForm, extra=1,can_delete=True)
    size_formset = SizeSetForm(prefix="sizes")
    topping_formset = ToppingSetForm(prefix="toppings")

    if request.method == "POST":
        form = Pizza_Form(request.POST)
        size_formset = SizeSetForm(request.POST, prefix="sizes")
        topping_formset = ToppingSetForm(request.POST, prefix="toppings")
        if (form.is_valid() and size_formset.is_valid() and topping_formset.is_valid()):
            with transaction.atomic():

              pizza = form.save()
              for form in size_formset:
                  if not form.has_changed():
                      continue
                  data = form.cleaned_data

                  if data.get("DELETE"):
                      continue
                  Pizzasize.objects.create(
                        pizza=pizza,
                        name=data["name"],
                        extra_price=data["extra_price"],
                        available=data.get("available", False)
                    )

              for form in topping_formset:

                 if not form.has_changed():
                    continue

                 data = form.cleaned_data

                 if data.get("DELETE"):
                    continue

                 Topping.objects.create(
                    pizza=pizza,
                    name=data["name"],
                    price=data["price"],
                    available=data.get("available", False)
                    )

            return redirect("dash_pizza")

    

    context = {
        "pizza_form": form,
        "size_formset": size_formset,
        "topping_formset": topping_formset
    }            


    
    return render(request, "dashboard/Pizza_add.html",context)


def pizza_edit(request, pk):

    pizza = get_object_or_404(Pizza, id=pk)

    # Main pizza form
    form = Pizza_Form(instance=pizza)

    # Size formset
    SizeSetForm = modelformset_factory(
        Pizzasize,
        form=PizzaSizeEditForm,
        extra=1,
        can_delete=True
    )

    # Topping formset
    ToppingSetForm = modelformset_factory(
        Topping,
        form=ToppingEditForm,
        extra=1,
        can_delete=True
    )

    # Get existing sizes and toppings belonging to this pizza
    size_queryset = Pizzasize.objects.filter(pizza=pizza)
    topping_queryset = Topping.objects.filter(pizza=pizza)

    # Display existing forms
    size_formset = SizeSetForm(
        queryset=size_queryset,
        prefix="sizes"
    )

    topping_formset = ToppingSetForm(
        queryset=topping_queryset,
        prefix="toppings"
    )

    if request.method == "POST":

        form = Pizza_Form(
            request.POST,
            instance=pizza
        )

        size_formset = SizeSetForm(
            request.POST,
            queryset=size_queryset,
            prefix="sizes"
        )

        topping_formset = ToppingSetForm(
            request.POST,
            queryset=topping_queryset,
            prefix="toppings"
        )

        if (
            form.is_valid()
            and size_formset.is_valid()
            and topping_formset.is_valid()
        ):

            with transaction.atomic():

                # Save main pizza information
                pizza = form.save()

                # -------------------------
                # HANDLE SIZE DELETION
                # -------------------------

                sizes = size_formset.save(commit=False)

                # Delete sizes marked with DELETE
                for obj in size_formset.deleted_objects:
                    obj.delete()

                # Save remaining sizes
                for size in sizes:
                    size.pizza = pizza
                    size.save()

                # -------------------------
                # HANDLE TOPPING DELETION
                # -------------------------

                toppings = topping_formset.save(commit=False)

                # Delete toppings marked with DELETE
                for obj in topping_formset.deleted_objects:
                    obj.delete()

                # Save remaining toppings
                for topping in toppings:
                    topping.pizza = pizza
                    topping.save()

            return redirect("dash_pizza")

    context = {
        "pizza_form": form,
        "size_formset": size_formset,
        "topping_formset": topping_formset
    }

    return render(
        request,
        "dashboard/Pizza_add.html",
        context
    )

def pizz_dlt(request,pk):
    pizza = Pizza.objects.get(id=pk)
    if request.method == "POST":
        pizza.delete()
        return redirect("dash_pizza")
    context = {"pizza":pizza}
    return render(request,"dashboard/Pizza.html",context)

def contact(request):
    contact = Contact.objects.all()
    context = {"contact":contact}
    return render(request, "dashboard/Contact.html", context)

def contact_delete(request,pk):
    contact_id = Contact.objects.get(id=pk)
    if request.method == "POST":
        contact_id.delete()
        return redirect("dash_contact")
    context = {"contact" : contact_id}
    return render(request, "dashboard/Contact.html",context)
def Categorys(request):
    cate = Category.objects.all()
    context = {"cate" : cate}
    return render(request,"dashboard/Category.html",context)

def category_add(request):
    form = Category_Form()

    if request.method == "POST":
        form = Category_Form(request.POST)
        if form.is_valid():
            form.save()
            return redirect("dash_category")
    context = {"form":form}
    return render(request, "dashboard/Category_add.html",context)

def category_edit(request,pk):
    cate = Category.objects.get(id=pk)
    form = Category_Form(instance=cate)
    if request.method == "POST":
        form = Category_Form(request.POST,instance=cate)
        if form.is_valid():
            form.save()
            return redirect("dash_category")
    context = {"form":form}
    return render(request,"dashboard/Category_add.html",context)



def Customers(request):
    cus = Customer.objects.all()
    context = {"cus" : cus}
    return render(request,"dashboard/Customer.html",context)

def cus_add(request):
    form = Customer_Form()

    if request.method == "POST":
        form = Customer_Form(request.POST)
        if form.is_valid():
            form.save()
            return redirect("dash_customer")
    context = {"form":form}
    return render(request, "dashboard/Customer_add.html",context)

def cus_edit(request,pk):
    cus = Customer.objects.get(id=pk)
    form = Customer_Form(instance=cus)
    if request.method == "POST":
        form = Customer_Form(request.POST,instance=cus)
        if form.is_valid():
            form.save()
            return redirect("dash_customer")
    context = {"form":form}
    return render(request,"dashboard/Customer_add.html",context)

def cus_dlt(request,pk):
    cus = Customers.objects.get(id=pk)
    if request.method == "POST":
        cus.delete()
        return redirect("dash_pizza")
    context = {"cus":cus}
    return render(request,"dashboard/Customer.html",context)

def cus_view(request, pk):
    cus = get_object_or_404(Customer, id=pk)
    orders = Order.objects.filter(customer=cus).order_by("-id")

    context = {
        "customer": cus,
        "orders": orders,
        "total_order": orders.count(),
    }
    return render(request, "dashboard/cus_view.html", context)

def get_sold(pizz_data):
    return pizz_data["sold"]

def dashboard(request):
    cus = Customer.objects.all().count()
    total_orders = Order.objects.all().count()
    new_order = Order.objects.filter(status="new").count()
    latest_order = Order.objects.order_by("-id")[:5]
    revenue = 0
    for item in OrderItem.objects.all():
        revenue = revenue + item.quantity*item.price

    prepare_order = Order.objects.filter(status="preparing").count()
    delivered_order = Order.objects.filter(status="delivered").count()

    new_percent = 0
    prepare_percent = 0
    delivered_percent = 0

    if total_orders > 0:
        new_percent = new_order*100/total_orders
        prepare_percent = prepare_order*100/total_orders
        delivered_percent = delivered_order*100/total_orders

    best_seller = []

    for pizza in Pizza.objects.all():
        sold = 0
        for item in OrderItem.objects.filter(pizza = pizza):
            sold = sold + item.quantity

        best_seller.append({"name":pizza.name, "sold":sold})

    best_seller.sort(key=get_sold, reverse=True)
    best_seller = best_seller[:3]

    context = {
        "total_customers": cus,
        "total_orders": total_orders,
        "new_orders": new_order,
        "revenue": revenue,
        "latest_orders": latest_order,
        "preparing_orders": prepare_order,
        "delivered_orders": delivered_order,
        "new_percent": new_percent,
        "preparing_percent": prepare_percent,
        "delivered_percent": delivered_percent,
        "best_sellers": best_seller,
    }
    return render(request, "dashboard/dashboard.html", context)





def homepage(request):
    form = Contact_form()
    pizza = Pizza.objects.all()

    if request.method == "POST":
        form = Contact_form(request.POST)

        if form.is_valid():
            contact = form.save(commit=False)

            if request.user.is_authenticated:
                contact.user = request.user

            contact.save()

            messages.success(request, "Thank you! Your message has been sent.")
            return redirect("homepage")

    context = {
        "pizza": pizza,
        "form": form
    }

    return render(request, "Ui/homepage.html", context)



        



