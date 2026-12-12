from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("raquetes/", views.catalog, name="catalog"),
    path("raquetes/<slug:slug>/", views.product_detail, name="product"),
    path("carrinho/", views.cart_page, name="cart"),
    path("carrinho/adicionar/<slug:slug>/", views.cart_add, name="cart_add"),
    path("carrinho/atualizar/", views.cart_update, name="cart_update"),
    path("carrinho/remover/<slug:slug>/", views.cart_remove, name="cart_remove"),
    path("checkout/", views.checkout, name="checkout"),
    path("pedido/", views.order_page, name="order"),
]
