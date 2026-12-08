"""Functional and layout tests.
Usage (from the repository root):
    pip install playwright && python -m playwright install chromium
    python tests/test_app.py app/src/main/assets/index.html tests/flows.py

Loads sample data, visits every tab and chip, opens rows/tiles, checks layout at 4 widths, reports JS errors."""
import sys, os, importlib.util
from playwright.sync_api import sync_playwright
LAYOUT_JS = r"""() => {
  const probs = [];
  const de = document.documentElement;
  if (de.scrollWidth > de.clientWidth + 1) probs.push('page wider than screen: ' + de.scrollWidth + ' > ' + de.clientWidth);
  const ov = document.getElementById('ov'), sheetOpen = !ov.hidden;
  const root = sheetOpen ? document.getElementById('sheet') : document.querySelector('.app');
  if (sheetOpen) {
    const bg = getComputedStyle(root).backgroundColor;
    if (!/^rgb\(/.test(bg)) probs.push('sheet background not solid: ' + bg);
    const r = root.getBoundingClientRect();
    if (r.top < 0) probs.push('sheet taller than screen top');
  }
  const vis = el => { const s = getComputedStyle(el); if (s.display === 'none' || s.visibility === 'hidden' || +s.opacity === 0) return false; const r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
  // boxes: each text line (range rects) + each form control
  const boxes = [];
  const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
  let n;
  while ((n = walker.nextNode())) {
    if (!n.nodeValue.trim()) continue;
    const el = n.parentElement; if (!el || !vis(el) || el.closest('option,datalist,script,style')) continue;
    const rg = document.createRange(); rg.selectNodeContents(n);
    for (const r of rg.getClientRects()) if (r.width > 1 && r.height > 1) boxes.push({el, r, what: '"' + n.nodeValue.trim().slice(0, 28) + '"'});
  }
  root.querySelectorAll('input:not([type=hidden]),select,textarea,svg').forEach(el => { if (vis(el)) boxes.push({el, r: el.getBoundingClientRect(), what: '<' + el.tagName.toLowerCase() + (el.id ? '#' + el.id : '') + '>'}); });
  for (let i = 0; i < boxes.length; i++) for (let j = i + 1; j < boxes.length; j++) {
    const a = boxes[i], b = boxes[j];
    if (a.el === b.el || a.el.contains(b.el) || b.el.contains(a.el)) continue;
    const w = Math.min(a.r.right, b.r.right) - Math.max(a.r.left, b.r.left);
    const h = Math.min(a.r.bottom, b.r.bottom) - Math.max(a.r.top, b.r.top);
    if (w > 1.5 && h > 1.5) probs.push('overlap ' + a.what + ' x ' + b.what);
  }
  // spilled content: element wider than its box (ignores scrollable containers)
  root.querySelectorAll('*').forEach(el => {
    if (!vis(el) || el.tagName === 'svg' || el.closest('svg') || /^(INPUT|TEXTAREA|SELECT)$/.test(el.tagName)) return;
    const s = getComputedStyle(el);
    if (/(auto|scroll|hidden)/.test(s.overflowX)) return;
    if (el.scrollWidth > el.clientWidth + 1 && el.clientWidth > 0) probs.push('spills: <' + el.tagName.toLowerCase() + ' class=' + el.className + '> ' + (el.textContent || '').trim().slice(0, 30) + ' (' + el.scrollWidth + '>' + el.clientWidth + ')');
    const r = el.getBoundingClientRect();
    if (r.right > innerWidth + 1 && s.position !== 'fixed') probs.push('off right edge: <' + el.tagName.toLowerCase() + ' class=' + el.className + '> ' + (el.textContent || '').trim().slice(0, 30));
  });
  // bottom nav must not hide the end of the page
  if (!sheetOpen) {
    const nav = document.querySelector('nav').getBoundingClientRect();
    window.scrollTo(0, de.scrollHeight);
    const items = [...document.querySelectorAll('main *')].filter(vis);
    const last = items.reduce((m, el) => Math.max(m, el.getBoundingClientRect().bottom), 0);
    const cb=document.getElementById('bar'); const top=(cb&&!cb.hidden)?cb.firstElementChild.getBoundingClientRect().top:document.querySelector('nav').getBoundingClientRect().top;
    if (last > top + 1) probs.push('content hidden behind bottom bar: ' + Math.round(last) + ' > ' + Math.round(top));
    window.scrollTo(0, 0);
  }
  return [...new Set(probs)];
}"""

PAGE='file://'+os.path.abspath(sys.argv[1])
SHOTS=sys.argv[3] if len(sys.argv)>3 else None
errors=[];layout={}
def chk(pg,name,w):
    pg.wait_for_timeout(80)
    for p in pg.evaluate(LAYOUT_JS): layout.setdefault(p,set()).add('%s@%d'%(name,w))
def close(pg):
    if pg.is_visible('#ov'): pg.click('#sheet [data-a=close]'); pg.wait_for_timeout(50)
with sync_playwright() as p:
    b=p.chromium.launch()
    for w in (320,360,412,600):
        ctx=b.new_context(viewport={'width':w,'height':760},device_scale_factor=1)
        pg=ctx.new_page(); pg.set_default_timeout(5000); pg.on('pageerror',lambda e: errors.append(str(e)))
        pg.goto(PAGE); pg.evaluate('localStorage.clear()'); pg.reload(); pg.wait_for_timeout(150)
        chk(pg,'empty',w)
        tabs=pg.eval_on_selector_all('nav button','e=>e.map(x=>x.dataset.t)')
        for t in tabs: pg.click('nav button[data-t=%s]'%t); chk(pg,'empty-'+t,w)
        pg.click('#gear'); chk(pg,'settings',w); pg.click('[data-a=sampleAsk]'); pg.click('[data-a=doSample]'); pg.wait_for_timeout(150)
        for t in tabs:
            pg.click('nav button[data-t=%s]'%t); chk(pg,t,w)
            nchip=pg.locator('main .chip').count()
            for i in range(min(nchip,12)):
                c=pg.locator('main .chip').nth(i)
                if not c.is_visible(): continue
                lab=c.inner_text(); c.click(); chk(pg,t+':'+lab,w)
                if pg.is_visible('#ov'): chk(pg,t+':'+lab+':sheet',w); close(pg)
            for sel in ('main .row','main .tile','main .stat','main .hist button.w'):
                n=pg.locator(sel).count()
                for i in range(min(n,2)):
                    el=pg.locator(sel).nth(i)
                    if not el.is_visible(): continue
                    el.click(); pg.wait_for_timeout(80)
                    if pg.is_visible('#ov'):
                        chk(pg,t+':'+sel+':sheet',w)
                        # open buttons inside sheet once
                        for bsel in ('#sheet .g2 .btn','#sheet .g3 .btn'):
                            nb=pg.locator(bsel).count()
                            for j in range(nb):
                                bb=pg.locator(bsel).nth(j)
                                act=bb.get_attribute('data-a')
                                if bb.is_visible() and bb.is_enabled() and act not in (None,'close') and 'Ask' not in act:
                                    bb.click(); pg.wait_for_timeout(60); chk(pg,t+':'+sel+':sheet:'+act,w)
                                    break
                            break
                        close(pg)
                    else:
                        chk(pg,t+':'+sel,w)
                    if pg.eval_on_selector('nav button[aria-current=page]','e=>e&&e.dataset.t') != t:
                        pg.click('nav button[data-t=%s]'%t)
        if len(sys.argv)>2 and sys.argv[2]!='-' and w==360:
            spec=importlib.util.spec_from_file_location('flows',sys.argv[2]);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
            m.run(pg,lambda n: chk(pg,n,w))
        if SHOTS and w==360: pass
        ctx.close()
    b.close()
print('JS errors:',len(errors)); [print('  ',e) for e in list(dict.fromkeys(errors))[:15]]
print('Layout problems:',len(layout))
for k,v in list(layout.items())[:40]: print('  ',k,'|',', '.join(sorted(v))[:160])
