from fixtures import ROOT, CHROMIUM, baseline
from playwright.sync_api import sync_playwright
from pathlib import Path
import json, datetime
old=baseline('al20'); new=(ROOT/'index.html').read_text(); K='athletic-lab-v18-local-1'
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=CHROMIUM,headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);p=b.new_page(viewport={'width':390,'height':844});p.set_default_timeout(2500);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 p.evaluate('''()=>{let mem={};Object.defineProperty(window,'localStorage',{value:{getItem:k=>mem[k]??null,setItem:(k,v)=>mem[k]=v}})}''');p.set_content(old)
 def click(s):p.locator(s).first.click()
 def fill(s,v):p.locator(s).first.fill(str(v))
 def pick(s,v):p.locator(s).first.select_option(str(v))
 def txt(s,t):assert t in p.locator(s).first.inner_text(),(s,t,p.locator(s).first.inner_text()[:800],errors)
 def data():return json.loads(p.evaluate(f'localStorage.getItem({json.dumps(K)})'))
 def put(x):p.evaluate('(x)=>localStorage.setItem(x.k,x.v)',{'k':K,'v':json.dumps(x)})
 def nav(t):
  a=p.locator(f'#nav [data-tab="{t}"]');
  if not a.count():click('[data-act="navMore"]')
  a.click()
 orig=data();today=datetime.date.fromisoformat(orig['drafts']['1-0']['date']);mon=today-datetime.timedelta(days=today.weekday())+datetime.timedelta(days=7)
 for i,days in enumerate([7,14,21]):
  h=json.loads(json.dumps(orig['drafts']['1-0']));h.update(id=f'trend-{i}',date=str(today-datetime.timedelta(days=days)),phase='Foundation');h['items'][0]['sets']=[dict(kg='5',a='12',rir='3',done=True) for _ in range(3)];orig['history'].append(h)
 orig['extra']['equipment']['kb']=[5,5.5];orig['extra']['equipment']['db']=[5];orig['extra']['schedule']['anchor']=str(mon);put(orig);p.set_content(new);txt('.hero','3.3.7');assert data()['history']==orig['history'];print('migration 2.0, history preserved',flush=True)
 nav('Program');click('[data-act="generateProgram"]');txt('#view','Simpan profil dewasa');assert not p.locator('[data-act="applyProgram"]').count()
 nav('Profile');p.locator('#pAdult').check();pick('#pGoal','Sport');pick('#pSport','Futsal');pick('#pDays','2');fill('#pMinutes','40');click('[data-act="saveProfile"]');txt('#status','Profil disimpan');nav('Program');click('[data-act="generateProgram"]');txt('#view','Full Body A');txt('#view','Full Body C');txt('#view','Slot Rabu');click('[data-act="applyProgram"]');txt('#status','persetujuan diperlukan');p.locator('#approveProgram').check();click('[data-act="applyProgram"]');txt('#status','Program diterapkan');z=data();assert z['history']==orig['history'];assert '1-4' in z['drafts'] and '1-2' not in z['drafts'];assert z['drafts']['1-0']['date']==str(mon);assert all(not v['done'] and v['kg']=='' for k in ['1-0','1-4'] for e in z['drafts'][k]['items'] for v in e['sets']);print('2-day generator approval, date, no actuals',flush=True)
 nav('Train');click('[data-stage="1"]');fill('[data-i="0"][data-j="0"][data-k="kg"]','5');nav('Program');click('[data-act="generateProgram"]');p.locator('#approveProgram').check();click('[data-act="applyProgram"]');txt('#status','Draft berisi aktivitas');assert data()['drafts']['1-0']['items'][0]['sets'][0]['kg']=='5';print('atomic active draft protection',flush=True)
 nav('Conditioning');txt('#view','Futsal');txt('#view','Split Squat');before_templates=len(data()['extra']['schedule']['templates']);click('[data-act="saveConditioning"]');txt('#status','Kandidat conditioning disimpan');assert len(data()['extra']['schedule']['templates'])==before_templates+1;assert data()['drafts']['1-0']['items'][0]['sets'][0]['kg']=='5';nav('Analytics');txt('#view','3 tanggal');txt('#view','36 total reps');print('conditioning and 3-exposure trend',flush=True)
 nav('Library');txt('#view','60 panduan visual skematis');print(p.locator('#view .muted').all_inner_texts()[1:3],flush=True);fill('#libQuery','Side Plank');click('[data-act="searchLibrary"]');p.locator('[data-guide="sideplank"] > summary').click();click('[data-mode="form"]');txt('[data-visual]','Kesalahan umum');click('[data-mode="anim"]');click('[data-act="play"]');print('visual coverage and UI controls',flush=True)
 nav('History');click('[data-act="export"]');raw=p.locator('#backup').input_value();assert json.loads(raw)['extra']['profile']['sport']=='Futsal';click('[data-act="import"]');click('[data-act="import"]');txt('#status','Backup dipulihkan');p.set_content(new);nav('Profile');assert p.locator('#pSport').input_value()=='Futsal';print('backup and profile persistence mock',flush=True)
 # Exclude Row and confirm incomplete preview, no apply.
 p.locator('details summary').first.click();p.locator('[data-avoid="Row"]').check();click('[data-act="saveProfile"]');nav('Program');click('[data-act="generateProgram"]');txt('#view','pola belum tercakup');assert not p.locator('[data-act="applyProgram"]').count();print('restriction exclusion',flush=True)
 for t in ['Train','Coach','Analytics','History','Routine','Equipment','Library','Recovery','Calendar','Sports','Profile','Program','Conditioning']:
  nav(t);assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),t
 assert not errors,errors;print('13 modules, mobile width, no errors',flush=True);b.close()
