(() => {
  const year = document.getElementById('year');
  if (year) year.textContent = new Date().getFullYear();

  const toggle = document.getElementById('theme-toggle');
  let saved;
  try { saved = localStorage.getItem('theme'); } catch { /* Storage is optional. */ }
  const preference = window.matchMedia('(prefers-color-scheme: dark)');
  function applyTheme(theme) {
    const light = theme === 'light';
    document.body.classList.toggle('light', light);
    if (toggle) {
      toggle.textContent = light ? 'Dark mode' : 'Light mode';
      toggle.setAttribute('aria-label', light ? 'Switch to dark mode' : 'Switch to light mode');
    }
    document.querySelector('meta[name="theme-color"]')?.setAttribute('content', light ? '#c3b091' : '#181818');
  }
  applyTheme(saved === 'light' || saved === 'dark' ? saved : 'light');
  if (toggle) {
    toggle.hidden = false;
    toggle.addEventListener('click', () => {
      saved = document.body.classList.contains('light') ? 'dark' : 'light';
      applyTheme(saved);
      try { localStorage.setItem('theme', saved); } catch { /* The theme still works without storage. */ }
    });
  }
  preference.addEventListener('change', () => {
    if (saved !== 'light' && saved !== 'dark') applyTheme(preference.matches ? 'dark' : 'light');
  });

  const tools = document.getElementById('project-tools');
  if (tools) {
    const entries = [...document.querySelectorAll('.project-entry')];
    const search = document.getElementById('project-search');
    const filters = [...document.querySelectorAll('[data-filter]')];
    const count = document.getElementById('project-count');
    const empty = document.getElementById('empty-projects');
    const searchable = new Map(entries.map(entry => [entry, entry.textContent.toLocaleLowerCase()]));
    let category = 'All projects';
    function update() {
      const terms = search.value.trim().toLocaleLowerCase().split(/\s+/).filter(Boolean);
      let shown = 0;
      entries.forEach(entry => {
        const match = (category === 'All projects' || entry.dataset.category === category)
          && terms.every(term => searchable.get(entry).includes(term));
        entry.hidden = !match;
        if (match) shown++;
      });
      filters.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.filter === category)));
      count.textContent = `${shown} of ${entries.length} projects`;
      empty.hidden = shown !== 0;
    }
    filters.forEach(button => button.addEventListener('click', () => { category = button.dataset.filter; update(); }));
    search.addEventListener('input', update);
    document.getElementById('reset-filters').addEventListener('click', () => {
      category = 'All projects'; search.value = ''; update(); search.focus();
    });
    function revealHash() {
      const id = location.hash.slice(1);
      const target = entries.find(entry => entry.id === id);
      if (!target) return;
      category = 'All projects'; search.value = ''; update();
      target.scrollIntoView({ behavior: 'instant', block: 'start' });
    }
    tools.hidden = false;
    update();
    if (location.hash) requestAnimationFrame(revealHash);
    window.addEventListener('hashchange', revealHash);
  }
})();

// Preserve the helper used by separately hosted model demos.
window.safeFetch = async function (input, init) {
  const response = await fetch(input, init);
  if (!(response.headers.get('content-type') || '').includes('application/json')) {
    throw new Error(`Expected a JSON response (${response.status}).`);
  }
  const data = await response.json();
  if (!response.ok) throw new Error(data?.error || `Request failed (${response.status}).`);
  return data;
};



