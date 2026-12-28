#!/usr/bin/env python3
"""Genera las páginas estáticas de coliseopizzas.cl.

Uso: python3 _build/build.py   (desde la raíz del repositorio)
Edita los datos de abajo (pizzas, packs, comunas, textos) y vuelve a correrlo.
Jekyll (GitHub Pages) no publica carpetas que empiezan con "_", así que este archivo no queda en la web.
"""
import json, html, os
from urllib.parse import quote

SITE = "https://coliseopizzas.cl"
TEL = "56996572373"
TEL_TXT = "+56 9 9657 2373"
IG = "https://www.instagram.com/coliseo.pizzas/"
MAIL = "coliseo.pizzas@gmail.com"
GTM = "GTM-NR7T48XD"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# nombre, ingredientes (además de salsa de tomate y mozzarella), pack mínimo (1 Monarquía, 2 República, 3 Imperio), vegetariana
PIZZAS = [
    ("Tomasilio", "pepperoni", 1, 0), ("Rómulo", "tomate y albahaca", 1, 1), ("Remo", "jamón y salchichas", 1, 0),
    ("Aurelia", "espárragos", 1, 1), ("Prisco", "champiñones y pimentones salteados", 1, 1), ("Servio", "jamón y champiñones salteados", 1, 0),
    ("Alessandro", "tomate y cebolla morada", 2, 1), ("Tulio", "choclo y aceitunas", 2, 1), ("Julio César", "cebolla caramelizada y queso azul", 2, 1),
    ("Vespaciano", "jamón serrano y rúcula", 2, 0), ("Nerón", "tomate cherry y pesto", 2, 1), ("Cómodo", "jamón y piña", 2, 0),
    ("Domiciano", "pollo BBQ y salsa BBQ", 3, 0), ("Caracalla", "pollo teriyaki y cebolla caramelizada", 3, 0),
    ("Quattro Formaggi", "queso crema, queso azul y parmesano", 3, 1), ("Tito", "mechada y cebolla caramelizada", 3, 0),
    ("Justiniano", "mechada y queso azul", 3, 0), ("Cristiano", "huevo frito y tocino", 3, 0),
    ("Adriano", "salmón ahumado y queso crema", 3, 0), ("Francesco", "mechada y palta", 3, 0),
]
PACKS = [
    ("Monarquía", 1, "6 variedades clásicas. Ideal para celebraciones chicas y medianas."),
    ("República", 2, "12 variedades: las clásicas más opciones premium. La que más eligen nuestros clientes."),
    ("Imperio", 3, "El menú completo: 20 variedades, con ingredientes exclusivos."),
]
LEVEL = {1: "Todos los packs", 2: "Desde República", 3: "Solo Imperio"}
COMUNAS = ["Lo Barnechea", "Las Condes", "Vitacura", "Providencia", "La Reina", "Ñuñoa", "Chicureo y Colina", "Huechuraba"]

FAQ_ALL = [
    ("¿Qué es el carrito de pizzas de Coliseo?",
     "Es un servicio de pizzas para eventos: llegamos con nuestros hornos a la piedra y cocineros, y preparamos pizzas en vivo frente a tus invitados durante la celebración."),
    ("¿Cuántas pizzas necesito para mi evento?",
     "Si las pizzas son para picotear, recomendamos 1 pizza cada 3 personas. Si son el plato principal, 1 pizza cada 2 personas. Te ayudamos a calcularlo cuando cotizas."),
    ("¿A qué comunas llegan?",
     "Trabajamos en Lo Barnechea, Las Condes, Vitacura, Providencia, La Reina, Ñuñoa, Chicureo, Colina y Huechuraba. Si tu evento es en otra comuna de Santiago, escríbenos y lo vemos."),
    ("¿Tienen pizzas vegetarianas?",
     "Sí. Todos los packs incluyen opciones vegetarianas, como Rómulo (tomate y albahaca), Aurelia (espárragos) y Prisco (champiñones y pimentones)."),
    ("¿Cuánto dura el servicio?",
     "Cocinamos hasta que se terminen las pizzas del pack o hasta 3 horas, lo que ocurra primero."),
    ("¿Pueden repartir las pizzas entre los invitados?",
     "Sí. Además de los cocineros, puedes sumar un garzón que reparte las pizzas por las mesas."),
    ("¿Cómo reservo una fecha?",
     "Escríbenos por WhatsApp con la fecha, la comuna, la cantidad de personas y el tipo de evento. Te mandamos la propuesta y la fecha queda reservada con un abono."),
]

WA_SVG = '<svg class="wa-ico" viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.1-1.2-.5-2.4-1.5-.9-.8-1.5-1.8-1.6-2.1-.2-.3 0-.5.1-.6l.4-.5c.1-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.8-.7 2-1.4.2-.7.2-1.3.2-1.4-.1-.1-.3-.2-.6-.3M12 21.8c-1.8 0-3.5-.5-5-1.4l-.4-.2-3.7 1 1-3.6-.2-.4C2.6 15.6 2.1 13.8 2.1 12 2.1 6.5 6.5 2.1 12 2.1c2.6 0 5.1 1 7 2.9 1.9 1.9 2.9 4.4 2.9 7 0 5.5-4.4 9.8-9.9 9.8M20.5 3.5C18.2 1.2 15.2 0 12 0 5.4 0 .1 5.3.1 11.9c0 2.1.6 4.2 1.6 6L0 24l6.3-1.6c1.8 1 3.8 1.5 5.7 1.5 6.6 0 11.9-5.3 11.9-11.9 0-3.2-1.2-6.2-3.4-8.5"/></svg>'

e = html.escape
def wa(msg): return f"https://wa.me/{TEL}?text={quote(msg)}"
def wbtn(label, msg, loc, cls="btn"):
    return f'<a class="{cls}" href="{e(wa(msg))}" target="_blank" rel="noopener" data-loc="{loc}">{WA_SVG}{e(label)}</a>'
def pic(name, alt, w=800, h=600, cls="", lazy=True, sizes=None, big=False):
    src = f"/img/{name}-800"
    srcset_w = f"/img/{name}-800.webp 800w, /img/{name}-1600.webp 1600w" if big else f"{src}.webp"
    srcset_j = f"/img/{name}-800.jpg 800w, /img/{name}-1600.jpg 1600w" if big else f"{src}.jpg"
    s = f' sizes="{sizes}"' if sizes else ""
    ld = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    c = f' class="{cls}"' if cls else ""
    return (f'<picture{c}><source type="image/webp" srcset="{srcset_w}"{s}>'
            f'<img src="{src}.jpg" srcset="{srcset_j}"{s} alt="{e(alt)}" width="{w}" height="{h}"{ld}></picture>')

NAV = [("/#eventos", "Eventos"), ("/#packs", "Packs"), ("/#menu", "Menú"), ("/#como", "Cómo funciona"), ("/#preguntas", "Preguntas")]

def head(title, desc, path, extra_ld, image="/img/share.jpg"):
    url = SITE + path
    biz = {
        "@context": "https://schema.org", "@type": "FoodEstablishment", "@id": SITE + "/#negocio",
        "name": "Coliseo Pizzas", "alternateName": "Coliseo Pizzas Carrito Eventos",
        "description": "Carrito de pizzas a la piedra para eventos: matrimonios, eventos de empresa y cumpleaños en Santiago.",
        "servesCuisine": ["Pizza", "Comida italiana"], "priceRange": "$$",
        "url": SITE + "/", "telephone": "+" + TEL, "email": MAIL,
        "image": SITE + "/img/hero-1600.jpg", "logo": SITE + "/img/icon-512.png",
        "address": {"@type": "PostalAddress", "addressLocality": "Santiago", "addressRegion": "Región Metropolitana", "addressCountry": "CL"},
        "areaServed": [{"@type": "City", "name": c} for c in ["Lo Barnechea", "Las Condes", "Vitacura", "Providencia", "La Reina", "Ñuñoa", "Colina", "Huechuraba", "Santiago"]],
        "sameAs": [IG],
        "hasMenu": SITE + "/#menu",
    }
    lds = [biz] + extra_ld
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds)
    return f"""<!DOCTYPE html>
<html lang="es-CL">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#2b2624">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Coliseo Pizzas">
<meta property="og:locale" content="es_CL">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}{image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Oswald:wght@500;600&family=Inter:wght@400;500;600&display=swap">
<link rel="stylesheet" href="/assets/site.css">
{ld}
<script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','{GTM}');</script>
</head>
<body>
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id={GTM}" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
<a class="skip" href="#contenido">Saltar al contenido</a>
"""

def nav(active=""):
    items = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)
    drop = "".join(f'<a href="{h}">{t}</a>' for h, t in NAV)
    return f"""<header class="nav"><div class="wrap">
  <a class="logo" href="/" aria-label="Coliseo Pizzas, inicio"><img src="/img/logo.png" alt="Coliseo Pizzas" width="400" height="325"></a>
  <nav aria-label="Principal"><ul class="main">{items}</ul></nav>
  {wbtn("Cotizar", "Hola! Quiero cotizar el carrito de pizzas para un evento.", "nav", "btn top")}
  <details><summary aria-label="Abrir menú"><span></span></summary><div class="drop">{drop}{wbtn("Cotizar por WhatsApp", "Hola! Quiero cotizar el carrito de pizzas para un evento.", "menu-movil")}</div></details>
</div></header>
<main id="contenido">
"""

def foot():
    links_ev = "".join(f'<li><a href="/{s}/">Carrito de pizzas para {n.lower()}</a></li>' for s, n in [("matrimonios", "Matrimonios"), ("empresas", "Empresas"), ("cumpleanos", "Cumpleaños")])
    return f"""</main>
<footer><div class="wrap">
  <div><h4>Coliseo Pizzas</h4><p>Carrito de pizzas a la piedra para eventos en Santiago.</p></div>
  <div><h4>Eventos</h4><ul>{links_ev}</ul></div>
  <div><h4>Contacto</h4><ul>
    <li><a href="{e(wa('Hola!'))}" target="_blank" rel="noopener" data-loc="footer">WhatsApp {TEL_TXT}</a></li>
    <li><a href="{IG}" target="_blank" rel="noopener">Instagram @coliseo.pizzas</a></li>
    <li><a href="mailto:{MAIL}">{MAIL}</a></li>
  </ul></div>
</div></footer>
<a class="fab" href="{e(wa('Hola! Quiero cotizar el carrito de pizzas para un evento.'))}" target="_blank" rel="noopener" data-loc="flotante" aria-label="Escribir por WhatsApp">{WA_SVG.replace('wa-ico','')}</a>
<script src="/assets/site.js" defer></script>
</body>
</html>
"""

def packs_html():
    out = []
    for n, l, d in PACKS:
        lis = "".join(f'<li{" class=n" if p[2] == l and l > 1 else ""}>{e(p[0])}</li>' for p in PIZZAS if p[2] <= l)
        tag = '<span class="tag">Más elegido</span>' if l == 2 else ""
        out.append(f'<article class="pack{" top" if l == 2 else ""}">{tag}<h3>{n}</h3><p>{d}</p><ul aria-label="Pizzas del pack {n}">{lis}</ul>'
                   f'{wbtn("Cotizar " + n, f"Hola! Quiero cotizar el pack {n}. Fecha: , comuna: , personas: , tipo de evento: ", "pack-" + n.lower())}</article>')
    return f'<div class="packs">{"".join(out)}</div>'

def menu_html():
    V = ' <span title="Vegetariana">(V)</span>'
    its = "".join(f'<div class="it"><div><h3>{e(n)}{V if v else ""}</h3><p>{e(i[0].upper() + i[1:])}</p></div><span class="lv">{LEVEL[l]}</span></div>' for n, i, l, v in PIZZAS)
    return f'<div class="menu">{its}</div>'

def faq_html(items):
    return '<div class="faq">' + "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in items) + "</div>"

def faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

def como_html():
    zonas = "".join(f"<li>{c}</li>" for c in COMUNAS)
    return f"""<section class="band dark" id="como"><div class="wrap">
  <h2>Cómo funciona</h2>
  <ol class="steps">
    <li><b>1</b><h3>Nos escribes</h3><p>Cuéntanos la fecha, la comuna, cuántas personas son y qué tipo de evento es.</p></li>
    <li><b>2</b><h3>Te mandamos la propuesta</h3><p>Te recomendamos el pack y la cantidad de pizzas para tu evento, y reservamos tu fecha.</p></li>
    <li><b>3</b><h3>Cocinamos en vivo</h3><p>Llegamos con el carrito y los hornos a la piedra, y servimos pizzas recién hechas durante el evento.</p></li>
  </ol>
  <div class="zone">
    <h3>Dónde llegamos</h3>
    <ul>{zonas}</ul>
    <p>¿Tu evento es en otra comuna de Santiago? Escríbenos y lo vemos.</p>
  </div>
</div></section>
"""

def cta_html(msg="Hola! Quiero reservar una fecha para el carrito de pizzas."):
    return f"""<section class="band cta" id="reserva"><div class="wrap">
  <img class="logo" src="/img/logo.png" alt="" width="400" height="325" loading="lazy">
  <h2>Reserva tu fecha</h2>
  <p class="lead">Cuéntanos la fecha, la comuna y cuántas personas son, y te mandamos la propuesta.</p>
  {wbtn("Escribir por WhatsApp", msg, "cierre")}
  <p>{TEL_TXT} · <a href="{IG}" target="_blank" rel="noopener">@coliseo.pizzas</a></p>
</div></section>
"""

def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8").write(content)

# ---------- Inicio ----------
home_title = "Carrito de pizzas para eventos en Santiago | Coliseo Pizzas"
home_desc = "Carrito de pizzas a la piedra para matrimonios, eventos de empresa y cumpleaños en Santiago. Cocinamos en vivo en Lo Barnechea, Las Condes, Vitacura y más. Cotiza por WhatsApp."
uses = [("matrimonios", "garzon", "Matrimonios", "El bajón que nadie olvida: pizza caliente recién salida del horno cuando la fiesta está en su mejor momento.", "Garzón ofreciendo pizza a los invitados de un matrimonio", 800, 1067),
        ("empresas", "mesa", "Eventos de empresa", "Fiestas de fin de año, aniversarios y jornadas de equipo. El horno en vivo se vuelve el punto de encuentro.", "Mesa de trabajo del carrito con ingredientes frescos", 800, 678),
        ("cumpleanos", "servicio", "Cumpleaños y celebraciones", "En tu casa o donde sea la celebración. Tú disfrutas con tus invitados, nosotros cocinamos.", "Pizza servida en una celebración", 800, 800)]
cards = "".join(f'<a class="card" href="/{s}/">{pic(img, alt, w, h)}<div><h3>{t}</h3><p>{d}</p><span class="more">Ver más →</span></div></a>' for s, img, t, d, alt, w, h in uses)
home = head(home_title, home_desc, "/", [faq_ld(FAQ_ALL)]) + nav() + f"""
<section class="hero"><div class="grid">
  <div class="txt">
    <h1>Carrito de pizzas a la piedra para tu evento</h1>
    <p class="sub">Pizzas hechas en el minuto, frente a tus invitados. Llevamos el horno a matrimonios, eventos de empresa y cumpleaños en Santiago.</p>
    <div class="ctas">{wbtn("Cotizar por WhatsApp", "Hola! Quiero cotizar el carrito de pizzas para un evento.", "hero")}<a class="btn ghost" href="#packs">Ver packs</a></div>
    <ul class="facts"><li><b>20</b> variedades</li><li><b>3</b> packs</li><li>Horno a la piedra en vivo</li></ul>
  </div>
  {pic("hero", "Pizzas a la piedra recién salidas del horno servidas en un evento", 1600, 1200, lazy=False, sizes="(max-width: 860px) 100vw, 55vw", big=True)}
</div></section>

<section class="band" id="eventos"><div class="wrap">
  <h2>Pizzas en vivo para cada tipo de evento</h2>
  <p class="lead">Nuestro carrito de pizzas llega con hornos a la piedra y cocineros, y prepara cada pizza en el momento. Tus invitados la reciben recién salida del horno.</p>
  <div class="cards">{cards}</div>
</div></section>

<section class="band sand" id="packs"><div class="wrap">
  <h2>Elige tu pack</h2>
  <p class="lead">Los packs cambian según las pizzas que puedes elegir. Recomendamos 1 pizza cada 3 personas para picoteo, o 1 cada 2 si es el plato principal.</p>
  {packs_html()}
</div></section>

<section class="band" id="menu"><div class="wrap">
  <h2>Nuestro menú de pizzas</h2>
  <p class="lead">Todas llevan salsa de tomate y mozzarella. (V) = vegetariana. Al lado de cada pizza aparece en qué pack está.</p>
  {menu_html()}
  <div class="strip">
    {pic("palta", "Pizza a la piedra con palta y tomate", 800, 832)}
    {pic("pesto", "Pizza Nerón con tomate cherry y pesto", 800, 982)}
    {pic("huevo", "Pizza Cristiano con huevo frito y tocino", 800, 1003)}
    {pic("mechada", "Pizza Tito con mechada y cebolla caramelizada", 800, 982)}
    {pic("jamon", "Pizza Servio con jamón y champiñones", 800, 982)}
  </div>
</div></section>
""" + como_html() + f"""
<section class="band" id="preguntas"><div class="wrap">
  <h2>Preguntas frecuentes</h2>
  {faq_html(FAQ_ALL)}
</div></section>
""" + cta_html() + foot()
write("index.html", home)

# ---------- Páginas por tipo de evento ----------
EVENTS = {
    "matrimonios": dict(
        name="Matrimonios", img="garzon", iw=800, ih=1067, alt="Garzón ofreciendo pizza a los invitados de un matrimonio",
        title="Carrito de pizzas para matrimonios en Santiago | Coliseo Pizzas",
        desc="Carrito de pizzas a la piedra para el bajón de tu matrimonio. Pizzas en vivo en Lo Barnechea, Las Condes, Vitacura, Chicureo y más. Cotiza por WhatsApp.",
        h1="Carrito de pizzas para matrimonios",
        intro="El bajón que tus invitados van a recordar: pizzas a la piedra hechas en el momento, justo cuando la fiesta está en su mejor punto. Llegamos con el carrito, los hornos y los cocineros, y nos encargamos de todo.",
        why=[("Pizza caliente a la hora del bajón", "Cocinamos en vivo, así que cada pizza sale recién hecha, no recalentada."),
             ("Sin interrumpir la fiesta", "Nos instalamos en un rincón y trabajamos solos. Si quieres, sumas un garzón que reparte por las mesas."),
             ("Para todos los gustos", "Clásicas, vegetarianas y premium, como salmón ahumado o mechada con palta en el pack Imperio.")],
        msg="Hola! Quiero cotizar el carrito de pizzas para mi matrimonio. Fecha: , comuna: , invitados: ",
        faq=[0, 1, 5, 3, 6]),
    "empresas": dict(
        name="Empresas", img="mesa", iw=800, ih=678, alt="Mesa de trabajo del carrito de pizzas con ingredientes frescos",
        title="Carrito de pizzas para eventos de empresa en Santiago | Coliseo Pizzas",
        desc="Carrito de pizzas a la piedra para fiestas de fin de año, aniversarios y eventos corporativos en Santiago. Pizzas en vivo para tu equipo. Cotiza por WhatsApp.",
        h1="Carrito de pizzas para eventos de empresa",
        intro="Fiestas de fin de año, aniversarios, jornadas de equipo o un after office: el horno a la piedra en vivo se vuelve el punto de encuentro y la gente conversa mientras espera su pizza.",
        why=[("Una experiencia, no solo comida", "Los cocineros preparan cada pizza frente a tu equipo. Es parte de la entretención del evento."),
             ("Escala a tu equipo", "Tres packs y la cantidad de pizzas que necesites, según cuántas personas son y si es picoteo o plato principal."),
             ("Cero trabajo para ti", "Llegamos, nos instalamos, cocinamos y dejamos todo listo. Tú solo eliges el pack.")],
        msg="Hola! Quiero cotizar el carrito de pizzas para un evento de empresa. Fecha: , comuna: , personas: ",
        faq=[0, 1, 2, 4, 6]),
    "cumpleanos": dict(
        name="Cumpleaños", img="servicio", iw=800, ih=800, alt="Pizza a la piedra servida en un cumpleaños",
        title="Carrito de pizzas para cumpleaños en Santiago | Coliseo Pizzas",
        desc="Carrito de pizzas a la piedra para cumpleaños y celebraciones en tu casa. Pizzas en vivo en Lo Barnechea, Las Condes, Vitacura, Chicureo y más. Cotiza por WhatsApp.",
        h1="Carrito de pizzas para cumpleaños",
        intro="Celebra en tu casa sin cocinar ni lavar: llegamos con el carrito y los hornos a la piedra, y preparamos pizzas recién hechas para tus invitados mientras tú disfrutas.",
        why=[("Tú disfrutas, nosotros cocinamos", "Nos instalamos en el patio o la terraza y cocinamos durante la celebración."),
             ("Para grandes y chicos", "Desde la clásica de pepperoni hasta opciones premium y vegetarianas."),
             ("Fácil de cotizar", "Nos dices la fecha, la comuna y cuántos son, y te mandamos la propuesta por WhatsApp.")],
        msg="Hola! Quiero cotizar el carrito de pizzas para un cumpleaños. Fecha: , comuna: , invitados: ",
        faq=[1, 3, 2, 4, 6]),
}
for slug, d in EVENTS.items():
    faq = [FAQ_ALL[i] for i in d["faq"]]
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Inicio", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": d["name"], "item": f"{SITE}/{slug}/"}]}
    service = {"@context": "https://schema.org", "@type": "Service", "name": d["h1"], "serviceType": "Carrito de pizzas para eventos",
               "provider": {"@id": SITE + "/#negocio"}, "areaServed": "Santiago, Chile", "url": f"{SITE}/{slug}/"}
    why = "".join(f"<li><h3>{e(t)}</h3><p>{e(x)}</p></li>" for t, x in d["why"])
    page = head(d["title"], d["desc"], f"/{slug}/", [faq_ld(faq), crumbs, service]) + nav() + f"""
<section class="band"><div class="wrap split">
  <div>
    <p><a href="/">Inicio</a> › {d['name']}</p>
    <h1 style="font-size:clamp(36px,5.4vw,58px);margin:8px 0 18px">{d['h1']}</h1>
    <p class="lead">{d['intro']}</p>
    <div style="display:flex;flex-wrap:wrap;gap:12px;margin-top:8px">{wbtn("Cotizar por WhatsApp", d['msg'], "hero-" + slug)}<a class="btn ghost" href="#packs">Ver packs</a></div>
  </div>
  {pic(d['img'], d['alt'], d['iw'], d['ih'], lazy=False)}
</div></section>
<section class="band sand"><div class="wrap">
  <h2>Por qué Coliseo para tu evento</h2>
  <ul class="why">{why}</ul>
</div></section>
<section class="band" id="packs"><div class="wrap">
  <h2>Packs de pizzas</h2>
  <p class="lead">Recomendamos 1 pizza cada 3 personas para picoteo, o 1 cada 2 si es el plato principal. <a href="/#menu">Ver el menú completo</a>.</p>
  {packs_html()}
</div></section>
""" + como_html() + f"""
<section class="band" id="preguntas"><div class="wrap">
  <h2>Preguntas frecuentes</h2>
  {faq_html(faq)}
</div></section>
""" + cta_html(d["msg"]) + foot()
    write(f"{slug}/index.html", page)

# ---------- 404, sitemap, robots ----------
write("404.html", head("Página no encontrada | Coliseo Pizzas", "La página que buscas no existe.", "/404.html", []).replace('content="index, follow, max-image-preview:large"', 'content="noindex"') + nav() +
      f'<section class="band cta"><div class="wrap"><h1 style="font-size:44px">No encontramos esta página</h1><p class="lead">Puede que el link haya cambiado.</p><a class="btn" href="/">Ir al inicio</a></div></section>' + foot())
urls = ["/", "/matrimonios/", "/empresas/", "/cumpleanos/"]
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
      "".join(f"  <url><loc>{SITE}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
print("ok")
