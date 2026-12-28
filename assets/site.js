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

// Carrusel de mensajes: se desplaza solo, de forma continua. Se pausa al pasar el mouse o al tocarlo,
// se puede deslizar con el dedo y retoma a los 2,5 s. Sin movimiento si el sistema pide reducir animaciones.
document.querySelectorAll('.carousel').forEach(car => {
  const track = car.querySelector('.track');
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const SPEED = 32; // píxeles por segundo
  let pos = 0, last = null, paused = false, visible = false, resumeT = null;
  const half = () => track.scrollWidth / 2;
  const hold = () => { paused = true; clearTimeout(resumeT); };
  const release = (ms = 2500) => { clearTimeout(resumeT); resumeT = setTimeout(() => { pos = track.scrollLeft; paused = false; }, ms); };
  car.addEventListener('mouseenter', hold); car.addEventListener('mouseleave', () => release(300));
  track.addEventListener('touchstart', hold, { passive: true }); track.addEventListener('touchend', () => release(), { passive: true });
  track.addEventListener('wheel', () => { hold(); release(); }, { passive: true });
  track.addEventListener('focusin', hold); track.addEventListener('focusout', () => release(300));
  track.addEventListener('scroll', () => { if (paused) { if (track.scrollLeft >= half()) track.scrollLeft -= half(); pos = track.scrollLeft; } }, { passive: true });
  new IntersectionObserver(es => es.forEach(en => { visible = en.isIntersecting; }), { threshold: 0.1 }).observe(car);
  const step = t => {
    if (last !== null && visible && !paused) {
      pos += SPEED * Math.min(t - last, 50) / 1000;
      if (pos >= half()) pos -= half();
      track.scrollLeft = pos;
    }
    last = t; requestAnimationFrame(step);
  };
  requestAnimationFrame(step);
});
