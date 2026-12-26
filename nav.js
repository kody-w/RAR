(() => {
  const nav = document.getElementById('rar-nav');
  if (!nav) return;

  const destinations = [
    ['Find', 'index.html'],
    ['Stacks', 'distros.html'],
    ['Decks', 'cards/decks/index.html'],
    ['Install', 'install.html'],
    ['For work', 'discover.html'],
    ['Full store', 'store.html'],
    ['Add yours', 'submit.html'],
    ['For AIs', 'llms.txt'],
  ];
  // The tab wears the same R as the bar.
  if (!document.querySelector('link[rel~="icon"]')) {
    const icon = document.createElement('link');
    icon.rel = 'icon';
    icon.href = 'data:image/svg+xml,' + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="8" fill="#6f8cff"/><text x="16" y="23" font-family="system-ui,sans-serif" font-size="20" font-weight="800" text-anchor="middle" fill="#fff">R</text></svg>');
    document.head.append(icon);
  }
  // On a phone the name is short, so that the page itself comes first.
  const brand = nav.querySelector('.rar-brand');
  if (brand && brand.lastChild.nodeType === Node.TEXT_NODE) {
    const long = document.createElement('span'), short = document.createElement('span');
    long.className = 'rar-long'; long.textContent = brand.lastChild.textContent.trim();
    short.className = 'rar-short'; short.textContent = 'RAR';
    brand.lastChild.replaceWith(long, short);
  }
  const primary = nav.querySelector('.rar-primary');
  const root = nav.dataset.root || '';
  const page = href => new URL(href, location.href).pathname.replace(/\/$/, '/index.html');
  // Four words in the bar. The rest is under More: still there, and no longer the first thing anybody has to read.
  const inBar = 4;
  destinations.forEach(([label, href], i) => {
    const here = page(root + href) === page(location.pathname);
    if (here && href === 'index.html') return;   // the question itself is on this page
    const link = document.createElement('a');
    link.textContent = label;
    link.setAttribute('href', root + href);
    if (here) link.setAttribute('aria-current', 'page');
    const target = i < inBar ? primary : nav.querySelector('.rar-more-content');
    (target || primary).appendChild(link);
  });

  const more = nav.querySelector('.rar-more-content');
  for (const id of ['header-actions', 'user-area', 'refresh']) {
    const control = document.getElementById(id);
    if (control) more.appendChild(control);
  }
  const connection = document.querySelector('.rar-page-header .conn');
  if (connection) more.appendChild(connection);

  // Move the existing cart, keeping its handlers, badge and page-owned state.
  const cart = document.getElementById('cart-toggle');
  if (cart) {
    cart.setAttribute('role', 'button');
    cart.setAttribute('tabindex', '0');
    cart.setAttribute('aria-label', cart.title || 'What you picked');
    cart.addEventListener('keydown', event => {
      if (event.key === 'Enter' || event.key === ' ') {
        event.preventDefault();
        cart.click();
      }
    });
    nav.appendChild(cart);
  }

  // More closes with Escape, and with a press anywhere else.
  const box = nav.querySelector('.rar-more');
  if (box) {
    document.addEventListener('keydown', event => { if (event.key === 'Escape' && box.open) { box.open = false; box.querySelector('summary').focus(); } });
    document.addEventListener('click', event => { if (!box.contains(event.target)) box.open = false; });
  }

  const updateHeight = () => {
    document.documentElement.style.setProperty('--rar-nav-height', `${nav.offsetHeight}px`);
  };
  updateHeight();
  new ResizeObserver(updateHeight).observe(nav);
})();
