const CACHE =  'sura-v84';
const ASSETS = ['./', './index.html', './manifest.json', './icon-sun-192.png', './icon-sun-512.png', './apple-touch-sun.png'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(ASSETS)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', e => {
  e.waitUntil(
    caches.keys()
      .then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== location.origin) return;
  if (req.mode === 'navigate') {
    e.respondWith(
      fetch(req)
        .then(r => { const cp = r.clone(); caches.open(CACHE).then(c => c.put('./index.html', cp)); return r; })
        .catch(() => caches.match('./index.html'))
    );
    return;
  }
  e.respondWith(
    caches.match(req).then(hit => hit || fetch(req).then(r => {
      if (r.ok) { const cp = r.clone(); caches.open(CACHE).then(c => c.put(req, cp)); }
      return r;
    }))
  );
});


self.addEventListener('push', e => {
  let data={};
  try{ data=e.data?e.data.json():{}; }catch(err){ data={title:'Sura',body:e.data?e.data.text():''}; }
  const title=data.title||'Sura';
  const opts={body:data.body||'',icon:data.icon||'./icon-sun-192.png',badge:data.badge||'./icon-sun-192.png',tag:data.tag||'sura',data:data.url?{url:data.url}:{},renotify:true};
  e.waitUntil(self.registration.showNotification(title,opts));
});

self.addEventListener('notificationclick', e => {
  e.notification.close();
  const url=(e.notification.data&&e.notification.data.url)||'./';
  e.waitUntil(clients.matchAll({type:'window'}).then(list=>{
    for(const c of list){ if(c.url.includes(url) && 'focus' in c) return c.focus(); }
    if(clients.openWindow) return clients.openWindow(url);
  }));
});
