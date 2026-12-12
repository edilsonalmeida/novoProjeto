from .cart import cart_count, get_cart


def cart(request):
    return {"cart_count": cart_count(get_cart(request))}
