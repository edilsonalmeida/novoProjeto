from django.test import Client, SimpleTestCase

from .data import format_brl, get_product


class CatalogTests(SimpleTestCase):
    def setUp(self):
        self.client = Client()

    def test_home_lists_featured_racket(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Carbono Flash")
        self.assertContains(response, "A raquete certa muda o ponto.")

    def test_catalog_filters_by_style_and_search(self):
        offensive = self.client.get("/raquetes/", {"estilo": "ofensiva"})
        self.assertContains(offensive, "Spinora X")
        self.assertNotContains(offensive, "Caneta Clássica")

        search = self.client.get("/raquetes/", {"q": "pino longo"})
        self.assertContains(search, "Defesa Longa")
        self.assertNotContains(search, "Club Início")

    def test_unknown_product_is_404(self):
        response = self.client.get("/raquetes/inexistente/")
        self.assertEqual(response.status_code, 404)

    def test_price_format(self):
        self.assertEqual(format_brl(14990), "R$ 149,90")
        self.assertEqual(format_brl(100000), "R$ 1.000,00")
        self.assertEqual(get_product("club-inicio")["price"], "R$ 149,90")

    def test_cart_add_update_remove_and_checkout(self):
        added = self.client.post("/carrinho/adicionar/linha-reta/", follow=True)
        self.assertEqual(added.status_code, 200)
        self.assertContains(added, "Linha Reta")
        self.assertEqual(self.client.cookies["ponto_laranja_cart"].value != "", True)

        updated = self.client.post(
            "/carrinho/atualizar/",
            {"qty_linha-reta": "2"},
            follow=True,
        )
        self.assertContains(updated, "R$ 559,80")

        removed = self.client.post("/carrinho/remover/linha-reta/", follow=True)
        self.assertContains(removed, "O carrinho está vazio.")

        self.client.post("/carrinho/adicionar/caneta-classica/")
        self.client.post("/carrinho/adicionar/caneta-classica/")
        order = self.client.post("/checkout/", follow=True)
        self.assertContains(order, "2× Caneta Clássica")
        self.assertContains(order, "R$ 499,80")

        cart_after = self.client.get("/carrinho/")
        self.assertContains(cart_after, "O carrinho está vazio.")

        again = self.client.get(order.request["PATH_INFO"], {"t": order.request["QUERY_STRING"].split("=", 1)[1]})
        self.assertEqual(again.status_code, 200)

    def test_invalid_order_token(self):
        response = self.client.get("/pedido/", {"t": "nao-e-um-pedido"})
        self.assertContains(response, "não é um pedido válido")

    def test_checkout_without_items_returns_to_cart(self):
        response = self.client.post("/checkout/", follow=True)
        self.assertContains(response, "O carrinho está vazio.")
