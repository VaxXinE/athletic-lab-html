"""All-catalog geometry and actual Animation panel controls, synthetic storage.
Geometry checks are not biomechanical validation. No external URLs are loaded.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
import hashlib,base64,re,os,json
ROOT=Path(__file__).resolve().parents[1]; HTML=(ROOT/'index.html').read_text()
# Instrument only a test copy; recompute CSP, expose read-only exercise geometry.
script=HTML.split('<script>',1)[1].split('</script>',1)[0]
needle='render();restoreRunTimer();})();';assert script.count(needle)==1
script=script.replace(needle,'render();restoreRunTimer();window.motionTest={G,pose:motion336.pose,render:motion336.render,box:motion336.box,continuous:motion336.continuous};})();')
TEST=HTML.split('<script>',1)[0]+'<script>'+script+'</script>'+HTML.split('</script>',1)[1]
TEST=re.sub(r"script-src 'sha256-[A-Za-z0-9+/=]+'","script-src 'sha256-"+base64.b64encode(hashlib.sha256(script.encode()).digest()).decode()+"'",TEST)
MOCK="()=>{const mem={};Object.defineProperty(window,'localStorage',{value:{getItem:k=>mem[k]??null,setItem:(k,v)=>mem[k]=v}})}"
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH','/usr/bin/chromium'),headless=True,args=['--no-sandbox','--disable-dev-shm-usage']); errors=[]
 for width in [320,390]:
  page=b.new_page(viewport={'width':width,'height':844},color_scheme='dark',reduced_motion='no-preference');page.set_default_timeout(7000);page.on('pageerror',lambda e:errors.append(str(e)));page.evaluate(MOCK);page.set_content(TEST)
  evidence=page.evaluate('''()=>{const {G,pose,render,box,continuous}=motionTest;let samples=0,cycles=0;const failures=[];for(const g of Object.values(G)){const bounds=box(g);let distinct=new Set();for(let i=0;i<=24;i++){const t=i/24,p=pose(g,t),html=render(g,t);samples++;distinct.add(JSON.stringify(p));if(p.length!==26||p.some(x=>!Number.isFinite(x))||/NaN|Infinity|undefined/.test(html)||!html.includes('data-motion-engine="336"'))failures.push(g.id+': invalid frame');for(let j=0;j<13;j++)if(p[2*j]<bounds[0]||p[2*j]>bounds[0]+bounds[2]||p[2*j+1]<bounds[1]||p[2*j+1]>bounds[1]+bounds[3])failures.push(g.id+': outside framing');}if(distinct.size<2)failures.push(g.id+': static');if(continuous(g)){cycles++;const a=pose(g,0),z=pose(g,1);if(a.some((x,i)=>Math.abs(x-z[i])>.001))failures.push(g.id+': nonclosing cycle')}}const m=G.march;const x=pose(m,.25),y=pose(m,.75);if(!(x[19]<x[21]&&y[21]<y[19]&&Math.abs(x[21]-158)<.01&&Math.abs(y[19]-158)<.01))failures.push('march: legs not alternating');return {count:Object.keys(G).length,samples,cycles,failures}}''')
  assert evidence['count']==70 and evidence['samples']==1750 and not evidence['failures'],evidence
  def click(s):page.locator(s).first.click()
  def nav(t):
   if not page.locator(f'#nav [data-tab="{t}"]').count():click('[data-act="navMore"]')
   click(f'#nav [data-tab="{t}"]')
  nav('Train');click('[data-stage="0"]');el=page.locator('details[data-guide="march"]');el.locator(':scope > summary').click()
  before=el.locator('[data-frame]').inner_html();el.locator('[data-act="play"]').click();page.wait_for_timeout(600);assert el.locator('[data-frame]').inner_html()!=before;el.locator('[data-act="play"]').click();assert el.locator('[data-act="play"]').inner_text()=='Play animation'
  def scrub(el,n):el.locator('[data-scrub]').evaluate('(e,n)=>{e.value=n;e.dispatchEvent(new Event("input",{bubbles:true}))}',n)
  scrub(el,25);assert 'Langkah 1' in el.locator('[data-motion-phase]').inner_text();first=el.locator('[data-frame]').inner_html();scrub(el,75);assert 'Langkah 2' in el.locator('[data-motion-phase]').inner_text();assert el.locator('[data-frame]').inner_html()!=first
  if width==390 and os.getenv('AL_MOTION_SCREENSHOTS'):
   page.locator('#nav').evaluate("e=>e.style.visibility='hidden'");scrub(el,25);el.locator('.motion336').screenshot(path=str(Path(os.environ['AL_MOTION_SCREENSHOTS'])/'march-new.png'));page.locator('#nav').evaluate("e=>e.style.visibility=''")
  el.locator('[data-mode="map"]').click();assert 'Otot utama' in el.locator('[data-visual]').inner_text();el.locator('[data-mode="form"]').click();assert 'Form check' in el.locator('[data-visual]').inner_text();el.locator('[data-mode="anim"]').click();assert el.locator('svg[data-motion-engine="336"]').count()==1
  el=page.locator('details[data-guide="circle"]');el.locator(':scope > summary').click();scrub(el,25);assert 'Putaran lengan' in el.locator('[data-motion-phase]').inner_text()
  click('[data-stage="1"]');el=page.locator('details[data-guide="squat"]');el.locator(':scope > summary').click();scrub(el,100)
  if width==390 and os.getenv('AL_MOTION_SCREENSHOTS'):
   page.locator('#nav').evaluate("e=>e.style.visibility='hidden'");el.locator('.motion336').screenshot(path=str(Path(os.environ['AL_MOTION_SCREENSHOTS'])/'squat-new.png'));page.locator('#nav').evaluate("e=>e.style.visibility=''")
  page.emulate_media(reduced_motion='reduce');el.locator('[data-act="play"]').click();assert el.locator('[data-scrub]').input_value()=='100';assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
  assert not errors,errors;print(width,evidence,flush=True);page.close()
 b.close()
print('PASS motion panel + 70 x 25 finite framed poses at both viewports; not a technique or human comprehension validation')
