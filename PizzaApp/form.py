from django.forms import ModelForm
from django import forms
from .models import *
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class create_form(UserCreationForm):
    class Meta:
        model = User
        fields = ["username", "password1","password2"]

class Order_Form(ModelForm):
     class Meta:
        model = Order
        fields = "__all__"

class OrderItemForm(ModelForm):
    class Meta:
        model = OrderItem
        fields = ["pizza", "quantity","size","toppings"]
        widgets = {"toppings": forms.CheckboxSelectMultiple}

class Pizza_Form(ModelForm):
     class Meta:
        model = Pizza
        fields = "__all__"


class Category_Form(ModelForm):
     class Meta:
        model = Category
        fields = "__all__"

class Customer_Form(ModelForm):
     class Meta:
        model = Customer
        fields = "__all__"

class Contact_form(ModelForm):
    class Meta:
        model = Contact          # "model", singular
        fields = "__all__"
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Your name"}),
            "email": forms.EmailInput(attrs={"placeholder": "Your email"}),
            "message": forms.Textarea(attrs={"placeholder": "Your message", "rows": 5}),
        }

class RegistForm(UserCreationForm):
     email = forms.EmailField()
     cusname = forms.CharField(max_length=50)
     address = forms.CharField(max_length=100)
     phone = forms.CharField(max_length=20)

     class Meta :
         model = User
         fields = [
            'username',
            'email',
            'password1',
            'password2'
           ]


class PizzaSizeForm(forms.Form):
    name = forms.CharField(
        max_length=20,
        widget=forms.TextInput(attrs={
            "placeholder": "Size name (e.g. Small)"
        })
    )

    extra_price = forms.DecimalField(
        min_value=0,
        widget=forms.NumberInput(attrs={
            "placeholder": "Extra price"
        })
    )

    available = forms.BooleanField(
        required=False,
        initial=True
    )


class ToppingForm(forms.Form):
    name = forms.CharField(
        max_length=50,
        widget=forms.TextInput(attrs={
            "placeholder": "Topping name"
        })
    )

    price = forms.DecimalField(
        min_value=0,
        widget=forms.NumberInput(attrs={
            "placeholder": "Topping price"
        })
    )

    available = forms.BooleanField(
        required=False,
        initial=True
    )

class PizzaSizeEditForm(forms.ModelForm):
    class Meta:
        model = Pizzasize
        fields = ["name", "extra_price", "available"]


class ToppingEditForm(forms.ModelForm):
    class Meta:
        model = Topping
        fields = ["name", "price", "available"]    