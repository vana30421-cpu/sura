const CACHE_NAME='sura-v30';
const ASSETS=['./','./index.html','./manifest.json','./icon-192.png','./icon-512.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE_NAME).then(c=>c.addAll(ASSETS)).then(()=>self.skipWaiting()));});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(keys=>Promise.all(keys.filter(k=>k!==CACHE_NAME).map(k=>caches.delete(k)))).then(()=>self.clients.claim()));});
self.addEventListener('fetch',e=>{if(e.request.method!=='GET')return;e.respondWith(caches.match(e.request).then(r=>r||fetch(e.request).then(res=>{const c=res.clone();caches.open(CACHE_NAME).then(cache=>cache.put(e.request,c));return res;})).catch(()=>caches.match('./index.html')));});
self.addEventListener('push',e=>{let d={};try{d=e.data?e.data.json():{}}catch(_){d={title:e.data?e.data.text():'Sura',body:''};}const title=d.title||'Sura';const body=d.body||'';e.waitUntil(self.registration.showNotification(title,{body,icon:d.icon||'./icon-192.png',badge:d.badge||'./icon-192.png',tag:d.tag||'sura',data:d.data||{}}));});
self.addEventListener('notificationclick',e=>{e.notification.close();const url=(e.notification.data&&e.notification.data.url)||'./';e.waitUntil(clients.matchAll({type:'window',includeUncontrolled:true}).then(list=>{for(const c of list){if('focus' in c){c.focus();return;} } if(clients.openWindow) return clients.openWindow(url);}));});
