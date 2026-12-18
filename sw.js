// Keeps the app on the phone so it opens with no signal.
const V='ccs-app-v17',IMG='ccs-part-photos';
const FILES=['./','index.html','config.js','manifest.json','icon-180.png','icon-512.png','vendor/html2canvas.min.js','vendor/jspdf.umd.min.js'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==V&&x!==IMG).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{
  const u=new URL(e.request.url);
  // Square part photos: keep each one after it's first seen so it shows offline too
  if(e.request.method==='GET'&&u.hostname==='items-images-production.s3.us-west-2.amazonaws.com'){
    e.respondWith(caches.open(IMG).then(c=>c.match(e.request).then(hit=>hit||fetch(e.request).then(r=>{c.put(e.request,r.clone());return r}))));return;
  }
  if(e.request.method!=='GET'||u.origin!==location.origin)return; // server calls go straight to the network
  // app files: try the network first (so updates arrive), fall back to the saved copy when offline
  e.respondWith(fetch(e.request,{cache:'no-cache'}).then(r=>{const c=r.clone();caches.open(V).then(x=>x.put(e.request,c));return r}).catch(()=>caches.match(e.request,{ignoreSearch:true}).then(r=>r||caches.match('index.html'))));
});
