/* حساب الرصيد والتك كله هنا. الموبايل يطلب بس: السيرفر يقرا، يتأكد، يحسب، ويكتب الكل بعملية وحدة.
   كل عملية: async (x, a, c). x القراءة والكتابة، a الطلب، c صاحب الطلب {u الحساب، at وقت الدخول، now، cfg إعدادات الإدارة}.
   أسماء الوثائق والخانات نفس التطبيق، فالنسخ القديمة والسجلات تبقى تشتغل */
import{NOW,TS,fail,okId}from'./fs.js';
const N=v=>{const n=+v;return Number.isFinite(n)?n:0},S=v=>v==null?'':String(v),nm1=n=>S(n).split(' ')[0],int=v=>Number.isInteger(v)?v:NaN;
const rt=(c,k,d)=>{const v=c.cfg.rate?.[k];return v===undefined||v===null?d:N(v)},day=c=>Math.floor(c.now/864e5),ms=t=>t?.ms||0;
const need=(v,code='bad')=>{if(!v)throw fail(code)},amt=(v,lo=250,hi=50000)=>{const n=int(v);need(n>=lo&&n<=hi,'amt');return n};
const cut=t=>Math.floor(t.fare*N(t.com)/100),pre=t=>N(t.wl)>0||N(t.disc)>0,UNPAID=['no','claimed','cash'],owed=t=>t.fare-N(t.disc);
const take=(u,v)=>{const d=Math.min(N(u.cd),v);need(N(u.cb)>=v-d,'low');return{cb:N(u.cb)-(v-d),cd:N(u.cd)-d}};
const mvOn=(c,k)=>c.cfg.mvo?.all!==false&&c.cfg.mvo?.[k]!==false;
/* الرقم السري: ينفحص هنا، والغلط ينعد حتى إذا فشلت العملية. بعد ٥ ينقفل */
const pin=async(x,p,v,who)=>{need(typeof v==='string'&&/^\d{4}$/.test(v),'pin0');const q=await x.get(p);need(q&&/^\d{4}$/.test(S(q.c)),'nopin');const n=N(q.n);need(n<5,'lock');if(q.c!==v)throw fail('pin',{left:4-n,keep:[p,{n:n+1,g:'',by:who,at:NOW}]});x.up(p,{n:0,g:''})};
const user=async(x,c)=>{const u=await x.get('users/'+c.u);need(u&&u.off!==true,'off');return u};
const driver=async(x,id)=>{const d=await x.get('drivers/'+id);need(d&&d.ok===1,'off');return d};
const pinW=a=>/^(\d)\1{3}$/.test(a)||['1234','4321','0123'].includes(a);
const hav=(a,b)=>{const r=Math.PI/180,d=Math.sin((b[0]-a[0])*r/2)**2+Math.cos(a[0]*r)*Math.cos(b[0]*r)*Math.sin((b[1]-a[1])*r/2)**2;return 12742*Math.asin(Math.sqrt(d))};
const geo=p=>Array.isArray(p)&&p.length===2&&p.every(Number.isFinite)&&Math.abs(p[0])<=90&&Math.abs(p[1])<=180;
/* السعر: نفس فحص القواعد، من جدول الإدارة */
export const fareOk=(t,cfg)=>{const r=cfg.rate||{},p=cfg.fp,km=N(r.km);if(!p)return t.fare>=N(r.near??3000)-1000;if(!['s','e','v','l'].includes(t.kind)||S(t.label).length>200)return false;
 const f=S(t.label).startsWith('ذهاب وإياب')?(t.fare+125)*50/(100-N(r.rtD)):t.fare,a=p.g?.[t.from.n]||'',b=p.g?.[t.to.n]||'',k=a+'|'+b,nn=t.from.n+'|'+t.to.n,kk=N(p.k?.[t.kind]),L=hav(t.from.at,t.to.at);
 if('w'in p&&!(nn in(p.x||{}))&&k in p.w&&!(f-kk+N(p.u?.r)*.5+1>=N(p.u?.o)+L*N(p.u?.p)*.99))return false;
 const g=f-kk,v=p.x?.[nn]??p.m?.[k]??0;return!!a&&!!b&&g>=v&&(v>0||g>=(p.d?.[k]??p.f)&&g>=L*km*.9)};
/* أجرة اللي نزل قبل الوجهة، بالأمتار اللي انمشت m من الطريق r */
export const early=(t,cfg,m,r)=>{const q=(k,d)=>{const v=cfg.rate?.[k];return v==null?d:N(v)},u=Math.max(1,q('kmR',250)),o=q('kmO',1500),P=q('kmP',350),w=N(t.wx),f0=t.fare-w,g=m/1000,R=r/1000,km=/ كم/.test(S(t.label))&&!S(t.label).startsWith('ذهاب وإياب'),add=t.kind==='s'?0:Math.max(-1000,N(cfg.kp?.[t.kind])),v=km?Math.max(250,Math.round((o+P*g)/u)*u)+add:Math.round(f0*Math.min(1,g/Math.max(.1,R))/u)*u;return Math.round(Math.min(t.fare,Math.max(o,v)+w))};

export const OPS={
/* ===== الرحلة ===== */
/* طلب مدفوع مقدماً من الرصيد أو التك */
async order(x,a,c){need(okId(a.id)&&!/^m_/.test(a.id));const id=a.id,[old,u]=await x.all('trips/'+id,'users/'+c.u);if(old){need(old.cust===c.u,'dup');return{id,fare:old.fare}}need(u&&u.off!==true,'off');need(c.cfg.verOn===false||u.ver===u.phone||await x.get('admins/'+c.u),'ver');
 const q=a.t||{},pl=(p,n)=>{need(p&&typeof p.n==='string'&&p.n.length<=60&&geo(p.at));return{n:p.n,at:p.at,a:S(p.a).slice(0,120),...n}},t={cust:c.u,custName:u.name,custG:u.g,from:pl(q.from),to:pl(q.to,{ap:q.to?.ap===true}),note:S(q.note).slice(0,120),fare:int(q.fare),label:S(q.label).slice(0,200),want:['m','f'].includes(q.want)?q.want:'',kind:S(q.kind),com:rt(c,'com',0)};
 need(t.fare>=250&&t.fare<=1e6,'amt');need(fareOk(t,c.cfg),'fare');need(okId(q.offer)&&q.offer!==c.u);
 if(q.svc==='p'){const p=q.pi||{};Object.assign(t,{svc:'p',pi:{w:S(p.w).slice(0,160),sn:S(p.sn).slice(0,60),sp:S(p.sp).slice(0,15),rn:S(p.rn).slice(0,60),rp:S(p.rp).slice(0,15),by:p.by==='r'?'r':'s'}})}
 const cap=rt(c,'dsM',100),mx=cap<100?Math.floor(t.fare*t.com*cap/10000):t.fare,disc=a.tk===true?Math.min(Math.floor(N(u.bal)),mx):0,rs=t.fare-disc;let wl=0,wc=0;if(rs>0&&(a.tk!==true||N(u.cb)+N(u.cd)>=rs)){need(N(u.cb)+N(u.cd)>=rs,'low');wl=rs;wc=Math.min(N(u.cd),wl)}need(disc>0||wl>0,'low');
 x.add('trips/'+id,{...t,...(q.ph===true&&u.g==='m'?{custPhone:u.phone}:{}),pay:wl?'w':'c',paid:wl?'ok':'cash',...(wl?{wl}:{}),...(wc?{wc}:{}),...(disc?{disc}:{}),comp:false,status:'search',offer:q.offer,tried:[],code:S(1000+Math.floor(Math.random()*9000)),msgs:[],drv:null,dloc:null,rate:0,created:NOW});
 x.put('pins/'+id,{c:S(crypto.getRandomValues(new Uint32Array(1))[0]%1e4).padStart(4,'0'),u:c.u});x.up('users/'+c.u,{...(disc?{bal:N(u.bal)-disc}:{}),...(wl?{cb:N(u.cb)-wl+wc,cd:N(u.cd)-wc}:{}),last:id});return{id,wl,disc}},
async cancel(x,a,c){need(okId(a.id));const[t,u]=await x.all('trips/'+a.id,'users/'+c.u);need(t&&t.cust===c.u,'no');if(t.status==='cancel')return{ok:1};need(['search','rejected','none','acc','here'].includes(t.status),'gone');x.up('trips/'+a.id,{status:'cancel'});if(pre(t)){const wc=N(t.wc);x.up('users/'+c.u,{...(N(t.disc)?{bal:N(u.bal)+t.disc}:{}),...(N(t.wl)?{cb:N(u.cb)+t.wl-wc,cd:N(u.cd)+wc}:{})})}
 /* بدت وانلغت: نسبة السائق ترجعله */
 if(N(t.cp)>0){const d=await x.get('drivers/'+t.offer);if(d){x.up('drivers/'+t.offer,{cr:N(d.cr)+t.cp,sx:a.id});x.up('trips/'+a.id,{cp:0})}}return{ok:1}},
/* بداية الرحلة: نسبة التطبيق تنخصم. المدفوعة مقدماً تحتاج رمز الزبون، أو ضغطته «جاي» */
async start(x,a,c){need(okId(a.id));const[t,d]=await x.all('trips/'+a.id,'drivers/'+c.u);need(t&&t.offer===c.u&&d,'no');if(t.status==='ride')return{cp:N(t.cp)};need(t.status==='here','gone');const o={status:'ride',sr:NOW,...(t.nb?{nb:false}:{})};
 if(pre(t)&&t.ak!==true){const P='pins/'+a.id,p=await x.get(P);if(p){const n=N(p.n);need(n<5,'lock');if(S(a.pin)!==p.c)throw fail('code',{keep:[P,{n:n+1}]});o.pin=p.c}}
 const k=N(t.cp)>0?0:Math.max(0,cut(t)-N(t.disc));if(k>0){o.cp=k;x.up('drivers/'+c.u,{cr:N(d.cr)-k,sx:a.id})}x.up('trips/'+a.id,o);return{cp:k}},
async back(x,a,c){need(okId(a.id));const[t,d]=await x.all('trips/'+a.id,'drivers/'+c.u);need(t&&t.offer===c.u&&d,'no');need(t.nb===true&&N(t.cp)>0&&['here','cancel','none'].includes(t.status),'gone');x.up('trips/'+a.id,{cp:0});x.up('drivers/'+c.u,{cr:N(d.cr)+t.cp,sx:a.id});return{cp:t.cp}},
/* نهاية الرحلة. e: الزبون نزل قبل الوجهة، والأجرة تنحسب على اللي انمشى، والزيادة المدفوعة ترجعله */
async end(x,a,c){need(okId(a.id));const P='trips/'+a.id,[t0,d,me]=await x.all(P,'drivers/'+c.u,'users/'+c.u);need(t0&&t0.offer===c.u&&d,'no');if(t0.status==='done'||t0.status==='closed')return{fare:t0.fare,done:1};need(t0.status==='ride','gone');
 need(!pre(t0)||t0.inn===true||ms(t0.sr)>0&&ms(t0.sr)<c.now-18e4,'soon');const gm=Math.max(0,Math.round(N(a.gm))),rm=Math.max(0,Math.round(N(a.rm))),t={...t0},o={status:'done',...('gm'in a?{gm,rm}:{}),...(a.rw==='gps'?{rw:'gps'}:{})};
 if(a.e===true&&!('f0'in t0)){const f=early(t0,c.cfg,gm,rm);if(f<t0.fare){const wl=N(t0.wl),ds=N(t0.disc),b=Math.max(0,wl+ds-f),rb=Math.min(wl,b),rd=b-rb;Object.assign(o,{fare:f,f0:t0.fare,rw:'early',...(rb?{wl:wl-rb}:{}),...(rb&&N(t0.wc)>wl-rb?{wc:wl-rb}:{}),...(rd?{disc:ds-rd}:{}),...(b?{rf:b}:{}),...(N(t0.xf)>0?{xf:wl?Math.max(0,f-(wl+ds)):Math.min(N(t0.xf),f)}:{})});Object.assign(t,o);if(b){const u=await x.get('users/'+t0.cust);need(u,'gone');x.up('users/'+t0.cust,{...(rb?{cb:N(u.cb)+rb}:{}),...(rd?{bal:N(u.bal)+rd}:{}),rfx:a.id})}}else o.rw='early'}
 const dp=a.dp===true?Math.floor(Math.max(0,Math.min(N(me?.bal),cut(t)-N(t.disc)))):0,k=cut(t)-N(t.cp)-N(t.disc)-N(t.wl)-dp;if(dp){o.dp=dp;x.up('users/'+c.u,{bal:N(me.bal)-dp,last:a.id})}
 x.up(P,o);x.up('drivers/'+c.u,{cr:N(d.cr)-k,lt:a.id,nt:N(d.nt)+1});return{fare:t.fare,cut:k,dp,rf:N(o.rf)}},
/* ===== دفع الأجرة ===== */
/* من موبايل الزبون. السائق يستلمها بعملية «got» */
async fare(x,a,c){need(okId(a.id));const P='tcx/'+a.id,[t,o,u]=await x.all('trips/'+a.id,P,'users/'+c.u);need(t&&t.cust===c.u,'no');if(o&&['ok','paid'].includes(o.st)){need(o.u===c.u,'dup');return{v:o.v,tk:o.ser==='tk'}}need(t.status==='done'&&UNPAID.includes(t.paid)&&!o,'gone');const v=int(owed(t));need(v>0,'gone');await pin(x,'upin/'+c.u,a.pin,c.u);
 if(a.tk===true)need(N(u.bal)>=v,'low');x.add(P,{card:'',ser:a.tk===true?'tk':'',drv:t.offer,dn:t.drv.name,v,com:0,st:'ok',m:'',at:NOW,u:c.u});x.up('users/'+c.u,{...(a.tk===true?{bal:N(u.bal)-v}:take(u,v)),mx:a.id});return{v}},
async got(x,a,c){need(okId(a.id));const[o,d,t]=await x.all('tcx/'+a.id,'drivers/'+c.u,'trips/'+a.id);need(o&&o.drv===c.u&&d,'no');if(o.st==='paid')return{v:o.v,n:o.v-N(o.com)};need(o.st==='ok','gone');const n=o.v-N(o.com);x.up('tcx/'+a.id,{st:'paid',m:'a'});x.up('drivers/'+c.u,{cr:N(d.cr)+n,tx:a.id});if(t&&t.offer===c.u&&t.paid!=='ok')x.up('trips/'+a.id,{paid:'ok',pv:'w'});return{v:o.v,n}},
/* على موبايل السائق: برقم الزبون السري، أو بكارت مشوار الدائم ورقمه السري */
async dead(x,a,c){const{t,d,v}=await due(x,a,c),U='users/'+t.cust,u=await x.get(U);need(u,'no');await pin(x,'upin/'+t.cust,a.pin,c.u);if(a.tk===true)need(N(u.bal)>=v,'low');x.up(U,{...(a.tk===true?{bal:N(u.bal)-v}:take(u,v)),mx:a.id});return paid(x,a,c,t,d,v,{card:'',ser:a.tk===true?'tk':'',m:'p',u:t.cust})},
async card(x,a,c){need(okId(a.card));const{t,d,v}=await due(x,a,c),{k,out}=await cardOut(x,a.card,a.pin,v,c,a.id);need(k.u!==c.u,'self');await out();return paid(x,a,c,t,d,v,{card:a.card,ser:k.ser,m:'c',u:S(k.u)})},
/* ===== كارت الشحن (١٤ رقم). id بصمة الرمز */
async code(x,a,c){need(/^[0-9a-f]{64}$/.test(S(a.code)));const P='cards/'+a.code,[k,u]=await x.all(P,'users/'+c.u);need(k,'none');need(u&&u.off!==true,'off');if(a.id){/* السائق يكتب كارت الزبون على أجرة رحلته، والباقي لمحفظة الزبون */const{t,d,v}=await due(x,a,c);need(k.st==='new',k.st);need((k.kd||'c')==='c','kd'+k.kd);need(!k.ph,'ph');need(k.v>=v,'low');const q=await x.get('users/'+t.cust);need(q,'no');x.up(P,{st:'used',by:t.cust,name:t.custName,to:'c',ut:NOW,tr:a.id,dv:c.u});x.up('users/'+t.cust,{cd:N(q.cd)+k.v-v,gl:a.code});return{...paid(x,a,c,t,d,v,{card:'',ser:a.code,m:'k',u:t.cust}),left:k.v-v}}
 const dr=u.role==='d';if(k.st==='used'&&k.by===c.u)return{v:k.v,was:1};need(k.st==='new',k.st);need(!k.ph||k.ph===u.phone,'ph');need(!k.kd||k.kd===(dr?'d':'c'),'kd'+k.kd);x.up(P,{st:'used',by:c.u,name:u.name,to:dr?'d':'c',ut:NOW});if(dr){const d=await driver(x,c.u),ln=Math.min(N(d.ln),Math.max(0,N(d.cr)+k.v));x.up('drivers/'+c.u,{cr:N(d.cr)+k.v-ln,gl:a.code,...(ln?{ln:d.ln-ln}:{})});return{v:k.v,ln}}x.up('users/'+c.u,{cd:N(u.cd)+k.v,gl:a.code});return{v:k.v}},
/* ===== التحويل ===== */
/* لشخص: رصيد، أو تك إذا tk */
async send(x,a,c){need(/^m_[A-Za-z0-9]{8,40}$/.test(S(a.id))&&okId(a.to)&&a.to!==c.u);const P='mv/'+a.id,D='mvd/'+c.u+'_'+day(c),[o,u,r,dd]=await x.all(P,'users/'+c.u,'users/'+a.to,D);if(o){need(o.fr===c.u,'dup');return{v:o.v}}need(u&&u.off!==true,'off');need(r&&r.off!==true,'offr');const v=amt(a.v),fd=u.role==='d',td=r.role==='d',k=a.tk===true?'pp':(fd?'d':'c')+(td?'d':'c');need(mvOn(c,k),'sw');const s=N(dd?.s)+v;need(s<=rt(c,'mvD',25000),'day');
 const d=fd?await driver(x,c.u):null,e=td&&k!=='pp'?await driver(x,a.to):null;await pin(x,'upin/'+c.u,a.pin,c.u);
 if(k==='pp'){need(N(u.bal)>=v,'low');x.up('users/'+c.u,{bal:N(u.bal)-v,mx:a.id});x.up('users/'+a.to,{bal:N(r.bal)+v,rx:a.id})}else{if(fd){need(!N(d.ln),'ln');need(N(d.cr)-v>=rt(c,'crG',0),'low');x.up('drivers/'+c.u,{cr:N(d.cr)-v,mx:a.id})}else x.up('users/'+c.u,{...take(u,v),mx:a.id});if(td)x.up('drivers/'+a.to,{cr:N(e.cr)+v,tp:a.id});else{need(N(r.cb)+N(r.cd)+v<=rt(c,'cbM',50000),'max');x.up('users/'+a.to,{cb:N(r.cb)+v,rx:a.id})}}
 x.add(P,{fr:c.u,to:a.to,frn:fd?d.name:nm1(u.name),ton:e?e.name:nm1(r.name),v,k,at:NOW});x.put(D,{s,lx:a.id});return{v}},
/* المستلم يمسح كارت دائم، وصاحب الكارت يكتب رقمه السري */
async ct(x,a,c){need(/^m_[A-Za-z0-9]{8,40}$/.test(S(a.id))&&okId(a.card));const P='mv/'+a.id,[o,u]=await x.all(P,'users/'+c.u);if(o){need(o.to===c.u,'dup');return{v:o.v}}need(u&&u.off!==true,'off');need(mvOn(c,'ct'),'sw');const v=amt(a.v),dr=u.role==='d',d=dr?await driver(x,c.u):null;if(!dr)need(N(u.cb)+N(u.cd)+v<=rt(c,'cbM',50000),'max');const{k,out}=await cardOut(x,a.card,a.pin,v,c,a.id);need(S(k.u)!==c.u,'self');await out();
 if(dr)x.up('drivers/'+c.u,{cr:N(d.cr)+v,tp:a.id});else x.up('users/'+c.u,{cb:N(u.cb)+v,rx:a.id});x.add(P,{fr:S(k.u),to:c.u,frn:S(k.dn),ton:dr?d.name:nm1(u.name),v,k:'ct',card:a.card,at:NOW});return{v}},
/* رصيد كارته القديم ينتقل لحسابه */
async mvc(x,a,c){need(okId(a.card)&&okId(a.id));const[k,m,u,o]=await x.all('tc/'+a.card,'tcm/'+a.card,'users/'+c.u,'tcc/'+a.id);if(o&&o.by===c.u)return{v:-o.v};need(k&&k.u===c.u&&k.st!=='off'&&u&&u.off!==true,'no');const b=N(m?.bal);need(b>0,'gone');x.add('tcc/'+a.id,{card:a.card,ser:k.ser,v:-b,by:c.u,nm:u.name,at:NOW,k:'lk',cm:0,drv:c.u});x.up('tcm/'+a.card,{bal:0,lx:a.id});if(u.role==='d'){const d=await driver(x,c.u);x.up('drivers/'+c.u,{cr:N(d.cr)+b,tp:a.id})}else x.up('users/'+c.u,{cb:N(u.cb)+b,rx:a.id});return{v:b}},
async merge(x,a,c){const u=await user(x,c),v=N(u.cd);if(v>0)x.up('users/'+c.u,{cb:N(u.cb)+v,cd:0});return{v}},
/* دينار إلى تك */
async cv(x,a,c){need(okId(a.id));const[o,u]=await x.all('ledger/'+a.id,'users/'+c.u);if(o){need(o.uid===c.u,'dup');return{v:o.n}}need(u&&u.off!==true,'off');const v=amt(a.v,250,1e6);need(N(u.cb)>=v,'low');x.add('ledger/'+a.id,{uid:c.u,name:u.name,k:'cv',n:v,at:NOW});x.up('users/'+c.u,{cb:N(u.cb)-v,bal:N(u.bal)+v,gl:a.id});return{v}},
/* ===== هدايا ومكافآت ===== */
async gift(x,a,c){need(okId(a.id)&&/^07\d{9}$/.test(S(a.p)));const P='gifts/'+a.id,[o,u]=await x.all(P,'users/'+c.u);if(o){need(o.fr===c.u,'dup');return{v:o.amt}}need(u&&u.off!==true,'off');need(a.p!==u.phone,'self');const v=amt(a.v,1);need(N(u.bal)>=v,'low');x.add(P,{fr:c.u,name:u.name,toM:a.p+'@phone.banat-taxi.app',toP:a.p,amt:v,status:'new',by:'',at:NOW});x.up('users/'+c.u,{bal:N(u.bal)-v,gl:a.id});return{v}},
async gtake(x,a,c){need(okId(a.id));const P='gifts/'+a.id,[g,u]=await x.all(P,'users/'+c.u);need(g&&u&&u.off!==true,'no');const bk=a.back===true;need(bk?g.fr===c.u:g.toP===u.phone,'no');need(g.status==='new','gone');x.up(P,{status:bk?'back':'ok',by:c.u});if(g.k==='cr'){const d=await driver(x,c.u);x.up('drivers/'+c.u,{cr:N(d.cr)+g.amt,gl:a.id})}else x.up('users/'+c.u,{bal:N(u.bal)+g.amt,gl:a.id});return{v:g.amt,cr:g.k==='cr'}},
async redeem(x,a,c){need(okId(a.id)&&okId(a.of));const P='vouch/'+a.id,[o,u,q]=await x.all(P,'users/'+c.u,'promo/'+a.of);if(o){need(o.uid===c.u,'dup');return{code:o.code,v:o.pts}}need(u&&u.off!==true,'off');need(q&&q.k==='of'&&q.on===true&&Number.isInteger(q.pts)&&q.pts>0&&(!N(q.max)||N(q.n)<q.max),'gone');need(N(u.bal)>=q.pts,'low');const AB='ABCDEFGHJKLMNPQRSTUVWXYZ23456789',code=[...crypto.getRandomValues(new Uint8Array(6))].map(b=>AB[b%32]).join('');x.add(P,{uid:c.u,name:u.name,of:a.of,t:S(q.t),shop:S(q.shop),cat:S(q.cat),sm:S(q.sm),pts:q.pts,code,status:'new',at:NOW,end:new TS(c.now+30*864e5)});x.up('users/'+c.u,{bal:N(u.bal)-q.pts,gl:a.id});if(N(q.max)>0)x.up('promo/'+a.of,{n:N(q.n)+1,lv:a.id});return{code,v:q.pts}},
/* ===== سلفة السائق ===== */
async loan(x,a,c){const d=await driver(x,c.u),v=int(a.v);need(c.cfg.crOn&&d.lnoff!==true&&v>0&&v<=rt(c,'lnM',5000),'sw');need(!N(d.ln)&&N(d.nt)>=N(d.lnn)+rt(c,'lnN',10),'gone');x.up('drivers/'+c.u,{cr:N(d.cr)+v,ln:v,lnn:N(d.nt),lna:NOW,ltp:S(d.tp)});return{v}},
async repay(x,a,c){const d=await x.get('drivers/'+c.u);need(d,'no');const v=Math.min(N(d.ln),Math.max(0,N(d.cr)));if(v>0)x.up('drivers/'+c.u,{cr:d.cr-v,ln:d.ln-v,ltp:S(d.tp)});return{v}},
/* ===== الوكيل ===== */
/* يشحن شخص to، أو كارت card. الربح من نسبة الإدارة */
async agent(x,a,c){need(okId(a.id));const L='tcc/'+a.id,[o,g]=await x.all(L,'agents/'+c.u);if(o){need(o.by===c.u,'dup');return{v:o.v,cm:N(o.cm)}}need(g&&g.on===true,'no');const v=amt(a.v,250,500000);need(N(g.bal)>=v,'low');const b={v,by:c.u,nm:S(g.nm),at:NOW};let cm;
 if(a.card){need(okId(a.card));const[k,m]=await x.all('tc/'+a.card,'tcm/'+a.card);need(k&&k.st==='on'&&!k.u&&m,'no');need(N(m.bal)+v<=rt(c,'cbM',50000),'max');await pin(x,'upin/'+c.u,a.pin,c.u);cm=Math.floor(v*rt(c,'agC',2)/100);if(a.np!=null){need(/^\d{4}$/.test(S(a.np))&&!pinW(a.np)&&!N(m.bal),'weak');x.up('tcp/'+a.card,{c:a.np,n:0,g:''})}x.up('tcm/'+a.card,{bal:N(m.bal)+v,lx:a.id});x.add(L,{...b,card:a.card,ser:k.ser,cm,k:'ag'})}
 else{need(okId(a.to)&&a.to!==c.u);const r=await x.get('users/'+a.to);need(r&&r.off!==true,'offr');const td=r.role==='d',e=td?await driver(x,a.to):null;await pin(x,'upin/'+c.u,a.pin,c.u);cm=Math.floor(v*(td?rt(c,'agD',5):rt(c,'agC',2))/100);if(td){const ln=Math.min(N(e.ln),Math.max(0,N(e.cr)+v));x.up('drivers/'+a.to,{cr:N(e.cr)+v-ln,tp:a.id,...(ln?{ln:e.ln-ln}:{})})}else{need(N(r.cb)+N(r.cd)+v<=rt(c,'cbM',50000),'max');x.up('users/'+a.to,{cb:N(r.cb)+v,rx:a.id})}x.add(L,{...b,card:'',ser:'',drv:a.to,dn:td?e.name:nm1(r.name),cm,k:td?'dr':'cu'})}
 x.up('agents/'+c.u,{bal:N(g.bal)-v+cm,lx:a.id});return{v,cm}},
/* ===== الرقم السري ===== */
/* جديد: بالقديم، أو بعد دخول جديد بكلمة المرور (١٠ دقايق)، أو خلال يوم من تصفير الإدارة */
async pinset(x,a,c){const P='upin/'+c.u,[p,u]=await x.all(P,'users/'+c.u);need(u&&u.off!==true,'off');need(/^\d{4}$/.test(S(a.c)),'pin0');need(!pinW(a.c)&&!S(u.phone).endsWith(a.c),'weak');if(a.o!=null)await pin(x,P,a.o,c.u);else need(c.at>c.now/1000-600||p&&p.c===''&&ms(p.at)>c.now-864e5,'auth');x.put(P,{c:a.c,n:0,g:'',by:'',tr:'',at:NOW});return{ok:1}}
};
/* أجرة رحلة السائق اللي ما مدفوعة */
async function due(x,a,c){need(okId(a.id));const[t,d,o]=await x.all('trips/'+a.id,'drivers/'+c.u,'tcx/'+a.id);need(t&&t.offer===c.u&&d,'no');need(t.status==='done'&&UNPAID.includes(t.paid)&&(!o||o.st==='new'||o.st==='no'),'gone');const v=int(owed(t));need(v>0,'gone');return{t,d,v}}
function paid(x,a,c,t,d,v,o){x.put('tcx/'+a.id,{...o,drv:c.u,dn:t.drv.name,v,com:0,st:'paid',at:NOW});x.up('drivers/'+c.u,{cr:N(d.cr)+v,tx:a.id});x.up('trips/'+a.id,{paid:'ok',pv:'w'});return{v}}
/* خصم من كارت دائم: من الكارت نفسه إذا بدون صاحب، وإلا من رصيد صاحبه. بنفس حد اليوم */
async function cardOut(x,id,p,v,c,lx){const D='tcs/'+id+'_'+day(c),[k,m,q]=await x.all('tc/'+id,'tcm/'+id,D);need(k&&k.st==='on'&&k.np!==true,'card');const s=N(q?.s)+v;need(s<=(Number.isFinite(k.lim)?k.lim:rt(c,'tcD',10000)),'day');await pin(x,'tcp/'+id,p,c.u);
 return{k,out:async()=>{if(!k.u){need(N(m?.bal)>=v,'low');x.up('tcm/'+id,{bal:m.bal-v,lx})}else if(k.d){const o=await driver(x,k.u);need(!N(o.ln)&&N(o.cr)-v>=rt(c,'crG',0),'low');x.up('drivers/'+k.u,{cr:N(o.cr)-v,mx:lx})}else{const o=await x.get('users/'+k.u);need(o,'no');x.up('users/'+k.u,{...take(o,v),mx:lx})}x.put(D,{s,lx})}}}
/* تشغيل عملية: اسمها، الطلب، وصاحبه */
export async function run(store,op,a,c){const f=Object.hasOwn(OPS,op)&&OPS[op];if(!f)throw fail('bad');need(a&&typeof a==='object');if(c.cfg.stop===true&&!['cancel','end','back','got','repay','pinset'].includes(op))throw fail('stop');return store.tx(x=>f(x,a,c))}
