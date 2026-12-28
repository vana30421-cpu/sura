// Cloudflare Worker for Sura Web Push
// Env: VAPID_PUBLIC, VAPID_PRIVATE, VAPID_SUBJECT, SUBS (KV)

function b64urlToUint8(s){ s=s.replace(/-/g,'+').replace(/_/g,'/'); while(s.length%4) s+='='; const b=atob(s); const out=new Uint8Array(b.length); for(let i=0;i<b.length;i++) out[i]=b.charCodeAt(i); return out; }
function uint8ToB64url(u){ let s=''; for(const c of u) s+=String.fromCharCode(c); return btoa(s).replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,''); }

async function vapidJwt(aud, subject, publicKey, privateKey){
  const header={typ:'JWT',alg:'ES256'};
  const now=Math.floor(Date.now()/1000);
  const payload={aud,exp:now+12*3600,sub:subject};
  const enc=o=>uint8ToB64url(new TextEncoder().encode(JSON.stringify(o)));
  const unsigned=enc(header)+'.'+enc(payload);
  const key=await crypto.subtle.importKey('pkcs8', b64urlToUint8(privateKey), {name:'ECDSA',namedCurve:'P-256'}, false, ['sign']);
  // convert raw private key to pkcs8 is nontrivial; instead use JWK
  return null;
}

// Simplified: use web-push compatible via a helper library is recommended.
// This worker stores subscriptions and reminders; sending is done by a separate cron using a push library.
// For production, bundle @pushforge/builder or use a Node service.

export default {
  async fetch(request, env){
    const url=new URL(request.url);
    if(request.method==='POST' && url.pathname==='/subscribe'){
      const body=await request.json();
      await env.SUBS.put('sub:'+body.subscription.endpoint, JSON.stringify(body));
      return new Response(JSON.stringify({ok:true}),{headers:{'Content-Type':'application/json'}});
    }
    if(request.method==='POST' && url.pathname==='/unsubscribe'){
      const body=await request.json();
      await env.SUBS.delete('sub:'+body.endpoint);
      return new Response(JSON.stringify({ok:true}),{headers:{'Content-Type':'application/json'}});
    }
    if(request.method==='POST' && url.pathname==='/sync'){
      const body=await request.json();
      const key='sub:'+body.endpoint;
      const existing=await env.SUBS.get(key);
      if(existing){ const obj=JSON.parse(existing); obj.events=body.events||obj.events; await env.SUBS.put(key,JSON.stringify(obj)); }
      return new Response(JSON.stringify({ok:true}),{headers:{'Content-Type':'application/json'}});
    }
    return new Response('Sura Push Worker',{status:200});
  },
  async scheduled(event, env, ctx){
    // Iterate all subscriptions and send due reminders.
    // Requires push sending implementation; omitted for brevity.
    console.log('cron tick');
  }
};
