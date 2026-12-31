// Opens the RAR card of an agent or a stack on the page it is on: any link with data-card="<its name>".
// The card page itself (cards/) runs in a frame, so what is seen here is the card as it is everywhere. It is asked for only when
// somebody presses. When the list of cards doesn't load, or there is no card of that name, the link goes where it always went.
(() => {
  const root = new URL('../', document.currentScript.src);
  let list = null, box = null;
  const get = name => fetch(new URL('api/v1/' + name, root), { cache: 'no-cache' }).then(r => { if (!r.ok) throw new Error(name + ' ' + r.status); return r.json(); });
  // With a face the card opens on its front. Without one the card page shows the back, which every card has.
  const cards = () => list || (list = Promise.all([get('cards.json'), get('faces.json').catch(() => ({}))])
    .then(([all, faces]) => new Map(all.cards.map(c => [c.name, { ...c, face: (faces.cards || {})[c.name]?.[0] }]))).catch(e => { list = null; throw e; }));

  function show(card) {
    if (!box) {
      const style = document.createElement('style');
      style.textContent = `.rar-card-box{width:min(560px,100vw - 16px);height:min(920px,100dvh - 16px);max-width:none;max-height:none;margin:auto;padding:0;border:1px solid #30363d;border-radius:16px;background:#0d1117;color:#e6edf3;overflow:hidden}
.rar-card-box[open]{display:flex;flex-direction:column}
.rar-card-box::backdrop{background:rgba(0,0,0,.72)}
.rar-card-box div{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:6px 6px 6px 18px;border-bottom:1px solid #30363d}
.rar-card-box a{color:#58a6ff;padding:10px 0}
.rar-card-box button{font:inherit;font-weight:600;min-height:44px;padding:0 16px;color:inherit;background:none;border:0;border-radius:10px;cursor:pointer}
.rar-card-box iframe{flex:1;width:100%;border:0;background:#0d1117}`;
      document.head.append(style);
      box = document.createElement('dialog');
      box.className = 'rar-card-box';
      box.innerHTML = '<div><a target="_blank" rel="noopener">Open on its own page</a><button type="button">Close</button></div>';
      box.querySelector('button').onclick = () => box.close();
      box.onclick = e => { if (e.target === box) box.close(); };          // beside the card
      box.onclose = () => box.querySelector('iframe')?.remove();
      document.body.append(box);
    }
    const url = new URL('cards/index.html#p/' + card.chant.split(' ').join('-') + (card.face ? '/' + card.face : ''), root).href, frame = document.createElement('iframe');
    frame.title = 'The RAR card of ' + card.title;
    frame.src = url;
    box.setAttribute('aria-label', frame.title);
    box.querySelector('a').href = url;
    box.querySelector('iframe')?.remove();
    box.append(frame);
    if (!box.open) box.showModal();
  }

  document.addEventListener('click', e => {
    const link = e.target.closest?.('a[data-card]');
    if (!link || e.defaultPrevented || e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || !window.HTMLDialogElement) return;
    e.preventDefault();
    cards().then(all => { const card = all.get(link.dataset.card); if (!card) throw new Error('no card'); show(card); }).catch(() => { location.href = link.href; });
  });
})();
