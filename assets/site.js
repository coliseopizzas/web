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

// Carrusel de mensajes: avanza solo, de forma continua. Se puede arrastrar o deslizar; retoma a los 2,5 s.
document.querySelectorAll('.carousel').forEach(car => {
  const track = car.querySelector('.track'), rail = car.querySelector('.rail');
  const SPEED = 30; // píxeles por segundo
  let pos = 0, last = null, hover = false, drag = null, resumeAt = 0, visible = true;
  const half = () => rail.scrollWidth / 2;
  const wrap = () => { const h = half(); if (h > 0) { pos = ((pos % h) + h) % h; } };
  const paint = () => { rail.style.transform = `translate3d(${-pos}px,0,0)`; };
  track.addEventListener('pointerdown', e => { drag = { x: e.clientX, p: pos, id: e.pointerId }; track.classList.add('drag'); });
  window.addEventListener('pointermove', e => { if (!drag || e.pointerId !== drag.id) return; pos = drag.p - (e.clientX - drag.x); wrap(); paint(); });
  const end = () => { if (!drag) return; drag = null; track.classList.remove('drag'); resumeAt = performance.now() + 2500; };
  window.addEventListener('pointerup', end); window.addEventListener('pointercancel', end);
  track.addEventListener('keydown', e => { if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') { pos += e.key === 'ArrowRight' ? 360 : -360; wrap(); paint(); resumeAt = performance.now() + 4000; } });
  if ('IntersectionObserver' in window) new IntersectionObserver(es => es.forEach(en => { visible = en.isIntersecting; })).observe(car);
  const step = t => {
    if (last !== null && visible && !hover && !drag && t > resumeAt) { pos += SPEED * Math.min(t - last, 50) / 1000; wrap(); paint(); }
    last = t; requestAnimationFrame(step);
  };
  requestAnimationFrame(step);
});
