from fixtures import ROOT, CHROMIUM, baseline
from pathlib import Path
from playwright.sync_api import sync_playwright
import json,datetime,copy
P=ROOT;new=(P/'index.html').read_text();old=baseline('al29');K='athletic-lab-v18-local-1'
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=CHROMIUM,headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);errors=[]
 def openpage(html,d=None):
  p=b.new_page(viewport={'width':320,'height':844});p.set_default_timeout(4500);p.on('pageerror',lambda e:errors.append(str(e)));p.evaluate('''()=>{let mem={};Object.defineProperty(window,'localStorage',{value:{getItem:k=>mem[k]??null,setItem:(k,v)=>mem[k]=v}})}''')
  if d:p.evaluate('(x)=>localStorage.setItem(x.k,x.v)',{'k':K,'v':json.dumps(d)})
  p.set_content(html);return p
 p=openpage(old)
 def data():return json.loads(p.evaluate(f'localStorage.getItem({json.dumps(K)})'))
 def click(s):p.locator(s).first.click()
 def txt(s,t):assert t in p.locator(s).first.inner_text(),(s,t,p.locator(s).first.inner_text()[:500],errors)
 def fill(s,v):p.locator(s).first.fill(str(v))
 def nav(t):
  a=p.locator(f'#nav [data-tab="{t}"]')
  if not a.count():click('[data-act="navMore"]')
  a.click()
  if p.locator('#nav .more-panel').count():click('[data-act="navMore"]')
 def go(w):fill('#reviewWeek30',w);click('[data-act="reviewGo30"]')
 def review(w):go(w);p.locator('#approveReview30').check();click('[data-act="saveReview30"]');txt('#status','Keputusan disimpan: Review')
 def twice(s):click(s);click(s)
 def skip(k):fill('#skip-'+k,'synthetic skip');twice(f'[data-skip30="{k}"]');txt('#status','Keputusan disimpan: Skip')
 o=data();today=datetime.date.fromisoformat(p.evaluate("new Date().toISOString().slice(0,10)"));assert today.weekday()==2;anchor=today-datetime.timedelta(days=16);o['extra']['schedule']['anchor']=str(anchor);o['extra']['profile'].update(configured=True,adult=True,days=3,minutes=60,sport='Futsal',support=True);o['extra']['equipment']['db']=[5,6];o['extra']['equipment']['kb']=[5,6];o['extra']['readiness'][str(today)]={'sleep':7,'energy':4,'sore':1,'stress':1,'pain':False};base=copy.deepcopy(o['drafts']['1-0']);o['drafts']={}
 for wi,slots,ident in [(1,[0,2,4],'legacy-block'),(2,[0,2,4],'legacy-block'),(3,[0,4],'active-block')]:
  o['extra']['blocks'][str(wi)]={'id':ident,'map':list(range(7)),'slots':slots,'created':str(anchor)};o['extra']['schedule']['phases'][str(wi)]='Foundation'
  for d in slots:
   s=copy.deepcopy(base);s.update(id=f'draft-{wi}-{d}',week=wi,day=d,date=str(anchor+datetime.timedelta(days=(wi-1)*7+d)),phase='Foundation');o['drafts'][f'{wi}-{d}']=s
 h=copy.deepcopy(o['drafts']['1-0']);h['id']='history-30';h['items'][0]['sets'][0]={'kg':'5','a':'12','rir':'3','done':True};o['history']=[h];history=copy.deepcopy(o['history']);p.close();p=openpage(new,o);assert data()['history']==history and data()['extra']['life']['baselines']=={};nav('Today');txt('#view','Athletic OS');nav('Coach');txt('#view','Athletic OS');nav('Program');txt('#view','Goal management');print('legacy migration and integration',flush=True)
 fill('#goalName30','Consistency <img src=x>');fill('#goalStart30',str(anchor));fill('#goalEnd30',str(today));fill('#goalTarget30',4);click('[data-act="goal30"]');txt('#status','Keputusan disimpan: Goal');txt('#view','1/4 Sessions');assert p.locator('#view img').count()==0;gid=data()['extra']['life']['goals'][0]['id'];click(f'[data-goal30="{gid}"]');assert data()['extra']['life']['goals'][0]['archived'];click(f'[data-goal30="{gid}"]');print('goals and escaping',flush=True)
 go(1);txt('#view','baseline unknown');twice('[data-capture30="1-0"]');assert data()['extra']['life']['baselines']['1-0']['source']=='Captured';txt('#view','Partial');click('[data-close30="legacy-block"]');txt('#status','Simpan review');skip('1-2');skip('1-4');click('[data-reopen30="1-4"]');assert '1-4' not in data()['extra']['life']['skips'];skip('1-4');review(1);go(2);skip('2-0');skip('2-2');skip('2-4');review(2);twice('[data-close30="legacy-block"]');txt('#status','Keputusan disimpan: Close');click('[data-next30="legacy-block"]');txt('#status','suggest 2 days');assert p.locator('[data-blockday29]:checked').count()==2;assert data()['extra']['life']['audit'][-1]['action']=='Next block';assert data()['history']==history;print('capture, skip/reopen, review, closure and next candidate',flush=True)
 go(3);twice('[data-capture30="3-0"]');original=data()['extra']['life']['baselines']['3-0'];fill('#move-3-0',str(today+datetime.timedelta(days=2)));click('[data-move30="3-0"]');txt('#status','slot aktif');assert data()['extra']['blocks']['3']['map']==list(range(7));fill('#move-3-0',str(today));twice('[data-move30="3-0"]');txt('#status','Keputusan disimpan: Reschedule');d=data();assert d['extra']['blocks']['3']['map'][0]==2 and d['drafts']['3-0']['date']==str(today);assert d['extra']['life']['baselines']['3-0']==original;assert d['history']==history;nav('Calendar');fill('#calWeek',3);click('[data-act="calGo"]');txt('#view','Rab Full Body A');print('reschedule and collision protection',flush=True);nav('Today');txt('#view','Agenda hari ini');click('[data-agenda30="3-0"]');assert p.locator('[data-date]').input_value()==str(today);print('Today agenda explicit open',flush=True)
 nav('Program');go(3)
 with p.expect_download() as dl:click('[data-act="report30"]')
 assert dl.value.suggested_filename=='athletic-report-week-3.txt';assert 'ATHLETIC LAB V3.0' in Path(dl.value.path()).read_text()
 fill('#blockStart29',4);fill('#blockWeeks29',2);p.locator('#blockSport29').select_option('-1')
 for i in range(7):p.locator(f'[data-blockday29="{i}"]').set_checked(i in [0,2,4])
 click('[data-act="previewBlock29"]');p.locator('#approveBlock29').check();click('[data-act="applyBlock29"]');txt('#status','Blok diterapkan');d=data();assert all(d['extra']['life']['baselines'][f'{wi}-{s}']['source']=='Original' for wi in [4,5] for s in [0,2,4]);assert d['history']==history;print('report and original baseline',flush=True)
 nav('History');click('[data-act="export"]');raw=p.locator('#backup').input_value();snapshot=data();bad=json.loads(raw);bad['extra']['life']['baselines']['4-0']['block']='not-the-block';fill('#backup',json.dumps(bad));click('[data-act="import"]');txt('#status','Lifecycle mapping invalid');assert data()==snapshot;p.locator('#backup').evaluate('(e,v)=>e.value=v',raw);twice('[data-act="import"]');txt('#status','Backup dipulihkan');assert data()['extra']['life']==snapshot['extra']['life'];p.close();p=openpage(new,snapshot);nav('Program');assert data()['extra']['life']==snapshot['extra']['life'];assert p.evaluate('document.documentElement.scrollWidth<=innerWidth');p.evaluate('(k)=>localStorage.setItem(k,"sentinel")',K);fill('#goalName30','Conflict test');click('[data-act="goal30"]');txt('#status','Konflik');assert p.evaluate('(k)=>localStorage.getItem(k)',K)=='sentinel';assert not errors,errors;print('backup integrity, restore, reload, width, conflict',flush=True);p.close();edge=copy.deepcopy(o);edge['extra']['blocks']['3']['map']=[2,0,1,3,6,4,5];p=openpage(new,edge);nav('Program');fill('#blockStart29',4);fill('#blockWeeks29',2);p.locator('#blockSport29').select_option('-1');
 for i in range(7):p.locator(f'[data-blockday29="{i}"]').set_checked(i in [0,4])
 click('[data-act="previewBlock29"]');txt('#status','Jarak antar block');assert len(data()['extra']['blocks'])==3;assert not errors,errors;print('adjacent-block spacing guard',flush=True);b.close()
