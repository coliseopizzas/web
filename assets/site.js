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
