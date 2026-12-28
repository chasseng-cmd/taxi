/* إشعارات تكسي بنات النجف. العناوين تنحفظ بمخزن PUSH على Cloudflare، وكل طلب ينفحص بحساب صاحبه على Firebase */
const PRJ='taxi-banat-najaf',FS=`https://firestore.googleapis.com/v1/projects/${PRJ}/databases/(default)/documents/`,SITE='https://banat-taxi.pages.dev';
const J=(o,s=200)=>new Response(JSON.stringify(o),{status:s,headers:{'content-type':'application/json','cache-control':'no-store'}});
const enc=new TextEncoder(),b64=u=>btoa(String.fromCharCode(...new Uint8Array(u))).replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,''),un=s=>Uint8Array.from(atob(String(s).replace(/-/g,'+').replace(/_/g,'/')),c=>c.charCodeAt(0)),cat=(...a)=>{const r=new Uint8Array(a.reduce((n,x)=>n+x.length,0));let i=0;for(const x of a){r.set(x,i);i+=x.length}return r};
const HOST=/^(fcm\.googleapis\.com|([a-z0-9-]+\.)*push\.apple\.com|updates\.push\.services\.mozilla\.com|[a-z0-9-]+\.notify\.windows\.com)$/;
const val=v=>!v?null:'stringValue'in v?v.stringValue:'integerValue'in v?+v.integerValue:'doubleValue'in v?v.doubleValue:'booleanValue'in v?v.booleanValue:'timestampValue'in v?Date.parse(v.timestampValue):'mapValue'in v?map(v.mapValue.fields):'arrayValue'in v?(v.arrayValue.values||[]).map(val):null,map=f=>Object.fromEntries(Object.entries(f||{}).map(([k,v])=>[k,val(v)]));
/* قراءة بصلاحية صاحب الطلب نفسه، فالقواعد تمشي عليه */
async function rd(p,tk){const r=await fetch(FS+p.split('/').map(encodeURIComponent).join('/'),{headers:{authorization:'Bearer '+tk}});if(r.status===404)return null;if(!r.ok)throw{s:403};return map((await r.json()).fields)}
const uidOf=tk=>{try{const p=JSON.parse(new TextDecoder().decode(un(tk.split('.')[1])));return typeof p.user_id==='string'&&p.exp*1000>Date.now()&&/^[A-Za-z0-9]{5,128}$/.test(p.user_id)?p.user_id:''}catch(e){return''}};
let KP=null;
async function keys(env){if(KP)return KP;let k=await env.PUSH.get('vapid','json');if(!k){const g=await crypto.subtle.generateKey({name:'ECDSA',namedCurve:'P-256'},true,['sign','verify']);k={j:await crypto.subtle.exportKey('jwk',g.privateKey),p:b64(await crypto.subtle.exportKey('raw',g.publicKey))};await env.PUSH.put('vapid',JSON.stringify(k))}
 return KP={p:k.p,k:await crypto.subtle.importKey('jwk',k.j,{name:'ECDSA',namedCurve:'P-256'},false,['sign'])}}
const JW={};
async function jwt(o,K){const c=JW[o];if(c&&c.t>Date.now()&&c.p===K.p)return c.v;const h=b64(enc.encode('{"typ":"JWT","alg":"ES256"}')),b=b64(enc.encode(JSON.stringify({aud:o,exp:Math.floor(Date.now()/1000)+43200,sub:SITE}))),s=b64(await crypto.subtle.sign({name:'ECDSA',hash:'SHA-256'},K.k,enc.encode(h+'.'+b))),v=`${h}.${b}.${s}`;JW[o]={v,p:K.p,t:Date.now()+36e5};return v}
const hk=async(salt,ikm,info,n)=>new Uint8Array(await crypto.subtle.deriveBits({name:'HKDF',hash:'SHA-256',salt,info},await crypto.subtle.importKey('raw',ikm,'HKDF',false,['deriveBits']),n*8));
export async function seal(sub,text){const ua=un(sub.p),au=un(sub.a),me=await crypto.subtle.generateKey({name:'ECDH',namedCurve:'P-256'},true,['deriveBits']),as=new Uint8Array(await crypto.subtle.exportKey('raw',me.publicKey)),ss=new Uint8Array(await crypto.subtle.deriveBits({name:'ECDH',public:await crypto.subtle.importKey('raw',ua,{name:'ECDH',namedCurve:'P-256'},false,[])},me.privateKey,256)),ikm=await hk(au,ss,cat(enc.encode('WebPush: info\0'),ua,as),32),salt=crypto.getRandomValues(new Uint8Array(16)),cek=await hk(salt,ikm,enc.encode('Content-Encoding: aes128gcm\0'),16),nonce=await hk(salt,ikm,enc.encode('Content-Encoding: nonce\0'),12),ct=new Uint8Array(await crypto.subtle.encrypt({name:'AES-GCM',iv:nonce},await crypto.subtle.importKey('raw',cek,'AES-GCM',false,['encrypt']),cat(enc.encode(text),new Uint8Array([2]))));return cat(salt,new Uint8Array([0,0,16,0,65]),as,ct)}
async function one(env,s,m,ttl){const K=await keys(env),r=await fetch(s.e,{method:'POST',headers:{authorization:`vapid t=${await jwt(new URL(s.e).origin,K)}, k=${K.p}`,'content-encoding':'aes128gcm','content-type':'application/octet-stream',ttl:String(ttl),urgency:'high'},body:await seal(s,JSON.stringify(m))});return r.status}
/* إرسال لكل موبايلات الشخص، والعنوان الميت ينمسح */
async function to(env,id,m,ttl=3600){const v=await env.PUSH.get('s:'+id,'json');if(!v?.l?.length)return 0;let ok=0,dead=[];for(const s of v.l){const c=await one(env,s,m,ttl).catch(()=>0);if(c>=200&&c<300)ok++;else if(c===404||c===410)dead.push(s.e)}
 if(dead.length){const l=v.l.filter(s=>!dead.includes(s.e));if(l.length)await env.PUSH.put('s:'+id,JSON.stringify({l}),{metadata:v.m||{}});else await env.PUSH.delete('s:'+id)}return ok}
const GR={all:()=>true,c:m=>m.r==='c',cm:m=>m.r==='c'&&m.g==='m',cf:m=>m.r==='c'&&m.g==='f',d:m=>m.r==='d',df:m=>m.r==='d'&&m.g==='f',ag:m=>!!m.a};
/* نفس الإشعار ما يتكرر خلال ثواني */
async function once(k,s){try{const c=caches.default,u=new Request(SITE+'/api/_o/'+encodeURIComponent(k));if(await c.match(u))return false;await c.put(u,new Response('1',{headers:{'cache-control':'max-age='+s}}));return true}catch(e){return true}}
const iq=n=>Math.round(+n||0).toLocaleString('en-US')+' د.ع',tx=(v,n)=>String(v??'').replace(/[\u0000-\u001f\u200e\u200f\u202a-\u202e\u2066-\u2069]/g,' ').trim().slice(0,n),fst=v=>tx(v,60).split(' ')[0];
export async function onRequest({request:q,env}){
 if(q.method==='GET')return J(env.PUSH?{on:1,k:(await keys(env)).p}:{on:0});
 if(q.method!=='POST'||!env.PUSH)return J({},404);
 const o=q.headers.get('origin');if(o&&o!==new URL(q.url).origin)return J({},403);
 const tk=(q.headers.get('authorization')||'').replace(/^Bearer /,''),u=uidOf(tk);if(!u)return J({},401);
 let b;try{const t=await q.text();if(t.length>6000)return J({},413);b=JSON.parse(t)}catch(e){return J({},400)}
 const isA=async()=>{const r=await rd('admins/'+u,tk);return!!r},idk=v=>typeof v==='string'&&/^[A-Za-z0-9_-]{1,128}$/.test(v);
 try{
  if(b.a==='sub'){const e=String(b.e||'');let h='';try{const x=new URL(e);h=x.protocol==='https:'?x.hostname:''}catch(_){}if(!HOST.test(h)||e.length>900||un(b.p).length!==65||un(b.x).length!==16)return J({},400);
   const m=await rd('users/'+u,tk);if(!m||m.off)return J({},403);const d=m.role==='d'?await rd('drivers/'+u,tk):null,ag=await rd('agents/'+u,tk).catch(()=>null),ad=await isA().catch(()=>false),md={r:m.role==='d'?'d':'c',g:m.g==='f'||d?.fem?'f':'m',...(ag?.on?{a:1}:{})};
   const v=await env.PUSH.get('s:'+u,'json'),l=[{e,p:b.p,a:b.x},...(v?.l||[]).filter(s=>s.e!==e)].slice(0,2);await env.PUSH.put('s:'+u,JSON.stringify({l,m:md}),{metadata:md});
   if(ad){const a=await env.PUSH.get('adm','json')||[];if(!a.includes(u))await env.PUSH.put('adm',JSON.stringify([...a,u].slice(-5)))}return J({ok:1})}
  if(b.a==='inbox'){const m=await rd('users/'+u,tk);if(!m)return J({},403);const d=m.role==='d'?await rd('drivers/'+u,tk):null,md={r:m.role==='d'?'d':'c',g:m.g==='f'||d?.fem?'f':'m',a:b.ag?1:0},l=await env.PUSH.get('casts','json')||[];return J({l:l.filter(x=>GR[x.g]?.(md)).map(({t,b,k})=>({t,b,k}))})}
  // من هنا: لازم الحساب يكون حقيقي، والقراءة نفسها تثبته
  if(b.a==='unsub'){if(!await rd('users/'+u,tk))return J({},403);const v=await env.PUSH.get('s:'+u,'json'),l=(v?.l||[]).filter(s=>s.e!==b.e);if(l.length)await env.PUSH.put('s:'+u,JSON.stringify({l,m:v.m}),{metadata:v.m});else await env.PUSH.delete('s:'+u);return J({ok:1})}
  /* تجربة: الشخص يدز لنفسه، ويرجعله سبب الفشل بالضبط */
  if(b.a==='test'){if(!await rd('users/'+u,tk))return J({},403);const v=await env.PUSH.get('s:'+u,'json');if(!v?.l?.length)return J({l:[],w:'empty'});if(!await once('test'+u,5))return J({l:[],w:'wait'});const l=[];for(const s of v.l){let h='';try{h=new URL(s.e).hostname;const K=await keys(env),r=await fetch(s.e,{method:'POST',headers:{authorization:`vapid t=${await jwt(new URL(s.e).origin,K)}, k=${K.p}`,'content-encoding':'aes128gcm','content-type':'application/octet-stream',ttl:'300',urgency:'high'},body:await seal(s,JSON.stringify({t:'الإشعارات شغالة',b:'هاي تجربة من تكسي بنات النجف.',g:'test'}))});l.push({h,c:r.status,x:tx(await r.text().catch(()=>''),120),me:s.e===b.e})}catch(e){l.push({h,c:0,x:tx(e?.message||e,120),me:s.e===b.e})}}return J({l})}
  if(b.a==='can'){if(!await rd('users/'+u,tk))return J({},403);const l=(Array.isArray(b.l)?b.l:[]).filter(idk).slice(0,12),r=[];for(const i of l)if(await env.PUSH.get('s:'+i))r.push(i);return J({l:r})}
  if(b.a==='trip'&&idk(b.id)){const t=await rd('trips/'+b.id,tk);if(!t)return J({},404);const c=t.cust===u,d=t.offer===u,P=t.svc==='p',S=async(id,x,ttl)=>await once(`${u}.${b.id}.${b.ev}.${id}`,b.ev==='msg'?6:20)?to(env,id,x,ttl):0;
   if(b.ev==='new'&&c&&t.status==='search')return J({n:await S(t.offer,{t:P?'طلب توصيل غراض':'طلب تكسي جديد',b:`من ${tx(t.from?.n,40)} إلى ${tx(t.to?.n,40)}، ${iq(t.fare)}. افتحه حتى تقبل.`,g:'trip',s:1},60)});
   if(b.ev==='acc'&&d&&t.status==='acc')return J({n:await S(t.cust,{t:'السايق قبل طلبك',b:`${fst(t.drv?.name)} بالطريق إلك. ${tx(t.drv?.car,40)}`,g:'trip',s:1},600)});
   if(b.ev==='here'&&d&&t.status==='here')return J({n:await S(t.cust,{t:'وصل التكسي',b:'السايق بالباب. طابق رقم السيارة قبل ما تصعد.',g:'trip',s:1},600)});
   if(b.ev==='done'&&d&&t.status==='done')return J({n:await S(t.cust,{t:'خلصت الرحلة',b:`الأجرة ${iq(t.fare)}. قيّم السايق.`,g:'trip'},3600)});
   if(b.ev==='cancel'&&c&&t.status==='cancel')return J({n:await S(t.offer,{t:'الزبون لغى الطلب',b:`من ${tx(t.from?.n,40)} إلى ${tx(t.to?.n,40)}`,g:'trip'},600)});
   if(b.ev==='msg'&&(c||d)&&['acc','here'].includes(t.status)){const l=t.msgs?.at(-1);if(l?.w!==(c?'c':'d'))return J({n:0});return J({n:await S(c?t.offer:t.cust,{t:c?'رسالة من الزبون':'رسالة من السايق',b:'افتح التطبيق حتى تقراها.',g:'msg',s:1},600)})}
   return J({n:0})}
  if(b.a==='mv'&&idk(b.id)){const m=await rd('mv/'+b.id,tk);if(m?.fr!==u||Date.now()-m.at>3e5||!await once('mv'+b.id,300))return J({n:0});return J({n:await to(env,m.to,{t:m.k==='pp'?'وصلتك نقاط':'وصلك رصيد',b:`${m.k==='pp'?Math.round(m.v)+' نقطة':iq(m.v)} من ${fst(m.frn)}`,g:'mv'+b.id},86400)})}
  if(b.a==='bk'&&idk(b.id)){const k=await rd('bk/'+b.id,tk);if(!k||!await once(`bk${b.id}.${b.ev}.${u}`,30))return J({n:0});if(b.ev==='new'&&k.cust===u&&k.st==='new'&&k.drv)return J({n:await to(env,k.drv,{t:'حجز جديد باسمك',b:`من ${tx(k.from?.n,40)} إلى ${tx(k.to?.n,40)}، ${iq(k.fare)}`,g:'bk'},14400)});if(k.by===u&&k.st==='ok')return J({n:await to(env,k.cust,{t:b.ev==='sure'?'السايق أكد الموعد':'انقبل حجزك',b:`${fst(k.dv?.name)} راح يجيك بالموعد.`,g:'bk'},14400)});return J({n:0})}
  if(b.a==='sup'){if(b.to){if(!idk(b.to)||!await isA())return J({},403);return J({n:await to(env,b.to,{t:'رسالة من الإدارة',b:'افتح التطبيق حتى تقراها.',g:'sup',s:1},86400)})}
   const s=await rd('support/'+u,tk);if(s?.msgs?.at(-1)?.w!=='u'||!await once('sup'+u,20))return J({n:0});let n=0;for(const i of await env.PUSH.get('adm','json')||[])if(i!==u)n+=await to(env,i,{t:'رسالة جديدة للدعم',b:'من '+tx(s.name,40),g:'sup'+u,s:1},86400);return J({n})}
  if(b.a==='reg'){const d=await rd('drivers/'+u,tk);if(!d||d.ok!==0||!await once('reg'+u,3600))return J({n:0});let n=0;for(const i of await env.PUSH.get('adm','json')||[])n+=await to(env,i,{t:'سايق جديد بانتظارك',b:tx(d.name,40)+'، '+tx(d.car,40),g:'reg'},86400);return J({n})}
  if(b.a==='count'){if(!await isA())return J({},403);const c=Object.fromEntries(Object.keys(GR).map(k=>[k,0]));let cur;do{const r=await env.PUSH.list({prefix:'s:',cursor:cur});for(const k of r.keys)for(const g in GR)if(GR[g](k.metadata||{}))c[g]++;cur=r.list_complete?null:r.cursor}while(cur);return J({c,l:(await env.PUSH.get('casts','json')||[]).slice(0,10)})}
  /* إعلان الإدارة: ينرسل على دفعات، والتطبيق يكمل من وين وصل */
  if(b.a==='cast'){if(!await isA())return J({},403);const t=tx(b.t,60),x=tx(b.b,300);if(!t||!x||!GR[b.g])return J({},400);if(!b.cur){const l=await env.PUSH.get('casts','json')||[];await env.PUSH.put('casts',JSON.stringify([{t,b:x,g:b.g,k:Date.now()},...l].slice(0,30)))}
   const r=await env.PUSH.list({prefix:'s:',limit:12,...(b.cur?{cursor:String(b.cur)}:{})}),l=r.keys.filter(k=>GR[b.g](k.metadata||{})&&k.name!=='s:'+u);const n=(await Promise.all(l.map(k=>to(env,k.name.slice(2),{t,b:x,g:'cast'},86400).catch(()=>0)))).filter(Boolean).length;return J({n,cur:r.list_complete?null:r.cursor})}
  if(b.a==='castdel'){if(!await isA())return J({},403);const l=await env.PUSH.get('casts','json')||[];await env.PUSH.put('casts',JSON.stringify(l.filter(q=>q.k!==b.k)));return J({ok:1})}
  return J({},400)
 }catch(e){return J({},e?.s||500)}}
