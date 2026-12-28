#!/usr/bin/env python3
"""Genera las páginas estáticas de coliseopizzas.cl.

Uso: python3 _build/build.py   (desde la raíz del repositorio)
Edita los datos de abajo (pizzas, packs, textos) y vuelve a correrlo.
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
import hashlib
VER = hashlib.md5(b"".join(open(os.path.join(ROOT, "assets", f), "rb").read() for f in ("site.css", "site.js"))).hexdigest()[:8]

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
    ("Monarquía", 1, "Las 6 clásicas. Para celebraciones chicas y medianas."),
    ("República", 2, "12 variedades, con opciones premium. La más elegida."),
    ("Imperio", 3, "El menú completo: las 20 variedades."),
]
# fotos de pizzas (archivo, nombre de la pizza)
SHOTS = [("p-romulo", "Rómulo"), ("p-neron", "Nerón"), ("p-vespaciano", "Vespaciano"), ("p-tito", "Tito"), ("p-servio", "Servio")]

# Mensajes reales de clientes por Instagram (texto, nombre como aparece). Faltan los nombres de los mensajes de WhatsApp de 2026.
QUOTES = [
    ("Estuvo increíble. Exquisitas las pizzas y excelente servicio. De verdad se pasaron. Le di el dato a varias mamás que me preguntaron.", "Cliente · 2026"),
    ("Gracias por todo ayer, salieron increíbles. Los vamos a volver a contratar sin lugar a dudas.", "Francisco V."),
    ("Excelente todo ayer. Increíbles las pizzas, muy ricas, y el servicio de lujo. Dejaron todo impecable y no pararon de salir pizzas. Súper recomendado.", "Cliente · 2026"),
    ("¡La gente lo gozó! Me pidieron demasiado el dato. Las pizzas estuvieron increíbles y el servicio, 1.000.000/100.", "Cliente · 2026"),
    ("Se quedaron comentando después: buenísimas las pizzas. Discutieron mucho rato cómo hicieron para que las masas queden tan buenas.", "Beatriz"),
    ("Muy agradecida de ustedes. El servicio fue excelente, 100% recomendado.", "Cliente · 2026"),
    ("Salió todo genial el evento. Los chicos que llegaron, súper atentos, y entregaron un muy buen servicio.", "Cliente · 2026"),
    ("¡Espectaculares las pizzas! Muchas gracias.", "María S."),
    ("Buenísimas las pizzas. Les pasé a todos el dato, ¡causaron sensación!", "Cliente · 2026"),
    ("Muchísimas gracias. Un éxito: se acabaron todas las pizzas.", "Cliente · 2026"),
    ("Los conocí en una fiesta y me encantaron las pizzas. Deliciosas.", "Soledad B."),
    ("Muchas gracias por todo ayer. 10/10 las pizzas.", "Cliente · 2026"),
    ("Esperamos verlos pronto en otro evento. ¡Hasta mi suegro quedó contento!", "Cliente · 2026"),
]

# Empresas atendidas (confirmadas por Ricardo o por boletas/historias) y fotos de eventos
CLIENTS = [("tvn.svg", "TVN", 34), ("scotiabank.png", "Scotiabank", 32), ("buk.png", "Buk", 32), ("uc.png", "Pontificia Universidad Católica de Chile", 60), ("w-santiago.png", "W Santiago", 48), ("pellegrini.png", "Pellegrini & Rencoret Abogados", 34)]
EVENT_PICS = [("e-tvnteam", "TVN", 900, 784), ("e-buk", "Buk · 100 pizzas en el MUT", 900, 536), ("e-w", "Hotel W Santiago", 450, 672),
              ("e-night", "Evento nocturno", 750, 1013), ("e-duo", "Nuestro equipo", 705, 746), ("estacion2-800", "Estación lista para el evento", 800, 638)]

FAQ_ALL = [
    ("¿Cuántas pizzas necesito?",
     "Para picotear, 1 pizza cada 3 personas. Si son el plato principal, 1 cada 2. Te ayudamos a calcularlo cuando cotizas."),
    ("¿A qué comunas llegan?",
     "A todo Santiago, principalmente al sector oriente: Lo Barnechea, Vitacura, Las Condes, Providencia, La Reina, Ñuñoa, Chicureo y Colina."),
    ("¿Cuánto dura el servicio?",
     "Cocinamos hasta que se terminen las pizzas del pack o hasta 3 horas, lo que ocurra primero."),
    ("¿Tienen opciones vegetarianas?",
     "Sí. Todos los packs incluyen pizzas vegetarianas, marcadas con (V) en el menú."),
    ("¿Pueden repartir las pizzas en las mesas?",
     "Sí. Puedes sumar un garzón que reparte las pizzas entre los invitados."),
    ("¿Cómo reservo?",
     "Escríbenos por WhatsApp con la fecha, la comuna y la cantidad de personas. Te mandamos la propuesta y la fecha queda reservada con un abono."),
]

WA_SVG = '<svg class="wa-ico" viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.1-1.2-.5-2.4-1.5-.9-.8-1.5-1.8-1.6-2.1-.2-.3 0-.5.1-.6l.4-.5c.1-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.8-.7 2-1.4.2-.7.2-1.3.2-1.4-.1-.1-.3-.2-.6-.3M12 21.8c-1.8 0-3.5-.5-5-1.4l-.4-.2-3.7 1 1-3.6-.2-.4C2.6 15.6 2.1 13.8 2.1 12 2.1 6.5 6.5 2.1 12 2.1c2.6 0 5.1 1 7 2.9 1.9 1.9 2.9 4.4 2.9 7 0 5.5-4.4 9.8-9.9 9.8M20.5 3.5C18.2 1.2 15.2 0 12 0 5.4 0 .1 5.3.1 11.9c0 2.1.6 4.2 1.6 6L0 24l6.3-1.6c1.8 1 3.8 1.5 5.7 1.5 6.6 0 11.9-5.3 11.9-11.9 0-3.2-1.2-6.2-3.4-8.5"/></svg>'
CHECK = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M4 10.5l4 4 8-9" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'

e = html.escape
MSG = "Hola! Quiero cotizar el carrito de pizzas para un evento. Fecha: , comuna: , personas: "
def wa(msg): return f"https://wa.me/{TEL}?text={quote(msg)}"
def wbtn(label, msg, loc, cls="btn"):
    return f'<a class="{cls}" href="{e(wa(msg))}" target="_blank" rel="noopener" data-loc="{loc}">{WA_SVG}{e(label)}</a>'
def pic(name, alt, w, h, cls="", lazy=True, sizes=None, srcset=None):
    """srcset: lista de (archivo_sin_ext, ancho) para variantes; si no, una sola imagen."""
    if srcset:
        sw = ", ".join(f"/img/{n}.webp {wd}w" for n, wd in srcset); sj = ", ".join(f"/img/{n}.jpg {wd}w" for n, wd in srcset)
        src = f"/img/{srcset[0][0]}.jpg"
    else:
        sw, sj, src = f"/img/{name}.webp", f"/img/{name}.jpg", f"/img/{name}.jpg"
    s = f' sizes="{sizes}"' if sizes else ""
    ld = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    c = f' class="{cls}"' if cls else ""
    return (f'<picture{c}><source type="image/webp" srcset="{sw}"{s}>'
            f'<img src="{src}" srcset="{sj}"{s} alt="{e(alt)}" width="{w}" height="{h}"{ld}></picture>')

NAV = [("/#menu", "Packs y menú"), ("/#como", "Cómo funciona"), ("/#preguntas", "Preguntas")]

def head(title, desc, path, extra_ld):
    url = SITE + path
    biz = {
        "@context": "https://schema.org", "@type": "FoodEstablishment", "@id": SITE + "/#negocio",
        "name": "Coliseo Pizzas", "alternateName": "Coliseo Pizzas Carrito Eventos",
        "description": "Carrito de pizzas a la piedra para eventos: matrimonios, eventos de empresa y cumpleaños en Santiago.",
        "servesCuisine": ["Pizza", "Comida italiana"], "priceRange": "$$",
        "url": SITE + "/", "telephone": "+" + TEL, "email": MAIL,
        "image": SITE + "/img/e-hero-1350.jpg", "logo": SITE + "/img/icon-512.png",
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
<meta name="theme-color" content="#211d1b">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Coliseo Pizzas">
<meta property="og:locale" content="es_CL">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/img/share.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600&family=Inter:wght@400;500;600&display=swap">
<link rel="stylesheet" href="/assets/site.css?v={VER}">
{ld}
<script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','{GTM}');</script>
</head>
<body>
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id={GTM}" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
<a class="skip" href="#contenido">Saltar al contenido</a>
"""

def nav():
    items = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)
    drop = "".join(f'<a href="{h}">{t}</a>' for h, t in NAV)
    return f"""<header class="nav"><div class="wrap">
  <a class="logo" href="/" aria-label="Coliseo Pizzas, inicio"><img src="/img/logo.png" alt="Coliseo Pizzas" width="400" height="325"></a>
  <nav aria-label="Principal"><ul class="main">{items}</ul></nav>
  {wbtn("Cotizar", MSG, "nav", "btn sm top")}
  <details><summary aria-label="Abrir menú"><span></span></summary><div class="drop">{drop}{wbtn("Cotizar por WhatsApp", MSG, "menu-movil")}</div></details>
</div></header>
<main id="contenido">
"""

def foot():
    ev = "".join(f'<li><a href="/{s}/">{n}</a></li>' for s, n in [("matrimonios", "Matrimonios"), ("empresas", "Eventos de empresa"), ("cumpleanos", "Cumpleaños")])
    return f"""</main>
<footer><div class="wrap">
  <div><img src="/img/logo.png" alt="Coliseo Pizzas" width="400" height="325" loading="lazy" class="flogo"><p>Carrito de pizzas a la piedra para eventos en Santiago.</p></div>
  <div><h4>Eventos</h4><ul>{ev}</ul></div>
  <div><h4>Contacto</h4><ul>
    <li><a href="{e(wa('Hola!'))}" target="_blank" rel="noopener" data-loc="footer">WhatsApp {TEL_TXT}</a></li>
    <li><a href="{IG}" target="_blank" rel="noopener">Instagram @coliseo.pizzas</a></li>
    <li><a href="mailto:{MAIL}">{MAIL}</a></li>
  </ul></div>
</div></footer>
<a class="fab" href="{e(wa(MSG))}" target="_blank" rel="noopener" data-loc="flotante" aria-label="Escribir por WhatsApp">{WA_SVG.replace('wa-ico','')}</a>
<script src="/assets/site.js?v={VER}" defer></script>
</body>
</html>
"""

def faq_html(items):
    return '<div class="faq">' + "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in items) + "</div>"
def faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

def shots_html():
    return '<div class="shots">' + "".join(
        f'<figure>{pic(f, f"Pizza {n} de Coliseo Pizzas", 600, 600)}<figcaption>{e(n)}</figcaption></figure>' for f, n in SHOTS) + "</div>"

def packs_html():
    cols = []
    for n, l, d in PACKS:
        prev = {1: "", 2: "Todo Monarquía, más:", 3: "Todo República, más:"}[l]
        items = "".join(
            f'<li><b>{e(pn)}</b>{" <abbr title=Vegetariana>V</abbr>" if v else ""}<span>{e(i[0].upper() + i[1:])}</span></li>'
            for pn, i, pl, v in PIZZAS if pl == l)
        tag = "<span class=tag>Más elegido</span>" if l == 2 else ""
        cols.append(f'<div class="pk{" top" if l == 2 else ""}">{tag}<h3>{n}</h3><p>{d}</p>'
                    f'<details class="list" open><summary>Ver las {sum(1 for x in PIZZAS if x[2] <= l)} pizzas</summary>'
                    f'{f"<p class=prev>{prev}</p>" if prev else ""}<ul>{items}</ul></details></div>')
    return (f'<div class="packs">{"".join(cols)}</div>'
            f'<p class="note">Todas llevan salsa de tomate y mozzarella. <abbr title="Vegetariana">V</abbr> = vegetariana.</p>'
            f'<div class="center">{wbtn("Cotizar mi pack", MSG, "packs")}</div>')

def quotes_html(qs):
    one = lambda hidden: "".join(
        f'<figure class="q"{" aria-hidden=true" if hidden else ""}><blockquote>“{e(q)}”</blockquote><figcaption>{e(n)}</figcaption></figure>' for q, n in qs)
    return (f'<div class="carousel" aria-label="Mensajes de clientes">'
            f'<div class="track" tabindex="0"><div class="rail">{one(False)}{one(True)}</div></div></div>')

def clients_html():
    names = "".join(f'<li><img src="/img/logos/{f}" alt="{e(n)}" style="height:{h}px" loading="lazy"></li>' for f, n, h in CLIENTS) + '<li class="more">y muchas más</li>'
    pics = "".join(f'<figure>{pic(f, "Coliseo Pizzas en evento: " + c, w, h)}<figcaption>{e(c)}</figcaption></figure>' for f, c, w, h in EVENT_PICS)
    return f"""<section class="band" id="clientes"><div class="wrap">
  <p class="eyebrow">Eventos</p>
  <h2>Empresas que han confiado en nosotros</h2>
  <ul class="clients">{names}</ul>
  <div class="evpics">{pics}</div>
</div></section>
"""

def cta_html(msg=MSG):
    return f"""<section class="band dark cta" id="reserva"><div class="wrap">
  <h2>Reserva tu fecha</h2>
  <p class="lead">Cuéntanos la fecha, la comuna y cuántas personas son. Te mandamos la propuesta por WhatsApp.</p>
  {wbtn("Cotizar por WhatsApp", msg, "cierre")}
  <p class="small">{TEL_TXT} · <a href="{IG}" target="_blank" rel="noopener">@coliseo.pizzas</a></p>
</div></section>
"""

def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8").write(content)

HERO_PIC = pic("e-hero-800", "Equipo de Coliseo Pizzas con su estación de pizzas en un evento de TVN", 1350, 1550, cls="hp", lazy=False, sizes="(max-width: 760px) 100vw, 45vw", srcset=[("e-hero-800", 800), ("e-hero-1350", 1350)])

# ---------- Inicio ----------
home_title = "Carrito de pizzas para eventos en Santiago | Coliseo Pizzas"
home_desc = "Carrito de pizzas a la piedra para matrimonios, eventos de empresa y cumpleaños en Santiago. Pizzas preparadas al momento frente a tus invitados. Cotiza por WhatsApp."
home = head(home_title, home_desc, "/", [faq_ld(FAQ_ALL)]) + nav() + f"""
<section class="hero"><div class="wrap">
  <div class="txt">
    <p class="eyebrow">Carrito de pizzas para eventos · Santiago</p>
    <h1>Pizzas a la piedra, preparadas al momento en tu evento</h1>
    <p class="sub">Llevamos los hornos y el equipo a matrimonios, eventos de empresa y cumpleaños. Tus invitados reciben cada pizza recién salida del horno.</p>
    <div class="ctas">{wbtn("Cotizar por WhatsApp", MSG, "hero")}<a class="btn ghost" href="#menu">Ver packs y menú</a></div>
    <ul class="facts"><li><b>+8</b> años en eventos</li><li><b>+200</b> eventos en 2025 y 2026</li><li><b>+2.500</b> pizzas en 2026</li></ul>
  </div>
  {HERO_PIC}
</div></section>

<section class="band" id="como"><div class="wrap split">
  <div>
    <p class="eyebrow">Cómo funciona</p>
    <h2>Tú disfrutas. Nosotros cocinamos.</h2>
    <ol class="steps">
      <li><b>1</b><div><h3>Nos escribes</h3><p>Fecha, comuna, cuántas personas y qué tipo de evento.</p></div></li>
      <li><b>2</b><div><h3>Eliges tu pack</h3><p>Te recomendamos cuántas pizzas pedir y reservamos la fecha.</p></div></li>
      <li><b>3</b><div><h3>Cocinamos en vivo</h3><p>Llegamos con los hornos, las mesas y los ingredientes, y servimos durante el evento.</p></div></li>
    </ol>
  </div>
  <div class="vid"><video autoplay muted loop playsinline preload="metadata" poster="/media/coliseo-en-vivo.jpg" width="720" height="900" aria-label="Video: así preparamos las pizzas en vivo"><source src="/media/coliseo-en-vivo.mp4" type="video/mp4"></video></div>
</div></section>

<section class="band dark" id="menu"><div class="wrap">
  <p class="eyebrow">Packs y menú</p>
  <h2>Elige tu pack</h2>
  <p class="lead">Cada pack define qué pizzas puedes elegir.</p>
  {shots_html()}
  {packs_html()}
</div></section>

""" + clients_html() + f"""
<section class="band sand"><div class="wrap">
  <p class="eyebrow">Clientes</p>
  <h2>Lo que nos escriben después del evento</h2>
  <p class="lead">Mensajes reales que nos mandan nuestros clientes.</p>
  {quotes_html(QUOTES)}
</div></section>

<section class="band" id="eventos"><div class="wrap">
  <div class="types">
    <a href="/matrimonios/"><h3>Matrimonios</h3><p>El bajón que tus invitados van a recordar.</p><span>Ver más →</span></a>
    <a href="/empresas/"><h3>Eventos de empresa</h3><p>Fiestas de fin de año, aniversarios y jornadas.</p><span>Ver más →</span></a>
    <a href="/cumpleanos/"><h3>Cumpleaños</h3><p>En tu casa, sin cocinar ni lavar.</p><span>Ver más →</span></a>
  </div>
</div></section>

<section class="band sand" id="preguntas"><div class="wrap narrow">
  <h2>Preguntas frecuentes</h2>
  {faq_html(FAQ_ALL)}
</div></section>
""" + cta_html() + foot()
write("index.html", home)

# ---------- Páginas por tipo de evento ----------
EVENTS = {
    "matrimonios": dict(
        name="Matrimonios", img=("servicio2-800", 1400, 981, [("servicio2-800", 800), ("servicio2-1400", 1400)]),
        alt="Garzón de Coliseo Pizzas sirviendo pizza en un matrimonio",
        title="Carrito de pizzas para matrimonios en Santiago | Coliseo Pizzas",
        desc="Carrito de pizzas a la piedra para el bajón de tu matrimonio. Pizzas preparadas al momento en Lo Barnechea, Las Condes, Vitacura, Chicureo y más. Cotiza por WhatsApp.",
        h1="Carrito de pizzas para matrimonios",
        intro="El bajón que tus invitados van a recordar: pizzas a la piedra hechas en el momento, justo cuando la fiesta está en su mejor punto.",
        why=["Cada pizza sale recién hecha, nunca recalentada.", "Nos instalamos en un rincón y trabajamos sin interrumpir la fiesta.", "Puedes sumar garzones que reparten por las mesas."],
        msg="Hola! Quiero cotizar el carrito de pizzas para mi matrimonio. Fecha: , comuna: , invitados: ",
        faq=[0, 4, 3, 5], q=0),
    "empresas": dict(
        name="Eventos de empresa", img=("e-tvnteam", 900, 784, None),
        alt="Equipo de Coliseo Pizzas en un evento de TVN",
        title="Carrito de pizzas para eventos de empresa en Santiago | Coliseo Pizzas",
        desc="Carrito de pizzas a la piedra para fiestas de fin de año, aniversarios y eventos corporativos en Santiago. Pizzas preparadas al momento para tu equipo. Cotiza por WhatsApp.",
        h1="Carrito de pizzas para eventos de empresa",
        intro="Fiestas de fin de año, aniversarios, jornadas de equipo o un after office. El horno en vivo se vuelve el punto de encuentro.",
        why=["Una experiencia, no solo comida: cocinamos frente a tu equipo.", "La cantidad de pizzas se ajusta a cuántas personas son.", "Emitimos boleta a nombre de la empresa."],
        msg="Hola! Quiero cotizar el carrito de pizzas para un evento de empresa. Fecha: , comuna: , personas: ",
        faq=[0, 1, 2, 5], q=1),
    "cumpleanos": dict(
        name="Cumpleaños", img=("p-palta", 600, 600, None), dark=True,
        alt="Pizza a la piedra con tomate, palta y pesto de Coliseo Pizzas",
        title="Carrito de pizzas para cumpleaños en Santiago | Coliseo Pizzas",
        desc="Carrito de pizzas a la piedra para cumpleaños y celebraciones en tu casa. Pizzas preparadas al momento en Lo Barnechea, Las Condes, Vitacura, Chicureo y más. Cotiza por WhatsApp.",
        h1="Carrito de pizzas para cumpleaños",
        intro="Celebra en tu casa sin cocinar ni lavar. Llegamos con los hornos y preparamos pizzas recién hechas para tus invitados mientras tú disfrutas.",
        why=["Nos instalamos en el patio o la terraza.", "Desde la clásica de pepperoni hasta opciones premium y vegetarianas.", "Tú solo eliges el pack; del resto nos encargamos."],
        msg="Hola! Quiero cotizar el carrito de pizzas para un cumpleaños. Fecha: , comuna: , invitados: ",
        faq=[0, 3, 1, 5], q=3),
}
for slug, d in EVENTS.items():
    faq = [FAQ_ALL[i] for i in d["faq"]]
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Inicio", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": d["name"], "item": f"{SITE}/{slug}/"}]}
    service = {"@context": "https://schema.org", "@type": "Service", "name": d["h1"], "serviceType": "Carrito de pizzas para eventos",
               "provider": {"@id": SITE + "/#negocio"}, "areaServed": "Santiago, Chile", "url": f"{SITE}/{slug}/"}
    why = "".join(f"<li>{CHECK}<span>{e(x)}</span></li>" for x in d["why"])
    f, w, h, ss = d["img"]
    img = pic(f, d["alt"], w, h, cls="ph" + (" round" if d.get("dark") else ""), lazy=False, sizes="(max-width: 860px) 100vw, 50vw", srcset=ss)
    page = head(d["title"], d["desc"], f"/{slug}/", [faq_ld(faq), crumbs, service]) + nav() + f"""
<section class="band"><div class="wrap split">
  <div>
    <p class="crumbs"><a href="/">Inicio</a> › {e(d['name'])}</p>
    <h1>{d['h1']}</h1>
    <p class="lead">{d['intro']}</p>
    <ul class="why">{why}</ul>
    <div class="ctas">{wbtn("Cotizar por WhatsApp", d['msg'], "hero-" + slug)}<a class="btn ghost dk" href="/#menu">Ver packs y menú</a></div>
  </div>
  {img}
</div></section>
<section class="band sand"><div class="wrap narrow">
  {quotes_html(QUOTES[d['q']:] + QUOTES[:d['q']])}
</div></section>
<section class="band" id="preguntas"><div class="wrap narrow">
  <h2>Preguntas frecuentes</h2>
  {faq_html(faq)}
</div></section>
""" + cta_html(d["msg"]) + foot()
    write(f"{slug}/index.html", page)

# ---------- 404, sitemap, robots ----------
write("404.html", head("Página no encontrada | Coliseo Pizzas", "La página que buscas no existe.", "/404.html", []).replace('content="index, follow, max-image-preview:large"', 'content="noindex"') + nav() +
      '<section class="band"><div class="wrap narrow center"><h1>No encontramos esta página</h1><p class="lead">Puede que el link haya cambiado.</p><a class="btn" href="/">Ir al inicio</a></div></section>' + foot())
urls = ["/", "/matrimonios/", "/empresas/", "/cumpleanos/"]
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
      "".join(f"  <url><loc>{SITE}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
print("ok")
