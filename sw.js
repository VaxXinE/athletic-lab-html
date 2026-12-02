'use strict';
// Opt-in, scoped, public HTML shell only. No training data or third-party cache.
const scope=self.registration.scope, index=new URL('index.html',scope).href;
const prefix='athletic-lab-shell:'+scope+':', name=prefix+'3.3.0';
async function validShell(response){return response.ok&&!response.redirected&&[scope,index].includes(response.url)&&/^text\/html\b/i.test(response.headers.get('content-type')||'')&&(await response.clone().text()).includes('id="al18"')}
self.addEventListener('install',event=>{event.waitUntil((async()=>{const r=await fetch(index,{cache:'reload',credentials:'omit'});if(!await validShell(r))throw Error('Invalid app shell');await (await caches.open(name)).put(index,r)})())});
self.addEventListener('activate',event=>{event.waitUntil((async()=>{for(const k of await caches.keys())if(k.startsWith(prefix)&&k!==name)await caches.delete(k)})())});
self.addEventListener('fetch',event=>{const r=event.request;if(r.method!=='GET'||r.mode!=='navigate'||![scope,index].includes(r.url))return;event.respondWith((async()=>{try{const response=await fetch(r);if(await validShell(response)){try{await (await caches.open(name)).put(index,response.clone())}catch{}}return response}catch(e){const cached=await (await caches.open(name)).match(index);return cached||new Response('Athletic Lab offline shell unavailable. Reconnect and reload.',{status:503,headers:{'Content-Type':'text/plain; charset=utf-8'}})}})())});
