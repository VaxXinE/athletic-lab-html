"""Chromium set_content tests with synthetic data and mocked localStorage.
Run from repository root: python3 tests/hardening-browser.py
Requires Python Playwright and Chromium (CHROMIUM_PATH optional).
Not a real-origin browser/storage acceptance test.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
import base64, hashlib, json, os, re, copy, time
ROOT=Path(__file__).resolve().parent.parent
HTML=(ROOT/'index.html').read_text(); KEY='athletic-lab-v18-local-1'
MOCK="""()=>{const mem={};Object.defineProperty(window,'localStorage',{value:{getItem:k=>mem[k]??null,setItem:(k,v)=>{if(window.failWrite)throw Error('synthetic quota');mem[k]=v}}})}"""
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH','/usr/bin/chromium'),headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);errors=[]
 def openpage(html=HTML,raw=None):
  p=b.new_page(viewport={'width':320,'height':844},reduced_motion='reduce');p.set_default_timeout(4000);p.on('pageerror',lambda e:errors.append(str(e)));p.evaluate(MOCK)
  if raw:p.evaluate('(x)=>localStorage.setItem(x.k,x.v)',{'k':KEY,'v':raw})
  p.set_content(html);return p
 p=openpage()
 def click(s):p.locator(s).first.click()
 def nav(t):
  a=p.locator(f'#nav [data-tab="{t}"]');
  if not a.count():click('[data-act="navMore"]')
  a.click()
 def data():return json.loads(p.evaluate('(k)=>localStorage.getItem(k)',KEY))
 assert '3.3.7' in p.locator('.hero').inner_text()
 nav('Train');click('[data-stage="1"]');p.locator('[data-smart]').check();
 # Imported/custom target must be inert in Guided mode.
 raw=data();raw['drafts']['1-0']['items'][0]['t']='<img src=x id=target-injection>'
 p.close();p=openpage(raw=json.dumps(raw));nav('Train');click('[data-stage="1"]');p.locator('[data-smart]').check();assert not p.locator('#target-injection').count();assert '<img src=x id=target-injection>' in p.locator('#view').inner_text();print('custom target escaped in guided mode')
 # Reduced motion avoids a requestAnimationFrame loop; slider remains accessible.
 p.locator('details[data-guide]').first.locator(':scope > summary').click();click('[data-act="play"]');assert p.locator('[data-scrub]').first.input_value()=='100';assert 'Reduced motion' in p.locator('#status').inner_text();click('[data-mode="form"]');assert p.locator('[data-mode="form"]').first.get_attribute('aria-pressed')=='true';assert 'Form check · self-review' in p.locator('#view').inner_text();print('reduced motion, form review and pressed state')
 # Timer near upper limit, input and failure status.
 p.locator('[data-k="kg"]').first.fill('5');p.locator('[data-k="a"]').first.fill('12');p.locator('[data-k="rir"]').first.fill('3');click('[data-act="completeSmart"]');p.evaluate('window.failWrite=true');click('[data-act="save"]');assert 'hanya di memori' in p.locator('#status').inner_text();assert not data()['history'];p.evaluate('window.failWrite=false');click('[data-act="save"]');assert len(data()['history'])==1;print('quota failure does not falsely report persisted snapshot; retry')
 nav('History');click('[data-act="checkpoint33"]');p.wait_for_function('document.querySelector("#status").textContent.includes("Operasi lokal gagal")');assert 'IndexedDB' in p.locator('#status').inner_text();print('checkpoint fails closed on insecure context')
 for t in ['Today','Train','Coach','Analytics','History','Routine','Equipment','Library','Recovery','Calendar','Sports','Profile','Program','Conditioning']:
  nav(t);assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),t
  assert p.evaluate('Array.from(document.querySelectorAll("#al18 input,#al18 select,#al18 textarea")).every(e=>e.type==="hidden"||e.getAttribute("aria-label")||e.labels?.length)'),t
 print('14 modules, 320px viewport and programmatic field labels')
 p.evaluate('(k)=>{localStorage.setItem(k,"external");window.dispatchEvent(new StorageEvent("storage",{key:k,newValue:"external"}))}',KEY);assert 'Konflik' in p.locator('#storage').inner_text();nav('Today');assert p.evaluate('(k)=>localStorage.getItem(k)',KEY)=='external';print('storage event blocks conflicting writes')
 # Timer cap tested on a fresh synthetic session near 60 minutes.
 p.close();p=openpage();raw=data();s=raw['drafts']['1-0'];now=int(time.time()*1000);raw['extra']['context'].update(stage=1,smart=True);raw['extra']['runs'][s['id']]={'started':now-1000,'ended':0,'deadline':now+3599000,'left':3599,'base':90,'label':'Synthetic rest'}
 p.close();p=openpage(raw=json.dumps(raw));nav('Train');click('[data-act="plus"]');assert data()['extra']['runs'][s['id']]['left']<=3600;assert data()['extra']['runs'][s['id']]['deadline']<=int(time.time()*1000)+3600000;print('running timer capped at 60 minutes')
 # Bounded performance smoke: maximum 500 distinct synthetic history snapshots.
 p.close();p=openpage();raw=data();sample=raw['drafts']['1-0'];raw['history']=[dict(copy.deepcopy(sample),id='synthetic-'+str(i)) for i in range(500)];p.close();start=time.perf_counter();p=openpage(raw=json.dumps(raw));assert len(data()['history'])==500;startup=round((time.perf_counter()-start)*1000);nav('Analytics');assert p.evaluate('document.documentElement.scrollWidth<=innerWidth');print('500-snapshot startup and analytics render pass; synthetic wall clock startup ms:',startup)
 # Inspect data from a separately instrumented synthetic copy, recalculate its CSP.
 patch=HTML.replace('render();restoreRunTimer();})();','window.__testVisuals=mainIds.map(id=>({id,a:G[id].a,b:G[id].b,form:!G[id].formTextOnly,tech:G[id].tech,error:G[id].error,fix:G[id].fix}));render();restoreRunTimer();})();')
 script=patch.split('<script>',1)[1].split('</script>',1)[0];patch=re.sub(r"script-src 'sha256-[A-Za-z0-9+/=]+'", "script-src 'sha256-"+base64.b64encode(hashlib.sha256(script.encode()).digest()).decode()+"'",patch)
 p.close();p=openpage(patch);g=p.evaluate('window.__testVisuals');assert len(g)==60;assert all(len(x['a'])==len(x['b'])==26 and x['a']!=x['b'] and all(isinstance(v,(int,float)) and abs(v)<1000 for v in x['a']+x['b']) and x['tech'] and x['error'] and x['fix'] for x in g);assert sum(x['form'] for x in g)==38;print('60 pose pairs, 38 visual comparison, 22 written-only; structural check')
 assert not errors,errors;b.close()
