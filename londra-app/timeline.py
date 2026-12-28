"""Cronologia zilei: carduri, tragere cu degetul pe mâner, atingere pentru editare."""
import streamlit as st

CSS = r"""
:host{display:block}
.tl{display:flex;flex-direction:column;gap:10px;font-family:"Source Sans Pro","Source Sans 3",system-ui,sans-serif;color:#15171c;padding:2px 0 6px}
.card{position:relative;display:grid;grid-template-columns:64px minmax(0,1fr) 58px;gap:10px;align-items:start;
  background:#fff;border:1px solid #e4e6eb;border-radius:16px;padding:12px 12px 12px 10px;box-shadow:0 1px 2px rgba(16,24,40,.04);
  transition:box-shadow .15s,transform .15s}
.card.edit{grid-template-columns:30px 58px minmax(0,1fr) 54px;padding-left:4px}
.card.eve{background:linear-gradient(180deg,#fff, #fff6f6)}
.card.editable .body,.card.editable .icon{cursor:pointer}
.card.editable:active{transform:scale(.995)}
.handle{display:grid;place-items:center;align-self:stretch;touch-action:none;cursor:grab;color:#9aa0ab;border-radius:10px;margin:-4px 0}
.handle:active{cursor:grabbing;background:#f1f2f5}
.handle svg{fill:currentColor}
.time{font-weight:800;color:#cf2a2e;font-size:15px;line-height:1.25;padding-top:2px;word-break:break-word}
.time.none{color:#b9bec7;font-weight:600}
.title{font-weight:700;font-size:17px;line-height:1.3}
.desc{color:#5d6270;font-size:15px;line-height:1.45;margin-top:3px}
.chips{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}
.chip{font-size:12.5px;font-weight:600;padding:3px 10px;border-radius:999px;text-decoration:none;white-space:nowrap}
.chip.who{background:#e6f3f5;color:#0f6f7c}
.chip.book{background:#fff1d6;color:#7a4b00;white-space:normal}
.chip.place{background:#f3e8ff;color:#5b21b6}
.chip.link{background:#eef0f4;color:#15171c}
.icon{width:54px;height:54px;border-radius:14px;background:#f6f7f9;border:1px solid #eceef2;display:grid;place-items:center}
.icon svg{width:46px;height:46px}
.hint{font-size:13px;color:#8a909c;text-align:center;margin-top:2px}
.ph{border:2px dashed #cf2a2e;border-radius:16px;background:#fff5f5}
.dragging{box-shadow:0 18px 40px rgba(16,24,40,.22);transform:rotate(-.6deg) scale(1.02);opacity:.97;pointer-events:none}
.empty{border:2px dashed #e4e6eb;border-radius:16px;padding:26px;text-align:center;color:#8a909c}
.eve .time::after{content:" \25CF";color:#cf2a2e}
@media (max-width:480px){
  .card{grid-template-columns:52px minmax(0,1fr) 46px;gap:8px}
  .card.edit{grid-template-columns:28px 48px minmax(0,1fr) 44px}
  .icon{width:44px;height:44px;border-radius:12px}.icon svg{width:38px;height:38px}
  .title{font-size:16px}.desc{font-size:14px}.time{font-size:14px}
}
"""

JS = r"""
const GRIP = '<svg viewBox="0 0 24 24" width="22" height="22"><circle cx="9" cy="6" r="1.7"/><circle cx="15" cy="6" r="1.7"/><circle cx="9" cy="12" r="1.7"/><circle cx="15" cy="12" r="1.7"/><circle cx="9" cy="18" r="1.7"/><circle cx="15" cy="18" r="1.7"/></svg>';

function el(tag, cls, text){ const e=document.createElement(tag); if(cls) e.className=cls; if(text!=null) e.textContent=text; return e; }

export default function(component){
  const { data, setTriggerValue, parentElement } = component;
  let root = parentElement.querySelector('.tl');
  if(!root){ root = el('div','tl'); parentElement.appendChild(root); }
  root.replaceChildren();
  const items = (data && data.items) || [];
  const edit = !!(data && data.edit);
  if(!items.length){ root.appendChild(el('div','empty', (data && data.empty) || 'Nimic în program încă.')); return; }

  for(const it of items){
    const card = el('div','card' + (it.evening?' eve':'') + (edit?' edit editable':''));
    card.dataset.id = it.id;
    if(edit){ const h = el('div','handle'); h.innerHTML = GRIP; h.setAttribute('aria-label','Trage ca să muți'); h.title='Trage ca să muți'; card.appendChild(h); }
    card.appendChild(el('div','time' + (it.time?'':' none'), it.time || '—'));
    const body = el('div','body');
    body.appendChild(el('div','title', it.title));
    if(it.desc) body.appendChild(el('div','desc', it.desc));
    const chips = el('div','chips');
    for(const w of (it.who||[])) chips.appendChild(el('span','chip who', w));
    if(it.booking) chips.appendChild(el('span','chip book', 'Rezervare: ' + it.booking));
    if(it.place){ const a = el('a','chip place', (it.place.num? it.place.num + '. ' : '') + it.place.name); a.href = it.place.url; a.target='_blank'; a.rel='noopener'; a.addEventListener('click', e=>e.stopPropagation()); chips.appendChild(a); }
    if(it.link){ const a = el('a','chip link','Link'); a.href = it.link; a.target='_blank'; a.rel='noopener'; a.addEventListener('click', e=>e.stopPropagation()); chips.appendChild(a); }
    if(chips.childNodes.length) body.appendChild(chips);
    card.appendChild(body);
    const ic = el('div','icon'); ic.innerHTML = it.icon || ''; card.appendChild(ic);
    if(edit){ const open = ()=> setTriggerValue('edit', it.id); body.addEventListener('click', open); ic.addEventListener('click', open); }
    root.appendChild(card);
  }
  if(edit){
    root.appendChild(el('div','hint','Trage de mânerul din stânga ca să muți · atinge cardul ca să-l editezi'));
    enableDrag(root, setTriggerValue);
  }
}

function scroller(){
  return document.querySelector('[data-testid="stMain"]') || document.scrollingElement || document.documentElement;
}

function enableDrag(root, setTriggerValue){
  let drag = null, raf = null;
  const before0 = () => [...root.querySelectorAll('.card')].map(c=>c.dataset.id).join('|');
  root.querySelectorAll('.handle').forEach(h=>{
    h.addEventListener('pointerdown', e=>{
      if(e.button !== undefined && e.button !== 0) return;
      e.preventDefault();
      const card = h.closest('.card'); const r = card.getBoundingClientRect();
      const ph = el('div','ph'); ph.style.height = r.height + 'px';
      const start = before0();
      card.after(ph);
      Object.assign(card.style,{position:'fixed',left:r.left+'px',top:r.top+'px',width:r.width+'px',zIndex:9999});
      card.classList.add('dragging');
      drag = {card, ph, offY: e.clientY - r.top, y: e.clientY, start};
      try{ h.setPointerCapture(e.pointerId); }catch(_){}
      if(navigator.vibrate) try{ navigator.vibrate(10); }catch(_){}
      const tick = ()=>{ if(!drag) return; const s = scroller();
        if(drag.y < 90) s.scrollBy(0, -14); else if(drag.y > innerHeight - 90) s.scrollBy(0, 14);
        raf = requestAnimationFrame(tick); };
      raf = requestAnimationFrame(tick);
    });
    h.addEventListener('pointermove', e=>{
      if(!drag) return;
      drag.y = e.clientY;
      drag.card.style.top = (e.clientY - drag.offY) + 'px';
      let target = null;
      for(const o of root.querySelectorAll('.card:not(.dragging)')){
        const r = o.getBoundingClientRect();
        if(e.clientY < r.top + r.height/2){ target = o; break; }
      }
      const hint = root.querySelector('.hint');
      if(target) root.insertBefore(drag.ph, target); else root.insertBefore(drag.ph, hint);
    });
    const end = ()=>{
      if(!drag) return;
      cancelAnimationFrame(raf);
      const {card, ph, start} = drag; drag = null;
      ph.replaceWith(card); card.classList.remove('dragging');
      card.style.position = card.style.left = card.style.top = card.style.width = card.style.zIndex = '';
      const order = [...root.querySelectorAll('.card')].map(c=>c.dataset.id);
      if(order.join('|') !== start) setTriggerValue('order', order);
    };
    h.addEventListener('pointerup', end);
    h.addEventListener('pointercancel', end);
  });
}
"""

_timeline = st.components.v2.component("londra_timeline", css=CSS, js=JS)


def timeline(items, edit, key, empty="Nimic în program încă."):
    """items: listă de dict-uri gata de afișat. Întoarce (order, edit_id)."""
    res = _timeline(
        key=key,
        data={"items": items, "edit": edit, "empty": empty},
        on_order_change=lambda: None,
        on_edit_change=lambda: None,
    )
    return getattr(res, "order", None), getattr(res, "edit", None)
