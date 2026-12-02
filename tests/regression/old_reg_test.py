from fixtures import ROOT, CHROMIUM, baseline
from playwright.sync_api import sync_playwright
from pathlib import Path
import json
p=ROOT;old=baseline('al189');new=(p/'index.html').read_text();K='athletic-lab-v18-local-1'
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=CHROMIUM,headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);page=b.new_page(viewport={'width':390,'height':844});page.set_default_timeout(2500);errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.evaluate('''()=>{let mem={};Object.defineProperty(window,'localStorage',{value:{getItem:k=>mem[k]??null,setItem:(k,v)=>mem[k]=v}})}''');page.set_content(old)
 def click(s):page.locator(s).first.click()
 def fill(s,v):page.locator(s).first.fill(str(v))
 def pick(s,v):page.locator(s).first.select_option(str(v))
 def check(s):page.locator(s).first.check()
 def txt(s,t):assert t in page.locator(s).first.inner_text(),(s,t,page.locator(s).first.inner_text()[:500],errors)
 def data():return json.loads(page.evaluate(f'localStorage.getItem({json.dumps(K)})'))
 def nav(t):
  a=page.locator(f'#nav [data-tab="{t}"]');
  if not a.count():click('[data-act="navMore"]')
  a.click()
 # Construct a valid synthetic history from actual app's draft with complete comparable exposures.
 before=data();s=before['drafts']['1-0'];today=s['date'];print('test date',today,flush=True)
 from datetime import date,timedelta
 for ix,days in enumerate([7,14]):
  h=json.loads(json.dumps(s));h.update(id='synthetic-'+str(ix),date=(date.fromisoformat(today)-timedelta(days=days)).isoformat(),phase='Foundation');h['items'][0]['sets']=[dict(kg='5',a='12',rir='3',done=True) for _ in range(3)];before['history'].append(h)
 before['drafts']['1-0']['phase']='Foundation';before['extra']['equipment']['kb']=[5,5.5];page.evaluate('(x)=>localStorage.setItem(x.k,x.v)',{'k':K,'v':json.dumps(before)});page.set_content(new);txt('.hero','3.3.5');assert data()['history']==before['history'];assert data()['extra']['schedule']==before['extra']['schedule'];print('migration from 1.8.9',flush=True)
 nav('Coach');txt('#view','Lengkapi check-in');assert page.locator('[data-act="coachApply"]').count()==0
 nav('Recovery');fill('#sleep','7');pick('#energy','4');pick('#sore','1');pick('#stress','1');click('[data-act="saveReadiness"]');nav('Coach');txt('#view','Pertahankan rencana');check('[data-coach-confirm]');txt('#view','Pertimbangkan naik beban');txt('#view','5.5 kg/unit');assert data()['drafts']['1-0']['items'][0]['sets'][0]['kg']=='';print('inventory-based progression, no actual writes',flush=True)
 # Sport flag produces a preview, requires approval, one application only.
 nav('Sports');fill('#sportDate',today);fill('#sportMinutes','60');fill('#sportRpe','8');click('[data-act="saveSport"]');nav('Coach');txt('#view','Review volume setelah olahraga');click('[data-act="coachApply"]');txt('#status','persetujuan belum');assert data()['drafts']['1-0']['items'][0]['n']==3;check('#coachApprove');click('[data-act="coachApply"]');txt('#status','Preview diterapkan');after=data();assert after['history']==before['history'];assert after['drafts']['1-0']['items'][0]['n']==2;assert after['extra']['coach'][s['id']]['before']==17;assert after['extra']['coach'][s['id']]['after']==11;nav('Coach');assert page.locator('[data-act="coachApply"]').count()==0;txt('#view','sudah diterapkan');print('approved reduction, history, audit, no repeats',flush=True)
 # Reload, backup roundtrip
 page.set_content(new);nav('Coach');txt('#view','sudah diterapkan');nav('History');click('[data-act="export"]');raw=page.locator('#backup').input_value();assert json.loads(raw)['extra']['coach'];click('[data-act="import"]');click('[data-act="import"]');txt('#status','Backup dipulihkan');assert data()['extra']['coach']==after['extra']['coach'];print('audit backup reload',flush=True)
 # Pain guard, used draft guard, date guard, phase mismatch.
 nav('Recovery');check('#pain');click('[data-act="saveReadiness"]');nav('Coach');txt('#view','Tunda dan evaluasi keluhan');assert page.locator('[data-act="coachApply"]').count()==0
 nav('Recovery');page.locator('#pain').uncheck();click('[data-act="saveReadiness"]');nav('Train');click('[data-day="2"]');click('[data-stage="1"]');fill('[data-i="0"][data-j="0"][data-k="kg"]','5');nav('Coach');assert page.locator('[data-act="coachApply"]').count()==0;fill('[data-date]',(date.fromisoformat(today)-timedelta(days=1)).isoformat());txt('#view','Review tanggal');print('pain, used draft and date guards',flush=True)
 # Deload phase mismatch and then aligned phase on unused draft; decline on external storage mutation.
 nav('Train');click('[data-day="4"]');nav('Calendar');pick('#calPhase','Deload');click('[data-act="savePhase"]');nav('Coach');txt('#view','Review fase');assert page.locator('[data-act="coachApply"]').count()==0;pick('[data-phase]','Deload');txt('#view','Review deload');assert page.locator('[data-act="coachApply"]').count()==1
 nav('Coach');assert page.locator('#nav [data-tab="Equipment"]').count()==0;click('[data-act="navMore"]');assert page.locator('#nav [data-tab="Equipment"]').count()==1;click('[data-act="navMore"]')
 for t in ['Train','Analytics','Routine','History','Equipment','Library','Recovery','Calendar','Sports','Coach']:
  nav(t);assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),t
 assert not errors,errors;print('all modules and mobile viewport',flush=True)
 nav('Coach');check('#coachApprove');page.evaluate("localStorage.setItem('athletic-lab-v18-local-1','external sentinel')");click('[data-act=\"coachApply\"]');txt('#status','Konflik penyimpanan');assert page.evaluate("localStorage.getItem('athletic-lab-v18-local-1')")=='external sentinel';print('phase, navigation and coach conflict guard',flush=True)
 b.close()
