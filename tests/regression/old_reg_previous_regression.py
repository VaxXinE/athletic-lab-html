from fixtures import ROOT, CHROMIUM, baseline
from playwright.sync_api import sync_playwright
from pathlib import Path
import json
p=ROOT; old=baseline('al182'); new=(p/'index.html').read_text(); url='https://athletic.test/athletic-lab-html/'
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=CHROMIUM,headless=True,args=['--no-sandbox','--disable-dev-shm-usage']); ctx=b.new_context(viewport={'width':390,'height':844}); page=ctx.new_page(); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 state={'html':old};url=None
 page.evaluate("""()=>{let mem={};Object.defineProperty(window,'localStorage',{value:{getItem:k=>mem[k]??null,setItem:(k,v)=>mem[k]=v}})}""");page.set_content(old)
 def click(s):
  if s.startswith('[data-tab=') and not page.locator(s).count():page.locator('[data-act="navMore"]').click()
  page.locator(s).first.click()
 def fill(s,v):page.locator(s).first.fill(str(v))
 def pick(s,v):page.locator(s).first.select_option(str(v))
 def check(s):page.locator(s).first.check()
 def assert_text(s,t): assert t in page.locator(s).first.inner_text(),(s,t,page.locator(s).first.inner_text()[:200])
 click('[data-stage="1"]');fill('[data-i="0"][data-j="0"][data-k="kg"]','5');fill('[data-i="0"][data-j="0"][data-k="a"]','12');fill('[data-i="0"][data-j="0"][data-k="rir"]','3');check('[data-i="0"][data-j="0"][data-k="done"]');click('[data-act="save"]');raw=page.evaluate("localStorage.getItem('athletic-lab-v18-local-1')");assert raw;before=json.loads(raw);assert len(before['history'])==1
 state['html']=new
 if url:page.reload(wait_until='domcontentloaded')
 else:page.set_content(new)
 assert_text('.hero','3.3.0'); assert len(json.loads(page.evaluate("localStorage.getItem('athletic-lab-v18-local-1')"))['history'])==1
 print('migration',flush=True)
 click('[data-stage="1"]');check('[data-smart]');assert_text('#view','Set 2/3');fill('[data-k="kg"]','5');fill('[data-k="a"]','12');fill('[data-k="rir"]','3');click('[data-act="completeSmart"]');assert_text('#view','Set 3/3');assert_text('#timerlabel','Goblet Squat');data=json.loads(page.evaluate("localStorage.getItem('athletic-lab-v18-local-1')"));assert data['drafts']['1-0']['items'][0]['sets'][1]['done'];assert data['extra']['runs'];
 if url:page.reload(wait_until='domcontentloaded')
 else:page.set_content(new)
 assert_text('#view','Set 3/3');assert_text('#timerlabel','Goblet Squat');fill('[data-k="kg"]','5');fill('[data-k="a"]','12');fill('[data-k="rir"]','3');click('[data-act="completeSmart"]');click('[data-act="save"]');print('smart resume and timer',flush=True)
 click('[data-tab="Equipment"]');fill('#dbWeights','5, 5.5, 7.5');fill('#kbWeights','5, 6, 10');fill('#handleKg','2');fill('#handleMax','15');fill('#plates','0.5:4, 1.25:4');click('[data-act="saveEquipment"]');assert_text('#view','Dua handle identik');assert_text('#view','5.5 kg');print('equipment',flush=True)
 click('[data-tab="Library"]');assert_text('#view','60 gerakan utama');fill('#libQuery','Side Plank');click('[data-act="searchLibrary"]');assert_text('#view','1 hasil');click('[data-addlib="sideplank"]');click('[data-tab="Routine"]');assert_text('#view','Side Plank');data=json.loads(page.evaluate("localStorage.getItem('athletic-lab-v18-local-1')"));assert data['drafts']['1-0']['items'][-1]['u']=='detik';assert data['drafts']['1-0']['items'][-1]['t'].endswith('/sisi');print('library filter/add',flush=True)
 click('[data-tab="Recovery"]');fill('#sleep','4');pick('#energy','2');pick('#sore','4');pick('#stress','2');check('#pain');click('[data-act="saveReadiness"]');assert_text('#view','Tunda progression');print('readiness',flush=True)
 click('[data-tab="Analytics"]');assert_text('#view','Ambil kenaikan dari inventaris');assert_text('#overload','Tunda progression');click('[data-act="useInventory"]');assert_text('#status','diisi');assert page.locator('[data-overload-step]').input_value()=='1';print('overload inventory',flush=True)
 click('[data-tab="History"]');click('[data-act="export"]');backup=json.loads(page.locator('#backup').input_value());assert backup['extra']['equipment']['db']==[5,5.5,7.5];assert backup['extra']['readiness'];assert len(backup['history'])==1
 assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');assert not errors,errors
 print('backup, mobile, errors',flush=True)
 # Import validated data, retain extension and previous log.
 click('[data-act="import"]');click('[data-act="import"]');assert_text('#status','Backup dipulihkan');assert len(json.loads(page.evaluate("localStorage.getItem('athletic-lab-v18-local-1')"))['history'])==1
 # Cross-tab conflict simulation: external update must not be overwritten.
 page.evaluate("localStorage.setItem('athletic-lab-v18-local-1', 'external sentinel')");click('[data-tab="Train"]');assert_text('#storage','diblokir');assert page.evaluate("localStorage.getItem('athletic-lab-v18-local-1')")=='external sentinel'
 print('import and conflict guard',flush=True)
 b.close()
