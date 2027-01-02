/* قاعدة البيانات من السيرفر: قراءة وكتابة بعملية وحدة. ما يعرف وين شغال: ينطوه العنوان ورمز الدخول بس */
export class TS{constructor(m){this.ms=m}toMillis(){return this.ms}}
export const NOW={now:1};
const dec=v=>v===undefined||'nullValue'in v?null:'stringValue'in v?v.stringValue:'integerValue'in v?+v.integerValue:'doubleValue'in v?+v.doubleValue:'booleanValue'in v?v.booleanValue:'timestampValue'in v?new TS(Date.parse(v.timestampValue)):'mapValue'in v?map(v.mapValue.fields):'arrayValue'in v?(v.arrayValue.values||[]).map(dec):null;
const map=f=>Object.fromEntries(Object.entries(f||{}).map(([k,v])=>[k,dec(v)]));
const enc=v=>v===null||v===undefined?{nullValue:null}:v instanceof TS?{timestampValue:new Date(v.ms).toISOString()}:typeof v==='boolean'?{booleanValue:v}:typeof v==='number'?(Number.isSafeInteger(v)?{integerValue:String(v)}:{doubleValue:v}):typeof v==='string'?{stringValue:v}:Array.isArray(v)?{arrayValue:{values:v.map(enc)}}:{mapValue:{fields:fields(v)}};
const fields=o=>Object.fromEntries(Object.entries(o).filter(([,v])=>v!==undefined).map(([k,v])=>[k,enc(v)]));
const fp=k=>/^[A-Za-z_]\w*$/.test(k)?k:'`'+k.replace(/[`\\]/g,'\\$&')+'`';
export const fail=(code,x)=>Object.assign(new Error(code),{code,...x});
export const okId=v=>typeof v==='string'&&/^[A-Za-z0-9_-]{1,128}$/.test(v);
export class Store{
 /* base: https://firestore.googleapis.com/v1، root: projects/…/documents، token: دالة ترجع الرمز */
 constructor({base,root,token}){Object.assign(this,{base,root,token})}
 async call(m,body){let r;for(let i=0;;i++){try{r=await fetch(`${this.base}/${this.root}:${m}`,{method:'POST',headers:{authorization:'Bearer '+await this.token(),'content-type':'application/json'},body:JSON.stringify(body)})}catch(e){if(i<1&&m!=='commit')continue;throw fail('net')}if(r.status>=500&&i<1&&m!=='commit')continue;break}
  const t=await r.text();let j;try{j=JSON.parse(t)}catch(e){j={}}if(!r.ok){const s=(Array.isArray(j)?j[0]:j)?.error?.status||'';throw fail(s==='ABORTED'?'retry':s==='ALREADY_EXISTS'?'dup':s==='NOT_FOUND'||s==='FAILED_PRECONDITION'?'gone':'srv',{s:r.status,w:s})}return j}
 name(p){return this.root+'/'+p}
 async get(p){const[j]=await this.call('batchGet',{documents:[this.name(p)]});return j?.found?map(j.found.fields):null}
 /* f ترجع النتيجة. إذا فشلت وعندها كتابة «فشل» (محاولة رقم سري)، تنكتب هي بس */
 async tx(f){for(let n=0;;n++){const x=new Tx(this);try{const r=await f(x);await x.commit();return r}catch(e){if(e.code==='retry'&&n<5){await x.undo();await new Promise(z=>setTimeout(z,40*2**n+Math.random()*60));continue}if(e.keep){x.w=new Map([[e.keep[0],{k:'up',d:e.keep[1]}]]);try{await x.commit()}catch(q){if(q.code==='retry'&&n<5)continue;throw q}}else await x.undo();throw e}}}}
class Tx{
 constructor(s){this.s=s;this.c=new Map();this.w=new Map();this.id=''}
 async all(...ps){const q=[...new Set(ps)].filter(p=>!this.c.has(p));if(q.length){const l=await this.s.call('batchGet',{documents:q.map(p=>this.s.name(p)),...(this.id?{transaction:this.id}:{newTransaction:{readWrite:{}}})});for(const j of l){if(j.transaction)this.id=j.transaction;const n=j.found?.name||j.missing;if(n)this.c.set(n.slice(this.s.root.length+1),j.found?map(j.found.fields):null)}}return ps.map(p=>this.c.get(p)??null)}
 async get(p){return(await this.all(p))[0]}
 up(p,d){const o=this.w.get(p);this.w.set(p,o?{...o,d:{...o.d,...d}}:{k:'up',d})}
 add(p,d){if(this.w.has(p))throw fail('srv');this.w.set(p,{k:'add',d})}
 put(p,d){this.w.set(p,{k:'put',d})}
 del(p){this.w.set(p,{k:'del'})}
 async commit(){const writes=[...this.w].map(([p,{k,d}])=>{const name=this.s.name(p);if(k==='del')return{delete:name};const a={},t=[];for(const[f,v]of Object.entries(d))if(v===NOW)t.push({fieldPath:fp(f),setToServerValue:'REQUEST_TIME'});else if(v!==undefined)a[f]=v;return{update:{name,fields:fields(a)},...(k==='up'?{updateMask:{fieldPaths:Object.keys(a).map(fp)},currentDocument:{exists:true}}:k==='add'?{currentDocument:{exists:false}}:{}),...(t.length?{updateTransforms:t}:{})}});
  if(!writes.length)return this.undo();await this.s.call('commit',{writes,...(this.id?{transaction:this.id}:{})})}
 async undo(){if(this.id){const transaction=this.id;this.id='';await this.s.call('rollback',{transaction}).catch(()=>{})}}
}
