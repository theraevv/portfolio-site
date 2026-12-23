(() => {
  const year = document.getElementById('year');
  if (year) year.textContent = new Date().getFullYear();
  const themeToggle = document.getElementById('theme-toggle');
  let theme = 'dark';
  try { const stored = localStorage.getItem('raev-portfolio-theme'); if (stored === 'light' || stored === 'dark') theme = stored; } catch { /* Storage is optional. */ }
  function applyTheme() {
    document.documentElement.dataset.theme = theme;
    document.querySelector('meta[name="theme-color"]')?.setAttribute('content', theme === 'dark' ? '#0c0c0c' : '#f2ece6');
    if (themeToggle) {
      themeToggle.textContent = theme === 'dark' ? 'Light theme' : 'Dark theme';
    }
  }
  applyTheme();
  if (themeToggle) {
    themeToggle.hidden = false;
    themeToggle.addEventListener('click', () => {
      theme = theme === 'dark' ? 'light' : 'dark'; applyTheme();
      try { localStorage.setItem('raev-portfolio-theme', theme); } catch { /* Theme works in memory without storage. */ }
    });
  }
  const contactSection = document.getElementById('contact');
  function scrollToContact() {
    if (!contactSection) return;
    contactSection.focus({ preventScroll: true });
    contactSection.scrollIntoView({
      behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth',
      block: 'start'
    });
  }
  document.querySelectorAll('[data-contact-link]').forEach(link => {
    link.addEventListener('click', event => {
      if (event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      const destination = new URL(link.href);
      if (destination.origin !== location.origin) return;
      event.preventDefault();
      if (destination.pathname === location.pathname && contactSection) {
        if (location.hash !== '#contact') history.pushState(null, '', destination.href);
        scrollToContact();
      } else {
        // Load About at the top so the contact scroll remains visible across pages.
        destination.hash = '';
        destination.searchParams.set('contact', '1');
        location.assign(destination.href);
      }
    });
  });
  const contactArrival = new URL(location.href);
  if (contactSection && contactArrival.searchParams.get('contact') === '1') {
    contactArrival.searchParams.delete('contact');
    contactArrival.hash = 'contact';
    history.replaceState(null, '', contactArrival.href);
    const arrive = () => document.fonts.ready.then(() => {
      requestAnimationFrame(() => requestAnimationFrame(scrollToContact));
    });
    if (document.readyState === 'complete') arrive();
    else window.addEventListener('load', arrive, { once: true });
  }
  const preview = document.getElementById('touchline-preview');
  if (preview) {
    const group = document.querySelector('.capture-controls');
    const choices = [...group.querySelectorAll('[data-preview]')];
    const caption = document.getElementById('touchline-caption');
    const views = {
      overview: { src: './assets/touchline.jpg', alt: 'Touchline application overview with competition navigation and football analysis introduction.', caption: 'Overview captured from the live application. Open the project to explore it.' },
      analysis: { src: './assets/touchline-analysis.jpg', alt: 'Touchline team analysis screen with recent form, goals, and scoring charts.', caption: 'Team analysis captured from the live application. The screenshot reflects that selected team and data snapshot.' }
    };
    choices.forEach(button => button.addEventListener('click', () => {
      const view = views[button.dataset.preview];
      if (!view) return;
      preview.src = view.src; preview.alt = view.alt; caption.textContent = view.caption;
      choices.forEach(choice => choice.setAttribute('aria-pressed', String(choice === button)));
    }));
    group.hidden = false;
  }
  const tools = document.getElementById('project-tools');
  if (!tools) return;
  const entries = [...document.querySelectorAll('.project-entry')];
  const search = document.getElementById('project-search');
  const filters = [...document.querySelectorAll('[data-filter]')];
  const count = document.getElementById('project-count');
  const empty = document.getElementById('empty-projects');
  const text = new Map(entries.map(entry => [entry, entry.textContent.toLocaleLowerCase()]));
  let category = 'All projects';
  function update() {
    const terms = search.value.trim().toLocaleLowerCase().split(/\s+/).filter(Boolean);
    let shown = 0;
    entries.forEach(entry => {
      const match = (category === 'All projects' || entry.dataset.category === category) && terms.every(term => text.get(entry).includes(term));
      entry.hidden = !match; if (match) shown++;
    });
    filters.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.filter === category)));
    count.textContent = `${shown} of ${entries.length} projects`;
    empty.hidden = shown !== 0;
  }
  filters.forEach(button => button.addEventListener('click', () => { category = button.dataset.filter; update(); }));
  search.addEventListener('input', update);
  document.getElementById('reset-filters').addEventListener('click', () => { category = 'All projects'; search.value = ''; update(); search.focus(); });
  function revealHash() {
    const target = entries.find(entry => entry.id === location.hash.slice(1));
    if (!target) return;
    category = 'All projects'; search.value = ''; update(); target.scrollIntoView({ behavior:'instant', block:'start' });
  }
  tools.hidden = false; update();
  if (location.hash) requestAnimationFrame(revealHash);
  window.addEventListener('hashchange', revealHash);
})();

window.safeFetch = async function (input, init) {
  const response = await fetch(input, init);
  if (!(response.headers.get('content-type') || '').includes('application/json')) throw new Error(`Expected a JSON response (${response.status}).`);
  const data = await response.json();
  if (!response.ok) throw new Error(data?.error || `Request failed (${response.status}).`);
  return data;
};

