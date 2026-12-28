{
  // Cierra el menú móvil al elegir una opción
  const menu = document.querySelector('.nav details');
  if (menu) menu.addEventListener('click', e => { if (e.target.closest('a')) menu.removeAttribute('open'); });

  // Registra los clics a WhatsApp e Instagram (para Google Ads / Analytics vía Tag Manager)
  window.dataLayer = window.dataLayer || [];
  document.addEventListener('click', e => {
    const a = e.target.closest('a[href]');
    if (!a) return;
    const h = a.getAttribute('href');
    if (h.includes('wa.me/')) window.dataLayer.push({ event: 'whatsapp_click', ubicacion: a.dataset.loc || 'otro', pagina: location.pathname });
    else if (h.includes('instagram.com')) window.dataLayer.push({ event: 'instagram_click', pagina: location.pathname });
  });
}

// En celular, las listas de pizzas de cada pack parten cerradas
if (window.matchMedia('(max-width:760px)').matches) document.querySelectorAll('.pk details').forEach(d => d.removeAttribute('open'));

// Carrusel de mensajes: avanza solo cada 6,5 s; se detiene al tocarlo, al pasar el mouse o con el teclado
document.querySelectorAll('.carousel').forEach(car => {
  const track = car.querySelector('.track'), slides = [...track.children], dots = [...car.querySelectorAll('.dots button')];
  let i = 0, timer = null, stopped = false;
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const go = n => { i = (n + slides.length) % slides.length; track.scrollTo({ left: slides[i].offsetLeft - track.offsetLeft, behavior: reduce ? 'auto' : 'smooth' }); };
  const mark = () => {
    const x = track.scrollLeft; let best = 0;
    slides.forEach((s, k) => { if (Math.abs(s.offsetLeft - track.offsetLeft - x) < Math.abs(slides[best].offsetLeft - track.offsetLeft - x)) best = k; });
    i = best; dots.forEach((d, k) => d.setAttribute('aria-current', k === best ? 'true' : 'false'));
  };
  const lastStart = () => { const max = track.scrollWidth - track.clientWidth; return slides.findIndex(s => s.offsetLeft - track.offsetLeft >= max - 4); };
  const next = () => { const end = lastStart(); go(end >= 0 && i >= end ? 0 : i + 1); };
  const start = () => { if (!stopped && !reduce && !timer) timer = setInterval(next, 6500); };
  const pause = () => { clearInterval(timer); timer = null; };
  const stop = () => { stopped = true; pause(); };
  track.addEventListener('scroll', () => { clearTimeout(track._t); track._t = setTimeout(mark, 80); }, { passive: true });
  ['touchstart', 'pointerdown', 'keydown'].forEach(ev => track.addEventListener(ev, stop, { passive: true }));
  track.addEventListener('wheel', ev => { if (Math.abs(ev.deltaX) > Math.abs(ev.deltaY)) stop(); }, { passive: true });
  car.addEventListener('mouseenter', pause); car.addEventListener('mouseleave', start);
  car.addEventListener('focusin', pause);
  dots.forEach((d, k) => d.addEventListener('click', () => { stop(); go(k); }));
  new IntersectionObserver(es => es.forEach(en => en.isIntersecting ? start() : pause()), { threshold: 0.3 }).observe(car);
  mark();
});
