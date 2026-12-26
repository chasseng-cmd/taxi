/* قاعدة بيانات تجريبية: كل شاشة عندها نسخة، والصفحة الأم توزع التغييرات بينهم */
let db={},cur=null,cb=null;const Ls=new Set(),fire=()=>Ls.forEach(f=>f()),load=()=>JSON.parse(JSON.stringify(db));
const ID={c:location.search==='?m'?'u07701110003':'u07701110001',d:'u07702220001',a:'u07700000000'},ROLE=window.name||'c';
const save=n=>{const ch={};for(const k of new Set([...Object.keys(n),...Object.keys(db)]))if(JSON.stringify(n[k])!==JSON.stringify(db[k]))ch[k]=n[k]??null;db=n;fire();parent.postMessage({demo:'patch',ch},'*')};
await new Promise(ok=>{addEventListener('message',e=>{if(e.source!==parent)return;const m=e.data||{};if(m.demo==='db'){db=m.db;ok()}else if(m.demo==='patch'){for(const k in m.ch)m.ch[k]===null?delete db[k]:db[k]=m.ch[k];fire()}else if(m.demo==='show')dispatchEvent(new Event('resize'))});parent.postMessage({demo:'hello'},'*')});
export class Timestamp{constructor(m){this.m=m}toMillis(){return this.m}valueOf(){return this.m}static fromMillis(m){return new Timestamp(m)}}
const enc=v=>v instanceof Timestamp?{__t:v.m}:v&&v.__now?{__t:Date.now()}:Array.isArray(v)?v.map(enc):v&&typeof v=='object'?Object.fromEntries(Object.entries(v).map(([k,x])=>[k,enc(x)])):v;
const dec=v=>v&&v.__t!==undefined?new Timestamp(v.__t):Array.isArray(v)?v.map(dec):v&&typeof v=='object'?Object.fromEntries(Object.entries(v).map(([k,x])=>[k,dec(x)])):v;
export const initializeApp=()=>({}),getFirestore=()=>({}),serverTimestamp=()=>({__now:1}),arrayUnion=x=>({__u:x});
export const doc=(d,...p)=>{if(d.c&&!p.length)p=[d.c,Math.random().toString(36).slice(2)];return{p:p.join('/'),id:p.at(-1)}},collection=(d,c)=>({c,w:[]}),where=(...w)=>w,query=(q,...w)=>({c:q.c,w:[...q.w,...w]});
const snap=(p,v)=>({id:p.split('/').at(-1),exists:()=>v!==undefined,data:()=>dec(v)}),val=v=>v instanceof Timestamp?v.m:v;
const run=q=>({docs:Object.entries(load()).filter(([k])=>k.split('/')[0]===q.c).filter(([k,v])=>q.w.every(([f,o,x])=>{const a=val(dec(v)[f]),b=val(x);return o==='=='?a===b:o==='in'?b.includes(a):o==='>='?a>=b:o==='<'?a<b:a>b})).map(([k,v])=>snap(k,v))});
const put=(d,r,v)=>{for(const k in v)d[r.p][k]=v[k]?.__u?[...(d[r.p][k]||[]),enc(v[k].__u)]:enc(v[k])};
export const getDoc=async r=>snap(r.p,load()[r.p]),getDocs=async q=>run(q),setDoc=async(r,v,o)=>{const d=load(),p=o?.merge?d[r.p]||{}:{};const w={...p};for(const k in v)w[k]=v[k]&&v[k].__i?(p[k]||0)+v[k].__i:enc(v[k]);d[r.p]=w;save(d)},increment=n=>({__i:n}),addDoc=async(c,v)=>setDoc(doc(c),v),deleteDoc=async r=>{const d=load();delete d[r.p];save(d)},updateDoc=async(r,v)=>{const d=load();if(!d[r.p])throw{code:'not-found'};put(d,r,v);save(d)};
export const onSnapshot=(q,f)=>{let last=0;const g=()=>{const s=q.p?snap(q.p,load()[q.p]):run(q),j=q.p?JSON.stringify(db[q.p]):JSON.stringify(s.docs.map(x=>[x.id,enc(x.data())]));if(j!==last){last=j;f(s)}};setTimeout(g);Ls.add(g);return()=>Ls.delete(g)};
export const runTransaction=async(_,f)=>{const o=[];await f({get:getDoc,update:(r,v)=>o.push([0,r,v]),set:(r,v)=>o.push([1,r,v])});const d=load();for(const[k,r,v]of o)if(k)d[r.p]=enc(v);else put(d,r,v);save(d)};
/* الدخول: كل شاشة تدخل وحدها بحسابها التجريبي */
const A={currentUser:{uid:ID[ROLE]}},pw={};cur=A.currentUser;
const go=m=>{A.currentUser={uid:'u'+m.slice(0,11),email:m};cb(A.currentUser);return{user:A.currentUser}};
export const getAuth=()=>A,onAuthStateChanged=(a,f)=>{cb=f;setTimeout(()=>f(A.currentUser))},createUserWithEmailAndPassword=async(a,m,p)=>{if(pw[m]||db['users/u'+m.slice(0,11)])throw{code:'auth/email-already-in-use'};pw[m]=p;return go(m)},signInWithEmailAndPassword=async(a,m,p)=>{if(pw[m]!==p&&!(db['users/u'+m.slice(0,11)]&&!pw[m]))throw{code:'auth/invalid-credential'};return go(m)},signOut=async()=>{A.currentUser=null;cb(null)};
export const EmailAuthProvider={credential:(e,p)=>p},reauthenticateWithCredential=async()=>{},updatePassword=async()=>{},deleteUser=async()=>{A.currentUser=null};
/* سيارة السايق تتحرك وحدها لمكان الزبون، وبعدها للوجهة */
if(ROLE==='d'){window.demoCar=[32.0135,44.3475];let path=[],pk='',det=0;addEventListener('message',e=>{if(e.source===parent&&e.data?.demo==='detour')det=24;if(e.source===parent&&e.data?.demo==='place'){window.demoCar=[...e.data.p];pk='';det=0}});
 setInterval(()=>{const e=Object.entries(db).find(([k,t])=>k.startsWith('trips/')&&t.offer===ID.d&&['acc','ride'].includes(t.status));if(!e)return;const t=e[1],g=t.status==='acc'?t.from.at:t.to.at;if(!g)return;const key=e[0]+t.status;if(pk!==key){pk=key;path=window.demoRoute(window.demoCar,g)}
  if(det>0){det--;const c=window.demoCar,x=c[0]-g[0],y=c[1]-g[1],q=Math.hypot(x,y)||1;window.demoCar=det>14?[c[0]+x/q*.0034-y/q*.0012,c[1]+y/q*.0034+x/q*.0012]:c;if(!det)path=window.demoRoute(window.demoCar,g);return}if(path.length)window.demoCar=path.splice(0,Math.min(2,path.length)).at(-1)},1500);
 const h=setInterval(()=>{const b=document.querySelector('[data-a=on]');if(b&&!b.disabled){clearInterval(h);b.click()}},400)}

if(ROLE==='c'){let was=false;setInterval(()=>{const b=document.querySelector('.offb');if(b&&!was){parent.postMessage({demo:'alert'},'*');scrollTo(0,Math.max(0,b.getBoundingClientRect().top+scrollY-innerHeight+b.offsetHeight+30))}was=!!b},500);addEventListener('message',e=>{if(e.source===parent&&e.data?.demo==='top')scrollTo(0,0)})}
