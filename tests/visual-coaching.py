"""Visual coaching UI coverage with synthetic storage, no remote video playback."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json
ROOT=Path(__file__).resolve().parent.parent
HTML=(ROOT/'index.html').read_text(); KEY='athletic-lab-v18-local-1'; MOCK="""()=>{const mem={};Object.defineProperty(window,'localStorage',{value:{getItem:k=>mem[k]??null,setItem:(k,v)=>mem[k]=v}})}"""
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH','/usr/bin/chromium'),headless=True,args=['--no-sandbox','--disable-dev-shm-usage']); errors=[]
 for width in [320,390]:
  p=b.new_page(viewport={'width':width,'height':844},reduced_motion='reduce',color_scheme='dark');p.set_default_timeout(5000);p.on('pageerror',lambda e:errors.append(str(e)));p.evaluate(MOCK);p.set_content(HTML)
  def click(s):p.locator(s).first.click()
  def nav(t):
   if not p.locator(f'#nav [data-tab="{t}"]').count():click('[data-act="navMore"]')
   click(f'#nav [data-tab="{t}"]')
  def check(cards,seen):
   for el in cards.all():
    id=el.get_attribute('data-guide');seen.add(id)
    assert el.locator('.quick34 li').count()==3,id
    assert el.locator('.q34-frames svg').count()==2,id
    for s in ['.q34-focus','.q34-breath','.q34-warning']:
     assert el.locator(s).text_content().strip(),(id,s)
    a=el.locator('.q34-ref');assert a.get_attribute('href').startswith('https://');assert a.get_attribute('rel')=='noopener noreferrer';assert a.get_attribute('referrerpolicy')=='no-referrer'
    assert el.locator('iframe,video,audio').count()==0
  nav('Library');seen=set();media={};count=0
  for n in range(5):
   cards=p.locator('details[data-guide]');check(cards,seen)
   for el in cards.all():media[el.get_attribute('data-guide')]=el.locator('.q34-ref').get_attribute('data-media-kind')
   # Open one guide per page and exercise all visualization modes.
   el=cards.first;el.locator(':scope > summary').click();assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),(width,n)
   el.locator('[data-act="play"]').click();assert el.locator('[data-scrub]').input_value()=='100'
   el.locator('[data-mode="map"]').click();assert 'Otot utama' in el.locator('[data-visual]').inner_text()
   el.locator('[data-mode="form"]').click();assert 'Form check · self-review' in el.locator('[data-visual]').inner_text();el.locator(':scope > summary').click()
   if n<4:click('[data-act="libNext"]')
  assert len(seen)==60,len(seen); assert len(media)==60
  nav('Train');click('[data-stage="0"]');warm=set();check(p.locator('details[data-guide]'),warm);assert len(warm)==6,warm
  assert 'Light Practice Sets' in p.locator('#view').inner_text() and 'jangan anggap ini working set' in p.locator('#view').inner_text()
  click('[data-stage="2"]');cool=set();check(p.locator('details[data-guide]'),cool);assert len(cool)==5,cool
  assert len(seen|warm|cool)==70
  click('[data-stage="1"]');p.locator('[data-smart]').check();assert p.locator('.q34-mini').count()==1;assert 'Tumit' in p.locator('.q34-mini').inner_text();el=p.locator('details[data-guide="squat"]');el.locator(':scope > summary').click()
  if width==390 and os.getenv('AL_VISUAL_SCREENSHOTS'):
   p.locator('#nav').evaluate("e=>e.style.visibility='hidden'");el.locator('.guide337-more > summary').click();el.locator('.quick34').screenshot(path=str(Path(os.environ['AL_VISUAL_SCREENSHOTS'])/'goblet-final.png'));el.locator('[data-mode="form"]').click();el.locator('[data-visual]').screenshot(path=str(Path(os.environ['AL_VISUAL_SCREENSHOTS'])/'form-final.png'));p.locator('#nav').evaluate("e=>e.style.visibility=''")
  p.locator('[data-k="kg"]').first.fill('5');p.locator('[data-k="a"]').first.fill('12');p.locator('[data-k="rir"]').first.fill('3');click('[data-act="completeSmart"]');click('[data-act="save"]');state=json.loads(p.evaluate('(k)=>localStorage.getItem(k)',KEY));assert len(state['history'])==1;assert state['history'][0]['items'][0]['sets'][0]['done'];assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
  print(f'{width}px: {len(seen)} main + {len((warm|cool)-seen)} warm/cool/practice guides; unique {len(seen|warm|cool)}; video link {sum(v in ("video","video-guide") for v in media.values())}; direct/group {sum(v!="catalog" for v in media.values())}; guided logging passed')
  p.close()
 assert not errors,errors;b.close()
print('PASS visual coaching structure and sample controls; no human comprehension/biomechanics claim')
