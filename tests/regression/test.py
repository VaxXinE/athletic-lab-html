from fixtures import ROOT, CHROMIUM, baseline
from pathlib import Path
from playwright.sync_api import sync_playwright
import json,datetime
P=ROOT;old=baseline('al27');new=(P/'index.html').read_text();K='athletic-lab-v18-local-1'
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=CHROMIUM,headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);p=b.new_page(viewport={'width':390,'height':844});p.set_default_timeout(4000);errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.evaluate('''()=>{let mem={};Object.defineProperty(window,'localStorage',{value:{getItem:k=>mem[k]??null,setItem:(k,v)=>mem[k]=v}})}''');p.set_content(old)
 def click(s):p.locator(s).first.click()
 def txt(s,t):assert t in p.locator(s).first.inner_text(),(s,t,p.locator(s).first.inner_text()[:500],errors)
 def fill(s,v):p.locator(s).first.fill(str(v))
 def nav(t):
  a=p.locator(f'#nav [data-tab="{t}"]');
  if not a.count():click('[data-act="navMore"]')
  a.click()
  if p.locator('#nav .more-panel').count():click('[data-act="navMore"]')
 def data():return json.loads(p.evaluate(f'localStorage.getItem({json.dumps(K)})'))
 def reload_with(html,d):
  global p
  p.close();p=b.new_page(viewport={'width':390,'height':844});p.set_default_timeout(4000);p.on('pageerror',lambda e:errors.append(str(e)));p.on('console',lambda m:print('console:',m.text,flush=True) if m.type=='error' else None);p.evaluate('''()=>{let mem={};Object.defineProperty(window,'localStorage',{value:{getItem:k=>mem[k]??null,setItem:(k,v)=>mem[k]=v}})}''');store(d);p.set_content(html)
 def store(d):p.evaluate('(x)=>localStorage.setItem(x.k,x.v)',{'k':K,'v':json.dumps(d)})
 orig=data();h=json.loads(json.dumps(orig['drafts']['1-0']));h['id']='historical-29';h['items'][0]['sets'][0]={'kg':'5','a':'12','rir':'3','done':True};orig['history'].append(h);orig['extra']['equipment']['db']=[5,6];orig['extra']['equipment']['kb']=[5,6];orig['extra']['profile'].update(configured=True,adult=True,days=3,minutes=60,sport='Futsal',support=True);today=datetime.date.fromisoformat(p.evaluate("(()=>{const d=new Date();return new Date(d.getTime()-d.getTimezoneOffset()*60000).toISOString().slice(0,10)})()"));anchor=today-datetime.timedelta(days=today.weekday());orig['extra']['schedule']['anchor']=str(anchor);reload_with(new,orig);txt('.hero','3.3.7');assert data()['history']==orig['history'];print('V2.7 migration',flush=True)
 nav('Program');fill('#blockStart29',2);fill('#blockWeeks29',4);# Tue Thu Sat
 for i in range(7):p.locator(f'[data-blockday29="{i}"]').set_checked(i in [1,3,5]);
 p.locator('#blockSport29').select_option('6');fill('#blockMinutes29',30);click('[data-act="previewBlock29"]');txt('#view','Preview blok · 4 minggu');click('[data-act="applyBlock29"]');txt('#status','persetujuan');assert not data()['extra']['blocks'];p.locator('#approveBlock29').check();click('[data-act="applyBlock29"]');txt('#status','Blok diterapkan');d=data();assert d['history']==orig['history'];assert len(d['extra']['blocks'])==4;assert len(d['extra']['schedule']['sports'])==4;assert all(x['status']=='Planned' and x['rpe'] is None for x in d['extra']['schedule']['sports']);assert d['drafts']['2-0']['date']==str(anchor+datetime.timedelta(days=8));assert d['drafts']['2-2']['date']==str(anchor+datetime.timedelta(days=10));assert d['drafts']['2-4']['date']==str(anchor+datetime.timedelta(days=12));assert all(e['n']==1 for e in d['drafts']['5-0']['items']);assert all(not v['done'] and v['kg']=='' for k,s in d['drafts'].items() if s['week']>=2 for e in s['items'] for v in e['sets']);print('4-week flexible days, approval, planned sport, deload, blank actuals',flush=True)
 click('[data-act="previewBlock29"]');txt('#status','sudah direncanakan');assert data()['history']==orig['history'];nav('Calendar');fill('#calWeek',2);click('[data-act="calGo"]');txt('#view','Sel Full Body A');txt('#view','Kam Full Body B');txt('#view','Sab Full Body C');fill('#calAnchor',str(anchor+datetime.timedelta(days=7)));click('[data-act="saveAnchor"]');txt('#status','Anchor dikunci');click('[data-openplan="0"]');assert p.locator('[data-date]').input_value()==str(anchor+datetime.timedelta(days=8));assert p.locator('[data-day="0"]').inner_text().startswith('Sel');nav('Coach');txt('#view','Review tanggal');print('calendar and Coach aligned, anchor locked, duplicate plan blocked',flush=True)
 nav('Program');fill('#blockStart29',6);fill('#blockWeeks29',2);p.locator('#blockSport29').select_option('-1');for_days=[0,4]
 for i in range(7):p.locator(f'[data-blockday29="{i}"]').set_checked(i in for_days)
 click('[data-act="previewBlock29"]');p.locator('#approveBlock29').check();fill('#blockWeeks29',3);click('[data-act="applyBlock29"]');txt('#status','Preview berubah');assert len(data()['extra']['blocks'])==4;fill('#blockWeeks29',2);click('[data-act="previewBlock29"]');p.locator('#approveBlock29').check();click('[data-act="applyBlock29"]');txt('#status','Blok diterapkan');assert data()['extra']['blocks']['6']['slots']==[0,4];assert '6-2' not in data()['drafts'];print('two-day selection and stale preview',flush=True)
 nav('Conditioning');p.locator('#condDomain29').select_option('Agility');fill('#condDate29',str(today+datetime.timedelta(days=2)));fill('#condMinutes29',20);click('[data-act="previewCond29"]');click('[data-act="saveCond29"]');txt('#status','persetujuan');p.locator('#approveCond29').check();click('[data-act="saveCond29"]');txt('#status','Conditioning Planned disimpan');d=data();assert len(d['extra']['schedule']['sports'])==5;assert d['extra']['schedule']['sports'][-1]['type']=='Other';assert d['extra']['schedule']['sports'][-1]['rpe'] is None;print('conditioning approval and Planned only',flush=True)
 nav('Analytics');txt('#view','Training intelligence');nav('History');click('[data-act="export"]');raw=p.locator('#backup').input_value();assert len(json.loads(raw)['extra']['blocks'])==6;click('[data-act="import"]');click('[data-act="import"]');txt('#status','Backup dipulihkan');reload_with(new,data());assert len(data()['extra']['blocks'])==6;assert data()['history']==orig['history'];print('backup import and reload',flush=True)
 for t in ['Today','Train','Coach','Analytics','History','Routine','Equipment','Library','Recovery','Calendar','Sports','Profile','Program','Conditioning']:
  nav(t);assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),(t,p.evaluate('document.documentElement.scrollWidth'))
 assert not errors,errors;print('14 modules and 390px layout, no page errors',flush=True);b.close()
