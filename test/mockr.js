// in-memory stand-in for Firebase, shared between tabs through localStorage
import{parse,check,TS as RTS}from 'https://app.test/rules.mjs';let NOW=0;const ROOT=parse(await(await fetch('https://app.test/rules.txt')).text());
const rv=v=>v&&v.__t!==undefined?new RTS(v.__t):Array.isArray(v)?v.map(rv):v&&typeof v=='object'?Object.fromEntries(Object.entries(v).map(([k,x])=>[k,rv(x)])):v;
const cu=()=>{const id=sessionStorage.u;if(!id)return[null,''];const k=Object.keys(PW()).find(k=>id==='u'+k.slice(0,11));return[id,k||'']};
const deny=(p,op,why)=>{const s=cu()[0]+' '+op+' '+p+' :: '+why;(window.__deny??=[]).push(s);const e=new Error('Missing or insufficient permissions. '+s);e.code='permission-denied';return e};
/* w: [path, op, fn(before)->after] — كلها سوه */
const commit=w=>{NOW=Date.now();const b=load(),a=load(),ops=[];for(const[p,k,f]of w){if(k==='up'&&a[p]===undefined){const e=new Error('missing '+p);e.code='not-found';throw e}const n=f?f(a[p]):undefined;if(k==='del')delete a[p];else a[p]=n;ops.push([p,k==='del'?'delete':b[p]===undefined?'create':'update'])}
 const B=Object.fromEntries(Object.entries(b).map(([k,v])=>[k,rv(v)])),A2=Object.fromEntries(Object.entries(a).map(([k,v])=>[k,rv(v)])),[uid,email]=cu();for(const[p,op]of ops){const r=check(ROOT,{path:p,op,uid,email,before:B,after:A2,now:NOW,auth:+(sessionStorage.at||0)});if(!r.ok)throw deny(p,op,r.why)}NOW=0;save(a)};
const canRd=(p,op)=>{const B=Object.fromEntries(Object.entries(load()).map(([k,v])=>[k,rv(v)])),[uid,email]=cu();return check(ROOT,{path:p,op,uid,email,before:B,after:B,now:Date.now()})};
const mk=v=>o=>{const w={...o};for(const k in v)w[k]=v[k]?.__u?[...w[k],v[k].__u]:v[k]?.__i?(w[k]||0)+v[k].__i:enc(v[k]);return w};
const load=()=>JSON.parse(localStorage.db||'{}'),save=d=>{localStorage.db=JSON.stringify(d);fire()};const Ls=new Set(),fire=()=>Ls.forEach(f=>f());addEventListener('storage',fire);
export class Timestamp{constructor(m){this.m=m}toMillis(){return this.m}static fromMillis(m){return new Timestamp(m)}}
const enc=v=>v instanceof Timestamp?{__t:v.m}:v&&v.__now?{__t:NOW||Date.now()}:Array.isArray(v)?v.map(enc):v&&typeof v=='object'?Object.fromEntries(Object.entries(v).map(([k,x])=>[k,enc(x)])):v;
const dec=v=>v&&v.__t!==undefined?new Timestamp(v.__t):Array.isArray(v)?v.map(dec):v&&typeof v=='object'?Object.fromEntries(Object.entries(v).map(([k,x])=>[k,dec(x)])):v;
export const initializeApp=()=>({}),getFirestore=()=>({}),serverTimestamp=()=>({__now:1}),arrayUnion=x=>({__u:x});
export const doc=(d,...p)=>{if(d.c&&!p.length)p=[d.c,Math.random().toString(36).slice(2)];return{p:p.join('/'),path:p.join('/'),id:p.at(-1)}},collection=(d,c)=>({c,w:[]}),where=(...w)=>w,query=(q,...w)=>({c:q.c,w:[...q.w,...w]});
const snap=(p,v)=>({id:p.split('/').at(-1),exists:()=>v!==undefined,data:()=>dec(v)});
const val=v=>v instanceof Timestamp?v.m:v;
const run=q=>({docs:Object.entries(load()).filter(([k])=>k.split('/')[0]===q.c).filter(([k,v])=>q.w.every(([f,o,x])=>{const a=val(dec(v)[f]),b=val(x);return o==='=='?a===b:o==='in'?b.includes(a):o==='>='?a>=b:o==='<'?a<b:a>b})).map(([k,v])=>snap(k,v))});
/* نت ضعيف أو مقطوع: netms تأخير، netoff مقطوع (الكتابة العادية تنتظر، والعملية الكاملة تفشل)، netlost: وصلت وانقطع الرد */
const nap=ms=>new Promise(r=>setTimeout(r,ms)),net=async tx=>{const ms=+(localStorage.netms||0);if(ms)await nap(ms);if(localStorage.netoff){if(tx)throw Object.assign(new Error('offline'),{code:'unavailable'});while(localStorage.netoff)await nap(100)}},lost=()=>{if(localStorage.netlost){delete localStorage.netlost;throw Object.assign(new Error('lost'),{code:'unavailable'})}};
export const getDoc=async r=>{if(localStorage.netms||localStorage.netoff)await net(true);const q=canRd(r.p,'get');if(!q.ok)throw deny(r.p,'get',q.why);return snap(r.p,load()[r.p])},getDocs=async q=>{const s=run(q);const L=s.docs.length?s.docs.map(d=>q.c+'/'+d.id):[];for(const p of L){const r=canRd(p,'list');if(!r.ok)throw deny(p,'list',r.why)}return s},setDoc=async(r,v,o)=>(await net(),commit([[r.p,'set',b=>mk(v)(o?.merge?b||{}:{})]])),increment=n=>({__i:n}),addDoc=async(c,v)=>setDoc({p:c.c+'/'+Math.random().toString(36).slice(2)},v),deleteDoc=async r=>commit([[r.p,'del']]),updateDoc=async(r,v)=>(await net(),commit([[r.p,'up',mk(v)]]));
export const onSnapshot=(q,f)=>{let last;const g=()=>{const s=q.p?snap(q.p,load()[q.p]):run(q),j=q.p?JSON.stringify(load()[q.p]):JSON.stringify(s.docs.map(x=>[x.id,enc(x.data())]));if(j!==last){last=j;f(s)}};last=0;setTimeout(g);Ls.add(g);return()=>Ls.delete(g)};
export const runTransaction=async(_,f)=>{await net(true);const o=[],r=await f({get:getDoc,update:(r,v)=>o.push([r.p,'up',mk(v)]),set:(r,v,m)=>o.push([r.p,'set',b=>mk(v)(m?.merge?b||{}:{})]),delete:r=>o.push([r.p,'del'])});commit(o);lost();return r};
let cb;const A={};export const getAuth=()=>A,onAuthStateChanged=(a,f)=>{cb=f;const u=sessionStorage.u;A.currentUser=u?{uid:u}:null;setTimeout(()=>f(A.currentUser))};
const PW=()=>JSON.parse(localStorage.pw||'{}'),setPW=o=>localStorage.pw=JSON.stringify(o);
const go=m=>{const u={uid:'u'+m.slice(0,11),email:m};sessionStorage.u=u.uid;A.currentUser=u;cb(u);return{user:u}};
export const createUserWithEmailAndPassword=async(a,m,p)=>{const o=PW();if(o[m])throw{code:'auth/email-already-in-use'};o[m]=p;setPW(o);return go(m)},signInWithEmailAndPassword=async(a,m,p)=>{if(PW()[m]!==p)throw{code:'auth/invalid-credential'};return go(m)},signOut=async a=>{if(a&&a!==A)return;delete sessionStorage.u;cb(null)};

export const EmailAuthProvider={credential:(e,p)=>p},updatePassword=async(u,n)=>{const o=PW();for(const k in o)if(u.uid==='u'+k.slice(0,11))o[k]=n;setPW(o)},reauthenticateWithCredential=async(u,p)=>{const o=PW(),k=Object.keys(o).find(k=>u.uid==='u'+k.slice(0,11));if(p!==o[k])throw{code:'auth/invalid-credential'};sessionStorage.at=Math.floor(Date.now()/1000)},deleteUser=async u=>{const o=PW();for(const k in o)if(u.uid==='u'+k.slice(0,11))delete o[k];setPW(o);delete sessionStorage.u};

/* كوكل وهمي للفحص */
const GL=()=>JSON.parse(localStorage.gl||'{}');export class GoogleAuthProvider{setCustomParameters(){}addScope(s){this.s=s}static credentialFromResult(){return{accessToken:'TKN'}}}
const pd=()=>Object.values(GL()).includes(A.currentUser?.uid)?[{providerId:'google.com'}]:[];for(const o of[A])Object.defineProperty(o,'__',{value:1});
setInterval(()=>{const c=A.currentUser;if(c&&!c.getIdToken)Object.defineProperty(c,'getIdToken',{value:async()=>c.uid})},5);const fix=()=>{if(A.currentUser&&!('providerData'in A.currentUser))Object.defineProperty(A.currentUser,'providerData',{get:pd})};setInterval(fix,50);
export const linkWithPopup=async()=>{const g=GL();if(g[window.__gm])throw{code:'auth/credential-already-in-use'};g[window.__gm]=A.currentUser.uid;localStorage.gl=JSON.stringify(g)},unlink=async u=>{const g=GL();for(const k in g)if(g[k]===u.uid)delete g[k];localStorage.gl=JSON.stringify(g)};
export const signInWithPopup=async(a,p)=>{if(p.s)return{user:{uid:'tmp'}};const id=GL()[window.__gm];if(!id)return{user:{uid:'new-g'},isNew:true};sessionStorage.u=id;A.currentUser={uid:id,email:Object.keys(PW()).find(k=>id==='u'+k.slice(0,11))};cb(A.currentUser);return{user:A.currentUser}},getAdditionalUserInfo=r=>({isNewUser:!!r.isNew});
export const initializeAuth=()=>({}),inMemoryPersistence={},browserPopupRedirectResolver={};
