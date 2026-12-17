// All content and navigation remain available without JavaScript.
(() => {
  const toggle = document.querySelector('.menu-toggle');
  const nav = document.querySelector('#nav');
  function setMenu(open) {
    toggle.setAttribute('aria-expanded', String(open));
    nav.classList.toggle('is-open', open);
  }
  toggle.hidden = false;
  toggle.addEventListener('click', () => setMenu(!nav.classList.contains('is-open')));
  nav.addEventListener('click', event => {
    if (event.target.closest('a')) setMenu(false);
  });
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && nav.classList.contains('is-open')) {
      setMenu(false);
      toggle.focus();
    }
  });
  document.documentElement.classList.add('enhanced');

  const form = document.querySelector('#filters');
  if (!form) return;
  const query = document.querySelector('#q');
  const topic = document.querySelector('#topic');
  const papers = [...document.querySelectorAll('.paper')];
  const sections = [...document.querySelectorAll('.year-group')];
  const status = document.querySelector('#status');
  const normalize = str => str.toLowerCase().replace(/[^a-z0-9]+/g,' ').trim();
  const index = papers.map(p => normalize(p.textContent + ' ' + p.dataset.topic + ' ' + p.id));
  function update(writeUrl = false) {
    const terms = normalize(query.value).split(/\s+/);
    let count = 0;
    papers.forEach((paper, i) => {
      const match = (!topic.value || paper.dataset.topic === topic.value) &&
        terms.every(term => index[i].includes(term));
      paper.hidden = !match;
      if (match) count++;
    });
    sections.forEach(s => {s.hidden = !s.querySelector('.paper:not([hidden])');});
    status.textContent = count ? count + (count === 1 ? ' entry' : ' entries') :
      'No matches. Try a shorter search or clear the filters.';
    if (writeUrl) {
      const url = new URL(location.href);
      url.hash = '';
      for (const field of [query, topic]) {
        if (field.value) url.searchParams.set(field.id, field.value);
        else url.searchParams.delete(field.id);
      }
      if (location.protocol !== 'file:') history.replaceState(null, '', url);
    }
  }
  function restore() {
    const params = new URLSearchParams(location.search);
    query.value = params.get('q') || '';
    topic.value = params.get('topic') || '';
    if (topic.selectedIndex < 0) topic.value = '';
    update();
    const target = document.getElementById(location.hash.substring(1));
    if (target && target.hidden && target.classList.contains('paper')) {
      query.value = topic.value = '';
      update();
    }
  }
  form.hidden = false;
  form.addEventListener('submit', e => {e.preventDefault(); update(true);});
  form.addEventListener('reset', e => {
    e.preventDefault();
    query.value = topic.value = '';
    update(true);
    query.focus();
  });
  query.addEventListener('input', () => update(true));
  topic.addEventListener('change', () => update(true));
  window.addEventListener('pageshow', e => {if (e.persisted && location.protocol !== 'file:') restore();});
  restore();
})();
