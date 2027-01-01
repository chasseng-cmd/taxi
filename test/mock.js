// in-memory stand-in for Firebase, shared between tabs through localStorage
const load=()=>JSON.parse(localStorage.db||'{}'),save=d=>{localStorage.db=JSON.stringify(d);fire()};const Ls=new Set(),fire=()=>Ls.forEach(f=>f());addEventListener('storage',fire);
export class Timestamp{constructor(m){this.m=m}toMillis(){return this.m}static fromMillis(m){return new Timestamp(m)}}
const enc=v=>v instanceof Timestamp?{__t:v.m}:v&&v.__now?{__t:Date.now()}:Array.isArray(v)?v.map(enc):v&&typeof v=='object'?Object.fromEntries(Object.entries(v).map(([k,x])=>[k,enc(x)])):v;
const dec=v=>v&&v.__t!==undefined?new Timestamp(v.__t):Array.isArray(v)?v.map(dec):v&&typeof v=='object'?Object.fromEntries(Object.entries(v).map(([k,x])=>[k,dec(x)])):v;
export const initializeApp=()=>({}),getFirestore=()=>({}),serverTimestamp=()=>({__now:1}),arrayUnion=x=>({__u:x});
export const doc=(d,...p)=>{if(d.c&&!p.length)p=[d.c,Math.random().toString(36).slice(2)];return{p:p.join('/'),path:p.join('/'),id:p.at(-1)}},collection=(d,c)=>({c,w:[]}),where=(...w)=>w,query=(q,...w)=>({c:q.c,w:[...q.w,...w]});
const snap=(p,v)=>({id:p.split('/').at(-1),exists:()=>v!==undefined,data:()=>dec(v)});
const val=v=>v instanceof Timestamp?v.m:v;
const run=q=>({docs:Object.entries(load()).filter(([k])=>k.split('/')[0]===q.c).filter(([k,v])=>q.w.every(([f,o,x])=>{const a=val(dec(v)[f]),b=val(x);return o==='=='?a===b:o==='in'?b.includes(a):o==='>='?a>=b:o==='<'?a<b:a>b})).map(([k,v])=>snap(k,v))});
export const getDoc=async r=>snap(r.p,load()[r.p]),getDocs=async q=>run(q),setDoc=async(r,v,o)=>{const d=load(),p=o?.merge?d[r.p]||{}:{};const w={...p};for(const k in v)w[k]=v[k]&&v[k].__i?(p[k]||0)+v[k].__i:enc(v[k]);d[r.p]=w;save(d)},increment=n=>({__i:n}),addDoc=async(c,v)=>setDoc({p:c.c+'/'+Math.random().toString(36).slice(2)},v),deleteDoc=async r=>{const d=load();delete d[r.p];save(d)};
export const updateDoc=async(r,v)=>{const d=load();for(const k in v)d[r.p][k]=v[k]?.__u?[...d[r.p][k],v[k].__u]:enc(v[k]);save(d)};
export const onSnapshot=(q,f)=>{let last;const g=()=>{const s=q.p?snap(q.p,load()[q.p]):run(q),j=q.p?JSON.stringify(load()[q.p]):JSON.stringify(s.docs.map(x=>[x.id,enc(x.data())]));if(j!==last){last=j;f(s)}};last=0;setTimeout(g);Ls.add(g);return()=>Ls.delete(g)};
export const runTransaction=async(_,f)=>{const o=[];await f({get:getDoc,update:(r,v)=>o.push([0,r,v]),set:(r,v)=>o.push([1,r,v])});const d=load();for(const [k,r,v] of o){if(k)d[r.p]=enc(v);else for(const q in v)d[r.p][q]=v[q]?.__u?[...d[r.p][q],v[q].__u]:enc(v[q])}save(d)};
let cb;const A={};export const getAuth=()=>A,onAuthStateChanged=(a,f)=>{cb=f;const u=sessionStorage.u;A.currentUser=u?{uid:u}:null;setTimeout(()=>f(A.currentUser))};
const PW=()=>JSON.parse(localStorage.pw||'{}'),setPW=o=>localStorage.pw=JSON.stringify(o);
const go=m=>{const u={uid:'u'+m.slice(0,11),email:m};sessionStorage.u=u.uid;A.currentUser=u;cb(u);return{user:u}};
export const createUserWithEmailAndPassword=async(a,m,p)=>{const o=PW();if(o[m])throw{code:'auth/email-already-in-use'};o[m]=p;setPW(o);return go(m)},signInWithEmailAndPassword=async(a,m,p)=>{if(PW()[m]!==p)throw{code:'auth/invalid-credential'};return go(m)},signOut=async()=>{delete sessionStorage.u;cb(null)};

export const EmailAuthProvider={credential:(e,p)=>p},updatePassword=async(u,n)=>{const o=PW();for(const k in o)if(u.uid==='u'+k.slice(0,11))o[k]=n;setPW(o)},reauthenticateWithCredential=async(u,p)=>{const o=PW(),k=Object.keys(o).find(k=>u.uid==='u'+k.slice(0,11));if(p!==o[k])throw{code:'auth/invalid-credential'}},deleteUser=async u=>{const o=PW();for(const k in o)if(u.uid==='u'+k.slice(0,11))delete o[k];setPW(o);delete sessionStorage.u};
