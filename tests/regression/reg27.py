from fixtures import ROOT, CHROMIUM, baseline
from pathlib import Path
from playwright.sync_api import sync_playwright
import json,datetime
P=ROOT;old=baseline('al25');new=(P/'index.html').read_text();K='athletic-lab-v18-local-1'
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=CHROMIUM,headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);p=b.new_page(viewport={'width':390,'height':844},accept_downloads=True);p.set_default_timeout(4000);errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.evaluate('''()=>{let mem={};Object.defineProperty(window,'localStorage',{value:{getItem:k=>mem[k]??null,setItem:(k,v)=>mem[k]=v}})}''');p.set_content(old)
 def click(s):p.locator(s).first.click()
 def txt(s,t):assert t in p.locator(s).first.inner_text(),(s,t,p.locator(s).first.inner_text()[:400],errors)
 def fill(s,v):p.locator(s).first.fill(str(v))
 def nav(t):
  a=p.locator(f'#nav [data-tab="{t}"]');
  if not a.count():click('[data-act="navMore"]')
  a.click()
  if p.locator('#nav .more-panel').count():click('[data-act="navMore"]')
 def data():return json.loads(p.evaluate(f'localStorage.getItem({json.dumps(K)})'))
 orig=data();h=json.loads(json.dumps(orig['drafts']['1-0']));h['id']='undo-test';h['items'][0]['sets'][0]={'kg':'5','a':'12','rir':'3','done':True};orig['history'].append(h);orig['extra']['equipment']['db']=[5,6];p.evaluate('(x)=>localStorage.setItem(x.k,x.v)',{'k':K,'v':json.dumps(orig)});p.set_content(new);txt('.hero','3.3.0');txt('#view','Backup reminder');assert data()['history']==orig['history'];assert data()['extra']['equipment']==orig['extra']['equipment'];print('migration, Today and reminder',flush=True)
 p.locator('#theme27').select_option('dark');assert p.locator('#al18').get_attribute('data-theme')=='dark';p.locator('#theme27').select_option('light');assert p.locator('#al18').get_attribute('data-theme')=='light';p.locator('#theme27').select_option('system');assert data()['extra']['ui']['theme']=='system';print('theme',flush=True)
 nav('History');click('[data-delete="undo-test"]');txt('#status','konfirmasi');click('[data-delete="undo-test"]');assert len(data()['history'])==0;txt('#undoArea','Undo');nav('Today');p.locator('#theme27').select_option('dark');click('[data-act="undo27"]');assert data()['history']==orig['history'];assert data()['extra']['ui']['theme']=='dark';txt('#status','Record dipulihkan');print('undo history preserves later change',flush=True)
 nav('History');click('[data-act="markBackup27"]');nav('Today');assert p.locator('#view .security-warning').count()==0;p.locator('#reminder27').select_option('14');assert data()['extra']['ui']['reminderDays']==14;print('backup reminder confirmation',flush=True)
 nav('History');click('[data-act="export"]');raw=p.locator('#backup').input_value();assert json.loads(raw)['history'];p.locator('#file27').set_input_files({'name':'backup.json','mimeType':'application/json','buffer':raw.encode()});click('[data-act="readBackup27"]');p.locator('#approveRestore27').wait_for();click('[data-act="applyRestore27"]');txt('#status','Persetujuan restore diperlukan');p.locator('#approveRestore27').check();click('[data-act="applyRestore27"]');txt('#status','Backup dipulihkan');assert data()['history']==orig['history'];print('plain file validation, preview, explicit restore',flush=True)
 # malicious/invalid backup and restore atomic conflict
 click('[data-act="export"]');raw=p.locator('#backup').input_value();bad=json.loads(raw);bad['extra']['ui']['theme']='<script>alert(1)</script>';fill('#backup',json.dumps(bad));click('[data-act="import"]');txt('#status','Import gagal');assert data()['history']==orig['history'];fill('#backup',raw);click('[data-act="import"]');click('[data-act="import"]');txt('#status','Backup dipulihkan');print('strict input and legacy paste import',flush=True)
 p.set_content(new);nav('Today');assert p.locator('#al18').get_attribute('data-theme')=='dark';for_tabs=['Train','Coach','Analytics','History','Routine','Equipment','Library','Recovery','Calendar','Sports','Profile','Program','Conditioning','Today']
 for t in for_tabs:
  nav(t);assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),(t,p.evaluate('document.documentElement.scrollWidth'))
 nav('Today');p.locator('#theme27').select_option('light');print('all modules, width, theme reload',flush=True)
 nav('History');p.locator('#file27').set_input_files({'name':'backup.json','mimeType':'application/json','buffer':raw.encode()});click('[data-act="readBackup27"]');p.locator('#approveRestore27').wait_for();p.locator('#approveRestore27').check();p.evaluate(f'localStorage.setItem({json.dumps(K)},"external-sentinel")');click('[data-act="applyRestore27"]');txt('#status','Konflik');assert p.evaluate(f'localStorage.getItem({json.dumps(K)})')=='external-sentinel';assert not errors,errors;print('restore conflict and no uncaught errors',flush=True);b.close()
