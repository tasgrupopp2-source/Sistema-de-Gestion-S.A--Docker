(()=>{
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let started = false;

  function start() {
    if (started) return;
    started = true;

    const duration = reduce ? 250 : 3600;
    const t0 = performance.now();
    const bar = document.getElementById('splash-progress');
    const number = document.getElementById('splash-number');

    function tick(now) {
      const p = Math.max(0, Math.min(1, (now - t0) / duration));
      bar.style.transform = 'scaleX(' + p + ')';
      number.textContent = Math.round(p * 100) + '%';
      if (p < 1) {
        requestAnimationFrame(tick);
      } else {
        setTimeout(() => {
          document.getElementById('splash').classList.add('exit');
          setTimeout(() => { window.location.href = window.SPLASH_NEXT || '/cuentas/ingresar/'; }, 750);
        }, 400);
      }
    }

    requestAnimationFrame(tick);
  }

  const art = document.querySelector('.scenic img');
  if (art && art.complete) start();
  else if (art) {
    art.addEventListener('load', start, { once: true });
    art.addEventListener('error', start, { once: true });
    setTimeout(start, 1000);
  } else {
    start();
  }
})();
