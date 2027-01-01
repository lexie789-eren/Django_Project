from .models import OrderItem


def cart_data(request):
    cart = []

    if request.user.is_authenticated:
        cart = OrderItem.objects.filter(
            order__customer__user=request.user,
            order__status="cart",
        )

    cart_count = len(cart)

    print("Basket items:", len(cart))

    return {"cart": cart, "cart_count":cart_count}