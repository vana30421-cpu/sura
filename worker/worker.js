// Sura Web Push worker (Cloudflare)
// Env: VAPID_PUBLIC (b64url), VAPID_PRIVATE_JWK (JSON string of EC P-256 JWK), VAPID_SUBJECT (mailto:...), SUBS (KV)

function b64urlToUint8(s){ s=s.replace(/-/g,'+').replace(/_/g,'/'); while(s.length%4) s+='='; const b=atob(s); const out=new Uint8Array(b.length); for(let i=0;i<b.length;i++) out[i]=b.charCodeAt(i); return out; }
function uint8ToB64url(u){ let s=''; for(const c of u) s+=String.fromCharCode(c); return btoa(s).replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,''); }
function concat(){ const parts=[...arguments]; let n=0; for(const p of parts) n+=p.length; const out=new Uint8Array(n); let o=0; for(const p of parts){ out.set(p,o); o+=p.length; } return out; }

async function hkdf(salt, ikm, info, len){
  const key=await crypto.subtle.importKey('raw', ikm, 'HKDF', false, ['deriveBits']);
  const bits=await crypto.subtle.deriveBits({name:'HKDF',hash:'SHA-256',salt,info}, key, len*8);
  return new Uint8Array(bits);
}

// RFC 8291 encryption -> returns full request body
async function encryptPayload(payloadObj, p256dhB64, authB64){
  const uaPublic=b64urlToUint8(p256dhB64);
  const authSecret=b64urlToUint8(authB64);
  const local=await crypto.subtle.generateKey({name:'ECDH',namedCurve:'P-256'}, true, ['deriveBits']);
  const asPublicRaw=new Uint8Array(await crypto.subtle.exportKey('raw', local.publicKey));
  const uaKey=await crypto.subtle.importKey('raw', uaPublic, {name:'ECDH',namedCurve:'P-256'}, false, []);
  const shared=new Uint8Array(await crypto.subtle.deriveBits({name:'ECDH',public:uaKey}, local.privateKey, 256));
  const salt=crypto.getRandomValues(new Uint8Array(16));
  const keyInfo=concat(new TextEncoder().encode('WebPush: info'), new Uint8Array([0]), uaPublic, asPublicRaw);
  const ikm=await hkdf(authSecret, shared, keyInfo, 32);
  const cek=await hkdf(salt, ikm, new TextEncoder().encode('Content-Encoding: aes128gcm'), 16);
  const nonce=await hkdf(salt, ikm, new TextEncoder().encode('Content-Encoding: nonce'), 12);
  const plain=new TextEncoder().encode(JSON.stringify(payloadObj));
  const padded=concat(plain, new Uint8Array([2]));
  const aesKey=await crypto.subtle.importKey('raw', cek, 'AES-GCM', false, ['encrypt']);
  const ct=new Uint8Array(await crypto.subtle.encrypt({name:'AES-GCM',iv:nonce,tagLength:128}, aesKey, padded));
  const rs=new Uint8Array(4); new DataView(rs.buffer).setUint32(0, 4096);
  const header=concat(salt, rs, new Uint8Array([asPublicRaw.length]), asPublicRaw);
  return concat(header, ct);
}

async function vapidAuth(endpoint, env){
  const url=new URL(endpoint);
  const aud=url.origin;
  const header={typ:'JWT',alg:'ES256'};
  const now=Math.floor(Date.now()/1000);
  const payload={aud, exp:now+12*3600, sub:env.VAPID_SUBJECT||'mailto:admin@example.com'};
  const enc=o=>uint8ToB64url(new TextEncoder().encode(JSON.stringify(o)));
  const unsigned=enc(header)+'.'+enc(payload);
  const jwk=JSON.parse(env.VAPID_PRIVATE_JWK);
  const key=await crypto.subtle.importKey('jwk', jwk, {name:'ECDSA',namedCurve:'P-256'}, false, ['sign']);
  const sig=new Uint8Array(await crypto.subtle.sign({name:'ECDSA',hash:'SHA-256'}, key, new TextEncoder().encode(unsigned)));
  const jwt=unsigned+'.'+uint8ToB64url(sig);
  return 'vapid t='+jwt+', k='+env.VAPID_PUBLIC;
}

async function sendPush(sub, payload, env){
  const keys=sub.keys||{};
  const body=await encryptPayload(payload, keys.p256dh, keys.auth);
  const auth=await vapidAuth(sub.endpoint, env);
  const res=await fetch(sub.endpoint, {
    method:'POST',
    headers:{ 'Authorization':auth, 'Content-Type':'application/octet-stream', 'Content-Encoding':'aes128gcm', 'TTL':'86400', 'Urgency':'high' },
    body
  });
  return res.status;
}

function eventStartTs(ev){
  if(ev.startTs) return ev.startTs;
  if(ev.start){
    const t=Date.parse(ev.start);
    if(!isNaN(t)) return t;
  }
  if(ev.date){
    const time=ev.time||ev.startTime||'00:00';
    const t=Date.parse(ev.date+'T'+time+':00+03:00');
    if(!isNaN(t)) return t;
  }
  return null;
}

function remindersOf(ev){
  const r=ev.reminders||ev.reminder||[];
  if(!Array.isArray(r)) return [15];
  const out=[];
  for(const x of r){
    if(typeof x==='number') out.push(x);
    else if(x && typeof x.minutes==='number') out.push(x.minutes);
    else if(x && typeof x.before==='number') out.push(x.before);
  }
  return out.length?out:[15];
}

async function runReminders(env, now){
  const list=await env.SUBS.list({prefix:'sub:'});
  let sent=0, removed=0;
  for(const k of list.keys){
    const raw=await env.SUBS.get(k.name);
    if(!raw) continue;
    let obj; try{ obj=JSON.parse(raw); }catch(e){ continue; }
    const sub=obj.subscription||obj;
    const events=obj.events||[];
    const already=obj.sent||{};
    let changed=false;
    for(const ev of events){
      const start=eventStartTs(ev);
      if(!start) continue;
      const mins=remindersOf(ev);
      for(const m of mins){
        const fireAt=start-m*60000;
        const id=(ev.id||ev.title||'ev')+'@'+start+'#'+m;
        if(now>=fireAt && now<fireAt+5*60000 && !already[id]){
          try{
            const status=await sendPush(sub, {
              title: ev.title||ev.summary||'Sura',
              body: (m===0?'сейчас':('через '+m+' мин'))+(ev.location?(' · '+ev.location):''),
              tag: id,
              url: './'
            }, env);
            if(status===404||status===410){ await env.SUBS.delete(k.name); removed++; changed=false; obj.gone=true; break; }
            already[id]=now; changed=true; sent++;
          }catch(e){ console.log('push error', e.message); }
        }
      }
      if(obj.gone) break;
    }
    if(obj.gone) continue;
    if(changed){ obj.sent=already; await env.SUBS.put(k.name, JSON.stringify(obj)); }
  }
  return {sent, removed};
}

const CORS={'Access-Control-Allow-Origin':'*','Access-Control-Allow-Headers':'Content-Type','Access-Control-Allow-Methods':'POST,OPTIONS'};
function json(o){ return new Response(JSON.stringify(o), {headers:{'Content-Type':'application/json', ...CORS}}); }

export default {
  async fetch(request, env){
    const url=new URL(request.url);
    if(request.method==='OPTIONS') return new Response(null, {headers:CORS});
    try{
      if(request.method==='POST' && url.pathname==='/subscribe'){
        const body=await request.json();
        const sub=body.subscription;
        if(!sub || !sub.endpoint) return json({ok:false,error:'no subscription'});
        await env.SUBS.put('sub:'+sub.endpoint, JSON.stringify({subscription:sub, events:body.events||[], tasks:body.tasks||[], sent:{}, ts:Date.now()}));
        return json({ok:true});
      }
      if(request.method==='POST' && url.pathname==='/unsubscribe'){
        const body=await request.json();
        if(body.endpoint) await env.SUBS.delete('sub:'+body.endpoint);
        return json({ok:true});
      }
      if(request.method==='POST' && url.pathname==='/sync'){
        const body=await request.json();
        if(body.endpoint){
          const key='sub:'+body.endpoint;
          const existing=await env.SUBS.get(key);
          let obj = existing? JSON.parse(existing) : {subscription:null, sent:{}};
          if(body.events) obj.events=body.events;
          if(body.tasks) obj.tasks=body.tasks;
          if(body.subscription) obj.subscription=body.subscription;
          obj.sent={};
          if(obj.subscription) await env.SUBS.put(key, JSON.stringify(obj));
        }
        return json({ok:true});
      }
      if(request.method==='GET' && url.pathname==='/data'){
        const list=await env.SUBS.list({prefix:'sub:'});
        const events=[]; const tasks=[]; const seenE=new Set(); const seenT=new Set();
        for(const k of list.keys){
          const raw=await env.SUBS.get(k.name); if(!raw) continue;
          let obj; try{ obj=JSON.parse(raw); }catch(e){ continue; }
          for(const ev of (obj.events||[])){ const key=(ev.id||'')+'|'+(ev.title||'')+'|'+(ev.date||''); if(seenE.has(key)) continue; seenE.add(key); events.push(ev); }
          for(const tk of (obj.tasks||[])){ const key=(tk.id||'')+'|'+(tk.title||tk.name||''); if(seenT.has(key)) continue; seenT.add(key); tasks.push(tk); }
        }
        return json({ok:true, events, tasks, updated_at:Date.now()});
      }
      if(request.method==='GET' && url.pathname==='/health') return json({ok:true, ts:Date.now()});
      if((request.method==='GET'||request.method==='POST') && url.pathname==='/tick'){ const r=await runReminders(env, Date.now()); return json({ok:true, ...r}); }
      if(request.method==='POST' && url.pathname==='/test'){
        const list=await env.SUBS.list({prefix:'sub:'});
        let n=0;
        for(const k of list.keys){
          const raw=await env.SUBS.get(k.name); if(!raw) continue;
          const obj=JSON.parse(raw);
          const sub=obj.subscription||obj;
          try{ await sendPush(sub, {title:'Sura', body:'Тестовое уведомление', url:'./'}, env); n++; }catch(e){}
        }
        return json({ok:true, sent:n});
      }
      return new Response('Sura Push Worker', {status:200, headers:CORS});
    }catch(e){ return json({ok:false, error:e.message}); }
  },
  async scheduled(event, env, ctx){
    const r=await runReminders(env, Date.now());
    console.log('cron', JSON.stringify(r));
  }
};

