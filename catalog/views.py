from django.http import Http404, HttpResponseBadRequest
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from .cart import (
    MAX_QTY,
    attach_cart,
    cart_lines,
    cart_total_cents,
    get_cart,
    order_url,
    read_order,
    sign_order,
)
from .data import STYLES, featured_products, filter_products, format_brl, get_product, style_label


def home(request):
    return render(
        request,
        "catalog/home.html",
        {"featured": featured_products(), "styles": STYLES},
    )


def catalog(request):
    style = request.GET.get("estilo", "").strip()
    query = request.GET.get("q", "").strip()
    if style and style_label(style) == "":
        style = ""
    products = filter_products(style=style or None, query=query or None)
    return render(
        request,
        "catalog/list.html",
        {
            "products": products,
            "styles": STYLES,
            "active_style": style,
            "query": query,
            "active_label": style_label(style),
        },
    )


def product_detail(request, slug):
    product = get_product(slug)
    if product is None:
        raise Http404("Raquete não encontrada.")
    return render(
        request,
        "catalog/detail.html",
        {"product": product, "style_label": style_label(product["style"])},
    )


def cart_page(request):
    lines = cart_lines(get_cart(request))
    total = cart_total_cents(lines)
    return render(
        request,
        "catalog/cart.html",
        {"lines": lines, "total": format_brl(total), "max_qty": MAX_QTY},
    )


@require_POST
def cart_add(request, slug):
    if get_product(slug) is None:
        raise Http404("Raquete não encontrada.")
    cart = get_cart(request)
    cart[slug] = min(cart.get(slug, 0) + 1, MAX_QTY)
    return attach_cart(redirect("cart"), cart)


@require_POST
def cart_update(request):
    cart = get_cart(request)
    for slug in list(cart):
        raw = request.POST.get(f"qty_{slug}", "").strip()
        if raw == "":
            continue
        try:
            qty = int(raw)
        except ValueError:
            return HttpResponseBadRequest("Quantidade inválida.")
        if qty <= 0:
            cart.pop(slug, None)
        else:
            cart[slug] = min(qty, MAX_QTY)
    return attach_cart(redirect("cart"), cart)


@require_POST
def cart_remove(request, slug):
    cart = get_cart(request)
    cart.pop(slug, None)
    return attach_cart(redirect("cart"), cart)


@require_POST
def checkout(request):
    lines = cart_lines(get_cart(request))
    if not lines:
        return redirect("cart")
    response = redirect(order_url(sign_order(lines)))
    return attach_cart(response, {})


def order_page(request):
    lines = read_order(request.GET.get("t", ""))
    if lines is None:
        return render(request, "catalog/order.html", {"invalid": True})
    total = cart_total_cents(lines)
    return render(
        request,
        "catalog/order.html",
        {"invalid": False, "lines": lines, "total": format_brl(total)},
    )
