from fixtures import ROOT, CHROMIUM, baseline
from playwright.sync_api import sync_playwright
from pathlib import Path
import json
p=ROOT;old=baseline('al186');new=(p/'index.html').read_text();K='athletic-lab-v18-local-1'
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=CHROMIUM,headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);page=b.new_page(viewport={'width':390,'height':844});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.evaluate('''()=>{let mem={};Object.defineProperty(window,'localStorage',{value:{getItem:k=>mem[k]??null,setItem:(k,v)=>mem[k]=v}})}''');page.set_content(old)
 def click(s):
  if s.startswith('[data-tab=') and not page.locator(s).count():page.locator('[data-act="navMore"]').click()
  page.locator(s).first.click(timeout=4000)
 def fill(s,v):page.locator(s).first.fill(str(v),timeout=4000)
 def pick(s,v):page.locator(s).first.select_option(str(v),timeout=4000)
 def check(s):page.locator(s).first.check(timeout=4000)
 def txt(s,t):assert t in page.locator(s).first.inner_text(timeout=4000),(s,t,page.locator(s).first.inner_text()[:500],errors)
 def data():return json.loads(page.evaluate(f'localStorage.getItem({json.dumps(K)})'))
 click('[data-stage="1"]');fill('[data-i="0"][data-j="0"][data-k="kg"]','5');fill('[data-i="0"][data-j="0"][data-k="a"]','12');fill('[data-i="0"][data-j="0"][data-k="rir"]','3');check('[data-i="0"][data-j="0"][data-k="done"]');click('[data-act="save"]');before=data();assert len(before['history'])==1
 page.set_content(new);txt('.hero','3.3.7');assert data()['history']==before['history'];assert data()['extra']['equipment']==before['extra']['equipment'];assert data()['extra']['runs']==before['extra']['runs'];print('migration: pass',flush=True)
 click('[data-tab="Calendar"]');fill('#calAnchor','2026-11-30');click('[data-act="saveAnchor"]');txt('#view','2026-11-30');pick('#calPhase','Deload');click('[data-act="savePhase"]');assert data()['extra']['schedule']['phases']['1']=='Deload';assert data()['history']==before['history'];fill('#templateName','Strength A');click('[data-act="saveTemplate"]');t=data()['extra']['schedule']['templates'][0];assert all('sets' not in e for e in t['items']);click('[data-applytemplate]');txt('#status','Draft berisi aktivitas');click('[data-openplan="2"]');assert data()['drafts']['1-2']['phase']=='Deload';assert data()['drafts']['1-2']['date']=='2026-12-02';click('[data-tab="Calendar"]');click('[data-applytemplate]');click('[data-applytemplate]');txt('#status','Template diterapkan');assert len(data()['drafts']['1-2']['items'])==len(t['items']);assert not any(v['done'] or v['kg'] for e in data()['drafts']['1-2']['items'] for v in e['sets']);print('calendar, phase, template, protection: pass',flush=True)
 click('[data-tab="Sports"]');fill('#sportDate','2026-12-01');pick('#sportType','Futsal');fill('#sportMinutes','60');fill('#sportRpe','8');fill('#sportNote','=1+1');click('[data-act="saveSport"]');txt('#view','480 AU');fill('#sportDate','2026-12-03');pick('#sportType','Padel');pick('#sportStatus','Planned');fill('#sportMinutes','90');click('[data-act="saveSport"]');assert len(data()['extra']['schedule']['sports'])==2;click('[data-tab="Train"]');txt('#view','Sport recovery flag');click('[data-tab="Analytics"]');txt('#overload','Tunda progression');txt('#view','480');txt('#view','60 kg×rep');txt('#view','Primary muscle exposure');pick('[data-advanced-period]','1');txt('#view','2026-11-30');txt('#view','480');print('sports, planned exclusion, guard, analytics: pass',flush=True)
 click('[data-tab="Library"]');txt('#view','60 panduan visual');fill('#libQuery','Wall Push-up');click('[data-act="searchLibrary"]');click('details[data-guide="wallpush"] > summary');click('[data-mode="form"]');assert page.locator('details[data-guide="wallpush"] [data-visual] svg').count()==2;click('[data-mode="anim"]');click('[data-act="play"]');page.wait_for_timeout(250);click('[data-act="play"]');print('visual guide: pass',flush=True)
 click('[data-tab="History"]');click('[data-act="export"]');raw=page.locator('#backup').input_value();assert json.loads(raw)['extra']['schedule']['sports'];click('[data-act="import"]');click('[data-act="import"]');txt('#status','Backup dipulihkan');assert data()['history']==before['history'];page.set_content(new);assert len(data()['extra']['schedule']['sports'])==2;click('[data-tab="Analytics"]');txt('#view','480');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');assert not errors,errors;print('backup restore, reload, mobile, no page errors: pass',flush=True)
 # Check CSV export output with formula guard.
 with page.expect_download(timeout=5000) as dl:click('[data-act="csvSport"]')
 csv=Path(dl.value.path()).read_text(encoding='utf-8-sig');assert "'=1+1" in csv and 'Planned' not in csv and 'Padel' not in csv;print('CSV formula guard and exclusion: pass',flush=True)
 b.close()
