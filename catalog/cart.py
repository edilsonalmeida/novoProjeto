"""Carrinho em cookie assinado. O servidor não guarda o pedido."""

import json
from urllib.parse import quote

from django.core.signing import BadSignature, Signer
from django.urls import reverse

from .data import format_brl, get_product

CART_COOKIE = "ponto_laranja_cart"
MAX_AGE = 60 * 60 * 24 * 30
MAX_QTY = 9

_CART = Signer(salt="catalog.cart.v1")
_ORDER = Signer(salt="catalog.order.v1")


def get_cart(request):
    raw = request.COOKIES.get(CART_COOKIE)
    if not raw:
        return {}
    try:
        payload = json.loads(_CART.unsign(raw))
    except (BadSignature, json.JSONDecodeError, TypeError, ValueError):
        return {}
    if not isinstance(payload, dict):
        return {}

    clean = {}
    for slug, qty in payload.items():
        if not isinstance(slug, str) or get_product(slug) is None:
            continue
        if isinstance(qty, bool) or not isinstance(qty, int):
            continue
        if qty > 0:
            clean[slug] = min(qty, MAX_QTY)
    return clean


def cart_count(cart):
    return sum(cart.values())


def cart_lines(cart):
    lines = []
    for slug, qty in cart.items():
        product = get_product(slug)
        if product is None:
            continue
        line_total = product["price_cents"] * qty
        lines.append(
            {
                "product": product,
                "qty": qty,
                "line_total_cents": line_total,
                "line_total": format_brl(line_total),
            }
        )
    return lines


def cart_total_cents(lines):
    return sum(line["line_total_cents"] for line in lines)


def attach_cart(response, cart):
    if not cart:
        response.delete_cookie(CART_COOKIE, samesite="Lax")
        return response
    response.set_cookie(
        CART_COOKIE,
        _CART.sign(json.dumps(cart, separators=(",", ":"), sort_keys=True)),
        max_age=MAX_AGE,
        httponly=True,
        samesite="Lax",
    )
    return response


def sign_order(lines):
    payload = {
        "items": [
            {"slug": line["product"]["slug"], "qty": line["qty"]} for line in lines
        ]
    }
    return _ORDER.sign(json.dumps(payload, separators=(",", ":"), sort_keys=True))


def order_url(token):
    return f"{reverse('order')}?t={quote(token, safe='')}"


def read_order(token):
    if not token:
        return None
    try:
        payload = json.loads(_ORDER.unsign(token))
    except (BadSignature, json.JSONDecodeError, TypeError, ValueError):
        return None
    items = payload.get("items") if isinstance(payload, dict) else None
    if not isinstance(items, list) or not items:
        return None

    cart = {}
    for item in items:
        if not isinstance(item, dict):
            return None
        slug = item.get("slug")
        qty = item.get("qty")
        if not isinstance(slug, str) or get_product(slug) is None:
            return None
        if isinstance(qty, bool) or not isinstance(qty, int) or not 1 <= qty <= MAX_QTY:
            return None
        cart[slug] = qty

    lines = cart_lines(cart)
    if len(lines) != len(cart):
        return None
    return lines
