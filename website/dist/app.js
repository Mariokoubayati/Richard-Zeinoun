const toggle = document.querySelector('.nav-toggle');
const mobileNav = document.querySelector('#mobile-nav');
toggle?.addEventListener('click', () => {
  const open = toggle.getAttribute('aria-expanded') !== 'true';
  toggle.setAttribute('aria-expanded', String(open));
  mobileNav.hidden = !open;
});
document.addEventListener('keydown', e => {
  if (e.key === 'Escape' && toggle) {
    mobileNav.hidden = true;
    toggle.setAttribute('aria-expanded', 'false');
  }
});

const search = document.querySelector('#menu-search');
if (search) {
  const arabic = document.documentElement.lang === 'ar';
  const filters = [...document.querySelectorAll('.filter')];
  const groups = [...document.querySelectorAll('.menu-group')];
  const normalize = text => text.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f\u064B-\u065F\u0670ـ]/g, '').replace(/[أإآ]/g,'ا');
  let active = new URLSearchParams(location.search).get('category') || 'all';
  if (!filters.some(button => button.dataset.category === active)) active = 'all';
  function update() {
    const query = normalize(search.value.trim());
    let count = 0;
    groups.forEach(group => {
      let visible = 0;
      group.querySelectorAll('.menu-item').forEach(item => {
        const show = (active === 'all' || active === group.dataset.group) && normalize(item.dataset.search).includes(query);
        item.hidden = !show;
        if (show) visible++;
      });
      group.hidden = visible === 0;
      const photoStrip = group.querySelector('.menu-photo-strip');
      if (photoStrip) {
        const photos = [...photoStrip.children];
        photos.forEach(photo => { photo.hidden = !normalize(photo.dataset.search).includes(query); });
        photoStrip.hidden = photos.every(photo => photo.hidden);
      }
      count += visible;
    });
    filters.forEach(button => {
      const chosen = button.dataset.category === active;
      button.classList.toggle('active', chosen);
      button.setAttribute('aria-pressed', String(chosen));
    });
    document.querySelector('#no-results').hidden = count !== 0;
    document.querySelector('#results-status').textContent = arabic ? `${count} صنف متوفّر في نتائج البحث` : `${count} menu items found`;
  }
  search.addEventListener('input', update);
  filters.forEach(button => button.addEventListener('click', () => {
    active = button.dataset.category;
    const url = new URL(location.href);
    if (active === 'all') url.searchParams.delete('category');
    else url.searchParams.set('category', active);
    history.replaceState(null, '', url);
    update();
  }));
  document.querySelector('#reset-menu').addEventListener('click', () => {
    active = 'all'; search.value = '';
    history.replaceState(null, '', location.pathname);
    update(); search.focus();
  });
  update();
  const dialog = document.querySelector('#menu-dialog');
  document.querySelector('#open-menu').addEventListener('click', () => dialog.showModal());
  document.querySelector('#close-menu').addEventListener('click', () => dialog.close());
  dialog.addEventListener('click', e => { if (e.target === dialog) dialog.close(); });
}

// Keep the kitchen films user-controlled, and stop decoding them off screen.
const kitchenVideos = [...document.querySelectorAll('.kitchen-film video')];
document.querySelectorAll('[data-film-toggle]').forEach(button => {
  const video = document.getElementById(button.dataset.filmToggle);
  const updateLabel = () => {
    button.textContent = video.paused ? button.dataset.playLabel : button.dataset.pauseLabel;
    button.setAttribute('aria-label', `${button.textContent}: ${button.closest('figure').querySelector('h3').textContent}`);
  };
  button.addEventListener('click', () => {
    if (video.paused) {
      kitchenVideos.forEach(other => { if (other !== video) other.pause(); });
      video.play().catch(updateLabel);
    }
    else video.pause();
  });
  video.addEventListener('play', () => {
    kitchenVideos.forEach(other => { if (other !== video) other.pause(); });
    updateLabel();
  });
  video.addEventListener('pause', updateLabel);
  updateLabel();
});
if ('IntersectionObserver' in window && kitchenVideos.length) {
  const visibility = new IntersectionObserver(entries => {
    entries.forEach(entry => { if (!entry.isIntersecting) entry.target.pause(); });
  });
  kitchenVideos.forEach(video => visibility.observe(video));
}
document.addEventListener('visibilitychange', () => {
  if (document.hidden) kitchenVideos.forEach(video => video.pause());
});
