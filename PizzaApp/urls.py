from django.urls import path
from .Views import views
from .Views import product_detail

urlpatterns = [
    path('',views.home ,name="home"),
    path('home_log/',views.home_log ,name="home_log"),
    path('login/',views.login_user ,name="login"),
    path('regist/',views.register ,name="regist"),
    path('logout/', views.logout_user,name='logout'),
    path('dashboard/', views.dashboard,name="dashboard"),
    path("dashboard/orders/", views.dash_orders, name="dash_orders"),
   
    path("dashboard/orders/<str:pk>/edit/", views.Order_edit, name="dash_edit"),
    path("dashboard/orders/<str:pk>/dlt/",views.Order_delete,name='order_dlt'),
    path("order_add/",views.OrderAdd,name="order_add"),
    path("dashboard/orders/<int:pk>/item_dlt",views.item_delete,name="item_dlt"),
    path("dashboard/orders/<int:pk>/view/",views.order_detail,name="dash_view"),
    path("dashboard/pizza",views.Pizzas,name="dash_pizza"),
    path("dashboard/pizza/pizza_add",views.Pizza_add,name="pizza_add"),
    path("dashboard/pizza/<str:pk>/pizzadlt",views.pizz_dlt,name="pizza_dlt"),
    path("dashboard/pizza/<str:pk>/pizzaedit",views.pizza_edit,name="pizza_edit"),
    path("dashboard/pizza/<str:pk>/pizzadlt",views.pizz_dlt,name="pizza_dlt"),
    path("dashboard/category",views.Categorys,name="dash_category"),
    path("dashboard/category/Category_add",views.category_add,name="category_add"),
    path("dashboard/pizza/<str:pk>/Category_edit",views.category_edit,name="cate_edit"),
    path("dashboard/customer",views.Customers,name="dash_customer"),
    path("dashboard/customer/Cus_add",views.cus_add,name="customer_add"),
    path("dashboard/customer<str:pk>/Cus_edit",views.cus_edit,name="customer_edit"),
    path("dashboard/customer/<str:pk>/Cus_dlt",views.cus_dlt,name="customer_dlt"),
    path("dashboard/customer/<str:pk>/Cus_view",views.cus_view,name="customer_view"),
    path("dashboard/contact/",views.contact,name="dash_contact"), 
    path("dashboard/contact/<str:pk>/contactdlt",views.contact_delete,name="contact_dlt"), 
    path("add-to-cart/<int:pk>/",product_detail.add_to_cart, name="add_to_cart"),
    path("remove_from_cart/<int:pk>/", product_detail.cart_remove, name="remove_from_cart"),
    path("homepage/",views.homepage,name="homepage"),
    path("checkout/", product_detail.checkout, name="checkout"),
    path("product_detail/<str:pk>",product_detail.product_detail, name="product_detail" )

]
