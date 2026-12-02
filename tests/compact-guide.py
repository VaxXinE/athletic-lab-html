"""Animation-first UI regression: local synthetic data; no remote browsing."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json
ROOT=Path(__file__).resolve().parents[1]
HTML=(ROOT/'index.html').read_text()
MOCK="()=>{const mem={};Object.defineProperty(window,'localStorage',{value:{getItem:k=>mem[k]??null,setItem:(k,v)=>mem[k]=v}})}"
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH','/usr/bin/chromium'),headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 for width,height in [(320,720),(390,844)]:
  p=b.new_page(viewport={'width':width,'height':height},color_scheme='dark',reduced_motion='reduce');p.set_default_timeout(5000);errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.evaluate(MOCK);p.set_content(HTML)
  def click(s):p.locator(s).first.click()
  def nav(t):
   if not p.locator(f'#nav [data-tab="{t}"]').count():click('[data-act="navMore"]')
   click(f'#nav [data-tab="{t}"]')
  seen=set()
  def inspect_all():
   for el in p.locator('details[data-guide]').all():
    seen.add(el.get_attribute('data-guide'))
    assert el.evaluate('e=>e.children[1].classList.contains("guide337-tabs")&&e.children[2].hasAttribute("data-visual")&&e.children[3].classList.contains("guide337-more")&&!e.children[3].open')
    assert el.locator('.quick34 li').count()==3
  nav('Library')
  for n in range(5):
   inspect_all()
   if n<4:click('[data-act="libNext"]')
  nav('Train');click('[data-stage="0"]');inspect_all()
  el=p.locator('details[data-guide="march"]');el.locator(':scope > summary').click()
  el.evaluate('e=>e.scrollIntoView({block:"start"})')
  assert el.locator('.quick34').is_hidden()
  assert el.locator('[data-frame]').is_visible()
  metrics=el.evaluate('e=>{const top=e.getBoundingClientRect().top,f=e.querySelector("[data-frame]").getBoundingClientRect(),nav=document.querySelector("#nav").getBoundingClientRect();return {offset:Math.round(f.top-top),bottom:Math.round(f.bottom),navTop:Math.round(nav.top),top:Math.round(top)}}')
  assert metrics['offset']<=180 and metrics['bottom']<=metrics['navTop'],metrics
  assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
  if width==390:p.screenshot(path=str(ROOT/'animation-first.png'))
  el.locator('[data-act="play"]').click();assert el.locator('[data-scrub]').input_value()=='100'
  el.locator('[data-mode="map"]').click();assert 'Otot utama' in el.locator('[data-visual]').inner_text()
  el.locator('[data-mode="form"]').click();assert 'Form check' in el.locator('[data-visual]').inner_text()
  el.locator('[data-mode="anim"]').click()
  el.locator('.guide337-more > summary').click();assert el.locator('.quick34').is_visible();assert el.locator('.q34-ref').is_visible()
  el.locator('.guide337-more > summary').click();assert el.locator('.quick34').is_hidden()
  click('[data-stage="2"]');inspect_all();assert len(seen)==70,len(seen)
  click('[data-stage="1"]');p.locator('[data-smart]').check();el=p.locator('details[data-guide="squat"]');el.locator(':scope > summary').click();assert el.locator('[data-frame]').is_visible() and el.locator('.quick34').is_hidden()
  p.locator('[data-k="kg"]').first.fill('5');p.locator('[data-k="a"]').first.fill('12');p.locator('[data-k="rir"]').first.fill('3');click('[data-act="completeSmart"]');click('[data-act="save"]');assert len(json.loads(p.evaluate('localStorage.getItem("athletic-lab-v18-local-1")'))['history'])==1
  assert not errors,errors
  print(width,metrics,'70 guide structure, reveal/collapse, all modes, guided save PASS',flush=True);p.close()
 b.close()
