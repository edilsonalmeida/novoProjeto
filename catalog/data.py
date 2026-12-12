"""Catálogo fixo. Nada aqui é lido ou gravado em banco."""

STYLES = (
    {"slug": "ofensiva", "label": "Ofensiva"},
    {"slug": "allround", "label": "Allround"},
    {"slug": "defensiva", "label": "Defensiva"},
    {"slug": "caneta", "label": "Caneta"},
)

PRODUCTS = (
    {
        "slug": "carbono-flash",
        "name": "Carbono Flash",
        "tagline": "Sai da mesa antes do adversário ajeitar o pé.",
        "price_cents": 48990,
        "style": "ofensiva",
        "level": "Avançado",
        "speed": 9,
        "spin": 8,
        "control": 6,
        "weight": "86 g",
        "plies": "5 madeira + 2 carbono",
        "handle": "FL — flare",
        "rubber": "Tensor 40°, esponja 2,1 mm",
        "accent": "#e24b16",
        "featured": True,
        "description": (
            "Montada para contra-ataque e smash de meia distância. "
            "O carbono deixa a bola curta no bloco e longa no golpe cheio. "
            "Pede timing: iniciante sente a raquete rápida demais."
        ),
    },
    {
        "slug": "spinora-x",
        "name": "Spinora X",
        "tagline": "Efeito alto sem abrir mão da trajetória.",
        "price_cents": 35990,
        "style": "ofensiva",
        "level": "Intermediário",
        "speed": 8,
        "spin": 9,
        "control": 7,
        "weight": "88 g",
        "plies": "7 camadas de madeira",
        "handle": "AN — anatômico",
        "rubber": "Tensor macio 38°, esponja 2,0 mm",
        "accent": "#c43b2c",
        "featured": True,
        "description": (
            "A borracha agarra a bola no looping de forehand e ainda "
            "perdoa o toque curto. Boa primeira raquete ofensiva para quem "
            "já treina efeito e quer sair da madeira de clube."
        ),
    },
    {
        "slug": "looping-pro",
        "name": "Looping Pro",
        "tagline": "Arco alto, segunda bola pesada.",
        "price_cents": 42990,
        "style": "ofensiva",
        "level": "Avançado",
        "speed": 8,
        "spin": 9,
        "control": 7,
        "weight": "87 g",
        "plies": "5 madeira + 2 arylate",
        "handle": "FL — flare",
        "rubber": "Tensor 42° no forehand, 38° no backhand",
        "accent": "#b45309",
        "featured": False,
        "description": (
            "Montagem assimétrica: lado direito mais duro para o looping, "
            "lado esquerdo mais macio para o bloqueio. Feita para quem "
            "gira a bola e fecha o ponto na terceira."
        ),
    },
    {
        "slug": "linha-reta",
        "name": "Linha Reta",
        "tagline": "Coloca a bola onde você olha.",
        "price_cents": 27990,
        "style": "allround",
        "level": "Intermediário",
        "speed": 7,
        "spin": 7,
        "control": 8,
        "weight": "85 g",
        "plies": "5 camadas de madeira",
        "handle": "ST — reto",
        "rubber": "Allround 37°, esponja 1,8 mm",
        "accent": "#0f766e",
        "featured": True,
        "description": (
            "Equilíbrio clássico de clube. Serve para saque, push e "
            "contra-ataque sem surpreender a mão. Recomendada para quem "
            "alterna entre treino e pelada sem querer uma raquete nervosa."
        ),
    },
    {
        "slug": "club-inicio",
        "name": "Club Início",
        "tagline": "A primeira raquete que não atrapalha o aprendizado.",
        "price_cents": 14990,
        "style": "allround",
        "level": "Iniciante",
        "speed": 5,
        "spin": 6,
        "control": 9,
        "weight": "82 g",
        "plies": "5 camadas de madeira",
        "handle": "FL — flare",
        "rubber": "Controle 35°, esponja 1,5 mm",
        "accent": "#15803d",
        "featured": False,
        "description": (
            "Lenta de propósito. A bola fica mais tempo na borracha, "
            "então o saque e o push curto saem previsíveis. Quando o "
            "golpe estabilizar, o próximo passo é a Linha Reta ou a Spinora X."
        ),
    },
    {
        "slug": "defesa-longa",
        "name": "Defesa Longa",
        "tagline": "Devolve o smash e espera o erro.",
        "price_cents": 31990,
        "style": "defensiva",
        "level": "Intermediário",
        "speed": 5,
        "spin": 8,
        "control": 9,
        "weight": "80 g",
        "plies": "5 madeira, lâmina fina",
        "handle": "ST — reto",
        "rubber": "Pino longo no backhand, lisa no forehand",
        "accent": "#1d4ed8",
        "featured": False,
        "description": (
            "O backhand com pino longo varia o efeito na defesa longe da "
            "mesa. O forehand liso ainda permite um ataque ocasional. "
            "Para quem gosta de ponto longo e de ler o adversário."
        ),
    },
    {
        "slug": "bloco-firme",
        "name": "Bloco Firme",
        "tagline": "Segura o looping sem recuar dois passos.",
        "price_cents": 29990,
        "style": "defensiva",
        "level": "Intermediário",
        "speed": 6,
        "spin": 6,
        "control": 9,
        "weight": "89 g",
        "plies": "5 madeira + 2 fibra de vidro",
        "handle": "AN — anatômico",
        "rubber": "Lisa média 39°, esponja fina 1,6 mm",
        "accent": "#1e3a8a",
        "featured": False,
        "description": (
            "A fibra de vidro dá um bloco curto e estável, perto da mesa. "
            "Não é raquete de defesa longe: é para quem fecha o ângulo "
            "e devolve a bola no cotovelo do adversário."
        ),
    },
    {
        "slug": "caneta-classica",
        "name": "Caneta Clássica",
        "tagline": "Punho curto, punho solto, bola com curva.",
        "price_cents": 24990,
        "style": "caneta",
        "level": "Intermediário",
        "speed": 7,
        "spin": 8,
        "control": 7,
        "weight": "78 g",
        "plies": "5 camadas de madeira",
        "handle": "CS — caneta",
        "rubber": "Lisa no forehand, pino curto no verso",
        "accent": "#7c2d12",
        "featured": False,
        "description": (
            "Cabo de caneta para o saque de pulso e o forehand de lado. "
            "O verso com pino curto serve para o bloqueio e para um "
            "ataque surpresa. Não tente usá-la como shakehand."
        ),
    },
)

_BY_SLUG = {product["slug"]: product for product in PRODUCTS}


def format_brl(cents):
    reais, centavos = divmod(int(cents), 100)
    grouped = f"{reais:,}".replace(",", ".")
    return f"R$ {grouped},{centavos:02d}"


def present(product):
    return {
        **product,
        "price": format_brl(product["price_cents"]),
        "style_label": style_label(product["style"]),
    }


def get_product(slug):
    product = _BY_SLUG.get(slug)
    if product is None:
        return None
    return present(product)


def filter_products(style=None, query=None):
    items = [present(product) for product in PRODUCTS]
    if style:
        items = [product for product in items if product["style"] == style]
    if query:
        needle = query.casefold().strip()
        if needle:
            items = [
                product
                for product in items
                if needle in product["name"].casefold()
                or needle in product["tagline"].casefold()
                or needle in product["description"].casefold()
                or needle in product["level"].casefold()
            ]
    return items


def featured_products():
    return [present(product) for product in PRODUCTS if product["featured"]]


def style_label(slug):
    for style in STYLES:
        if style["slug"] == slug:
            return style["label"]
    return ""
