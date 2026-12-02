(()=>{
  const scenes = [...document.querySelectorAll('.scene')];
  const dots = [...document.querySelectorAll('.dot')];
  const pass = document.getElementById('pass');
  const toggle = document.getElementById('toggle');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let current = 0, timer;

  function go(i) {
    scenes[current].classList.remove('active');
    dots[current].classList.remove('active');
    current = i;
    scenes[current].classList.add('active');
    dots[current].classList.add('active');
  }

  function next() {
    go((current + 1) % scenes.length);
    timer = setTimeout(next, 5000);
  }

  dots.forEach((d, i) => d.addEventListener('click', () => {
    clearTimeout(timer);
    go(i);
    timer = setTimeout(next, 5000);
  }));

  if (!reduce && scenes.length > 1) {
    timer = setTimeout(next, 5000);
  }

  toggle.addEventListener('click', () => {
    const show = pass.type === 'password';
    pass.type = show ? 'text' : 'password';
    toggle.setAttribute('aria-label', show ? 'Ocultar contraseña' : 'Mostrar contraseña');
    document.getElementById('eye-line').setAttribute('visibility', show ? 'visible' : 'hidden');
  });

  document.getElementById('access').addEventListener('submit', e => {
    e.preventDefault();
    const alert = document.getElementById('alert');
    if (alert) {
      alert.hidden = false;
      alert.querySelector('p').textContent = 'Interfaz de demostración. La autenticación aún no está conectada.';
    }
  });
})();
