// V3.3.6: local articulated 2D animation renderer. Educational, not calibrated anatomy.
// Does not mutate G, exercise metadata, stored training state or legacy Form Check poses.
const motion336=(()=>{
 const front=new Set(['lateral','ohp','seatedpress','arnold','curl','hammer','altcurl','reversecurl','scaption','leanRaise','shrug','sumosquat','lateralLunge','circle','triceps','chest','fly']);
 const continuous=new Set(['march','slow','carry','suitcase','kbcarry','circle','altcurl','bug','bird','heelTap']);
 const cycles=new Set(['march','slow','carry','suitcase','kbcarry']);
 const angle=(a,b)=>Math.atan2(b[1]-a[1],b[0]-a[0]);
 const mix=(a,b,t)=>a+(b-a)*t, lerp=(a,b,t)=>a.map((x,i)=>mix(x,b[i],t));
 const pt=(a,i)=>[a[2*i],a[2*i+1]], set=(a,i,q)=>{a[2*i]=q[0];a[2*i+1]=q[1]};
 const polar=(p,l,a)=>[p[0]+Math.cos(a)*l,p[1]+Math.sin(a)*l];
 const ease=t=>(1-Math.cos(Math.PI*t))/2;
 const blend=(a,b,t)=>lerp(a,b,ease(t));
 const delta=(a,b)=>Math.atan2(Math.sin(b-a),Math.cos(b-a));
 const rotate=(origin,a,b,t)=>{const l=mix(Math.hypot(...a),Math.hypot(...b),t),theta=Math.atan2(a[1],a[0])+delta(Math.atan2(a[1],a[0]),Math.atan2(b[1],b[0]))*t;return polar(origin,l,theta)};
 const minus=(a,b)=>[a[0]-b[0],a[1]-b[1]];
 // Pose-specific free limb arcs. Keep planted hands/feet in the original coordinate path.
 const armArc=new Set(['curl','hammer','reversecurl','concentration','kickback','floorext','triceps','frontRaise','lateral','scaption','leanRaise','pullover']);
 const elbowArc=new Set(['curl','hammer','reversecurl','concentration','kickback','floorext','triceps']);
 function interpolate(g,a,b,t){const q=lerp(a,b,t);if(armArc.has(g.id))for(const [e,h] of [[3,5],[4,6]]){
  if(!elbowArc.has(g.id))set(q,e,rotate(pt(q,1),minus(pt(a,e),pt(a,1)),minus(pt(b,e),pt(b,1)),t));
  set(q,h,rotate(pt(q,e),minus(pt(a,h),pt(a,e)),minus(pt(b,h),pt(b,e)),t));
 }return q}
 // Side-view walking rig. Two complete alternating step phases; stance ankle stays at floor height.
 function knee(hip,ankle,l1,l2){const dx=ankle[0]-hip[0],dy=ankle[1]-hip[1],d=Math.max(.01,Math.hypot(dx,dy)),u=[dx/d,dy/d],z=Math.min(l1,Math.max(-l1,(l1*l1-l2*l2+d*d)/(2*d))),h=Math.sqrt(Math.max(0,l1*l1-z*z));return [hip[0]+u[0]*z+u[1]*h,hip[1]+u[1]*z-u[0]*h]}
 function gait(g,t){const march=g.id==='march',carry=g.pattern==='Carry',a=S.slice(),hip=[118,92],shoulder=[118,43];set(a,0,[120,23]);set(a,1,shoulder);set(a,2,hip);
  for(let j=0;j<2;j++){const phase=(t+j*.5)%1, swing=phase<.5, u=swing?phase*2:(phase-.5)*2, lift=swing?Math.sin(Math.PI*u):0,off=j===0?-3:3;
   const foot=march?[118+off+16*lift,158-32*lift]:[118+off+(swing?mix(-15,15,u):mix(15,-15,u)),158-14*lift];const h=[hip[0]+off,hip[1]];set(a,7+j,knee(h,foot,34,33));set(a,9+j,foot);set(a,11+j,[foot[0]+12,foot[1]+3]);
   const arm=carry?0:Math.sin(2*Math.PI*phase)*.45,sh=[shoulder[0]+off,shoulder[1]+5],el=polar(sh,25,Math.PI/2+arm),hand=polar(el,24,carry?Math.PI/2:Math.PI/2-.60+arm);set(a,3+j,el);set(a,5+j,hand);
  }return a}
 function circles(t){const a=S.slice();for(let j=0;j<2;j++){const s=j===0?-1:1,theta=t*2*Math.PI,shoulder=[120+s*15,49],el=[shoulder[0]+s*(24+2*Math.cos(theta)),49+4*Math.sin(theta)],hand=[shoulder[0]+s*(47+4*Math.cos(theta)),49+10*Math.sin(theta)];set(a,3+j,el);set(a,5+j,hand)}return a}
 function swapPose(a){const q=a.slice();for(const [l,r] of [[3,4],[5,6],[7,8],[9,10],[11,12]]){set(q,l,pt(a,r));set(q,r,pt(a,l))}return q}
 function alternating(g,t){const k=t*4,phase=Math.min(3,Math.floor(k)),u=k-phase,a=g.a,b=g.b,c=g.id==='altcurl'?(()=>{const p=a.slice();set(p,3,[240-b[8],b[9]]);set(p,5,[240-b[12],b[13]]);return p})():swapPose(b),frames=[a,b,a,c,a];return blend(frames[phase],frames[phase+1],u)}
 // Correct legacy endpoint details where a support/foot position is clearly inconsistent.
 function endpoints(g){const a=g.a.slice(),b=g.b.slice();
  if(g.id==='press'){for(const [e,h] of [[3,5],[4,6]]){set(b,e,[a[2*h]+(e===3?-1:1),116]);set(b,h,[a[2*h]+(e===3?-1:1),90])}}
  if(g.id==='calf'||g.id==='singlecalf'||g.id==='seatedcalf'){for(const j of [0,1]){if(g.id==='singlecalf'&&j===1)continue;const toe=pt(a,11+j);set(b,11+j,toe)}}
  return [a,b]}
 function pose(g,t){t=Math.max(0,Math.min(1,Number.isFinite(t)?t:0));if(cycles.has(g.id))return gait(g,t);if(g.id==='circle')return circles(t);if(continuous.has(g.id))return alternating(g,t);const [a,b]=endpoints(g);return interpolate(g,a,b,t)}
 const round=x=>Number(x.toFixed(2)),xy=p=>p.map(round).join(' '),v=(a,b,s)=>[a[0]+b[0]*s,a[1]+b[1]*s];
 const line=(a,b,c,w)=>`<path d="M${xy(a)}L${xy(b)}" stroke="${c}" stroke-width="${w}" stroke-linecap="round" fill="none"/>`;
 const dot=(a,r,c,st='none')=>`<circle cx="${round(a[0])}" cy="${round(a[1])}" r="${r}" fill="${c}" stroke="${st}" stroke-width=".6"/>`;
 function taper(a,b,ra,rb,color){const d=Math.hypot(b[0]-a[0],b[1]-a[1])||1,n=[(a[1]-b[1])/d,(b[0]-a[0])/d];return `<path d="M${xy(v(a,n,ra))} Q${xy(v(a,n,ra+1))} ${xy(v(b,n,rb))} L${xy(v(b,n,-rb))} Q${xy(v(a,n,-ra-1))} ${xy(v(a,n,-ra))} Z" fill="${color}"/>${dot(a,ra,color)}${dot(b,rb,color)}`}
 function support(g){const c='#647381',edge='#9eabb9';const rect=(x,y,w,h)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="2" fill="${c}" stroke="${edge}" stroke-width=".8"/>`;switch(g.support){case 'wall':return rect(198,15,6,150);case 'door':return rect(75,10,5,155)+rect(160,10,5,155);case 'bench':return rect(177,116,56,6)+rect(183,122,5,43)+rect(220,122,5,43);case 'seat':return rect(85,112,49,7)+rect(89,119,5,46)+rect(122,119,5,46);case 'step':return rect(145,123,63,42);case 'rearStep':return rect(40,125,46,40);case 'inclineBench':return `<path d="M85 112L157 59L162 65L90 118Z" fill="${c}" stroke="${edge}"/>`+rect(97,115,5,50)+rect(144,75,5,90);default:return ''}}
 const weight=(q,k)=>`<g transform="translate(${xy(q)})">${k?'<path d="M-5 1V-5Q0 -9 5 -5V1" stroke="#c5ef72" stroke-width="3" fill="none"/><path d="M-7 1Q0 -1 7 1L9 12Q9 17 0 17Q-9 17-9 12Z" fill="#b5e34c" stroke="#0a1017" stroke-width="1"/>':'<rect x="-11" y="-2" width="22" height="4" rx="1" fill="#d2dce8"/><rect x="-13" y="-7" width="6" height="14" rx="2" fill="#c5ef72" stroke="#1a2612"/><rect x="7" y="-7" width="6" height="14" rx="2" fill="#c5ef72" stroke="#1a2612"/>'}</g>`;
 function arrow(a,b){const d=Math.hypot(b[0]-a[0],b[1]-a[1]);if(d<12)return '';const u=[(b[0]-a[0])/d,(b[1]-a[1])/d],n=[-u[1],u[0]],start=v(a,n,11),end=v(b,n,11),back=v(end,u,-7);return `<path d="M${xy(start)}L${xy(end)}M${xy(v(back,n,4))}L${xy(end)}L${xy(v(back,n,-4))}" stroke="#c7f94b" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>`}
 function anchor(g){if(cycles.has(g.id))return 7;if(g.id==='circle')return 5;const [a,b]=endpoints(g);let best=2,d=0;for(const i of [2,3,4,5,6,7,8,9,10]){const n=Math.hypot(...minus(pt(b,i),pt(a,i)));if(n>d){best=i;d=n}}return best}
 // Fixed framing across all positions, including raised weights and full cyclic excursions.
 const boxes=new Map();function box(g){if(boxes.has(g.id))return boxes.get(g.id);let lo=240,hi=0,top=180,bottom=165;for(let i=0;i<=24;i++){const a=pose(g,i/24);for(let j=0;j<13;j++){lo=Math.min(lo,a[j*2]);hi=Math.max(hi,a[j*2]);top=Math.min(top,a[j*2+1]);bottom=Math.max(bottom,a[j*2+1])}}
  if(g.support){lo=Math.min(lo,40);hi=Math.max(hi,233);top=Math.min(top,g.support==='door'||g.support==='wall'?8:top)}let w=hi-lo+44,h=bottom-top+40;const ratio=w/h<1.05?1:4/3;if(w/h<ratio)w=h*ratio;else h=w/ratio;const out=[(lo+hi-w)/2,(top+bottom-h)/2,w,h].map(round);boxes.set(g.id,out);return out}
 function render(g,t){const a=pose(g,t),q=i=>pt(a,i),f=front.has(g.id),sh=q(1),hip=q(2),head=q(0),axis=angle(hip,sh),across=[-Math.sin(axis),Math.cos(axis)],skin='#e0ad87',farSkin='#b38466',shirt='#446579',shirtHi='#739bad',shorts='#283b50',shortsFar='#253442',shoe='#d4dce4';const shoulder=j=>v(sh,across,(j?1:-1)*(f?14:3)),pelvis=j=>v(hip,across,(j?1:-1)*(f?8:3));
  const leg=j=>{const p=pelvis(j),k=q(7+j),ank=q(9+j),toe=q(11+j),dark=j===0;return taper(p,k,7,4.8,dark?shortsFar:shorts)+taper(k,ank,4.5,3.4,dark?farSkin:skin)+taper(ank,toe,4,3.3,dark?'#8494a2':shoe)+line([ank[0],ank[1]+3],[toe[0],toe[1]+3],'#7a8896',1.2)};
  const arm=j=>{const p=shoulder(j),e=q(3+j),h=q(5+j),dark=j===0;const sleeve=v(p,minus(e,p),.32);return taper(p,e,5.4,3.6,dark?farSkin:skin)+taper(p,sleeve,6.4,5.5,dark?'#395466':shirtHi)+taper(e,h,3.8,2.8,dark?farSkin:skin)+dot(h,3.8,dark?farSkin:skin)};
  const torso=`<path d="M${xy(v(sh,across,-(f?17:11)))} Q${xy(v(hip,across,-9))} ${xy(v(hip,across,-10))} L${xy(v(hip,across,10))} Q${xy(v(hip,across,9))} ${xy(v(sh,across,f?17:11))} Q${xy(v(sh,minus(sh,hip),.12))} ${xy(v(sh,across,-(f?17:11)))}Z" fill="${shirt}" stroke="#243a4a" stroke-width=".8"/>${line(v(sh,across,-(f?12:6)),v(hip,across,-4),shirtHi,1.4)}${line(v(hip,across,-9),v(hip,across,9),'#1f2d3b',7)}`;
  const theta=axis+Math.PI/2,prone=['plank','pushup','inclinepush','renegade','bird','child','chestrow'].includes(g.id)&&Math.abs(Math.cos(axis))>.5,face=`<g transform="translate(${xy(head)}) rotate(${round(theta*180/Math.PI)})${prone?' scale(-1 1)':''}"><ellipse rx="9" ry="11" fill="${skin}"/><path d="M-9 -2Q-10 -13 0 -13Q10 -12 9 -3L5 -6Q0 -3-6 -7L-8 1Z" fill="#29313a"/>${f?'<circle cx="-3" cy="0" r=".9" fill="#33414b"/><circle cx="3" cy="0" r=".9" fill="#33414b"/><path d="M-2 6H2" stroke="#975d4b" stroke-linecap="round"/>':'<path d="M8 -2L11 2L8 4" fill="#e0ad87"/><circle cx="5" cy="-1" r=".9" fill="#33414b"/><path d="M6 6L8 5" stroke="#975d4b" stroke-linecap="round"/>'}</g>`;
  let weights='';switch(g.gear){case 'pair':weights=weight(q(5),false)+weight(q(6),false);break;case 'kb':weights=weight(q(5),true);break;case 'onek':weights=weight(q(6),true);break;case 'single':weights=weight(q(6),false);break;case 'singlecenter':weights=weight([(q(5)[0]+q(6)[0])/2,(q(5)[1]+q(6)[1])/2],false);break;case 'hip':weights=weight(v(hip,across,-5),false);break;}
  const b=box(g),base=165,idx=anchor(g),[a0,a1]=endpoints(g);let mark='';if(!continuous.has(g.id)&&!g.hold&&g.pattern!=='Stretch')mark=arrow(pt(a0,idx),pt(a1,idx));else if(g.id==='march'){const j=t%1<.5?7:8,k=q(j);mark=arrow([k[0]+13,k[1]+13],[k[0]+13,k[1]-12])}else if(g.id==='circle'){mark='<path d="M182 34Q195 45 182 57M184 50L182 57L190 55" fill="none" stroke="#c7f94b" stroke-width="2" stroke-linecap="round"/>'}
  return `<svg data-motion-engine="336" viewBox="${b.join(' ')}" role="img" aria-label="${esc(g.name)}; animasi ilustrasi tubuh 2D" xmlns="http://www.w3.org/2000/svg"><rect x="${b[0]}" y="${b[1]}" width="${b[2]}" height="${b[3]}" rx="5" fill="#141c25"/><path d="M${b[0]+5} ${base}H${b[0]+b[2]-5}" stroke="#65727e" stroke-width=".8"/><ellipse cx="${round(hip[0])}" cy="166" rx="30" ry="3" fill="#080d14" opacity=".6"/>${support(g)}${leg(0)}${arm(0)}${torso}${leg(1)}${line(sh,head,skin,7)}${face}${arm(1)}${weights}${mark}</svg>`;
 }
 function phase(g,t){if(cycles.has(g.id))return t%1<.5?'Langkah 1 · kaki bergantian':'Langkah 2 · kaki bergantian';if(g.id==='circle')return 'Putaran lengan · perlahan';if(continuous.has(g.id))return t<.5?'Sisi pertama':'Sisi berlawanan';return t<.04?'Posisi awal':t>.96?(g.hold||g.pattern==='Stretch'?'Tahan · napas normal':'Posisi akhir'):'Gerak terkontrol'}
 return {pose,render,phase,continuous: g=>continuous.has(g.id),period:g=>cycles.has(g.id)?(g.id==='slow'?3:2):g.id==='circle'?3:6,box};
})();
