// جدول الأسعار: نفس دوال السعر من app.js، ضد القواعد
import{load,base,batch,trip,at,ts,T0}from'./lib.mjs';import fs from'fs';
const DIR=process.env.APP||'/home/claude/real/app/',R=load(DIR+'firestore.rules'),SRC=fs.readFileSync(DIR+'app.js','utf8'),L=SRC.split('\n');
const ln=k=>{const i=L.findIndex(x=>x.startsWith(k));if(i<0)throw Error('ما لگيت '+k);return i},blk=(a,b)=>L.slice(ln(a),ln(b)).join('\n');
const iq=n=>n+'',ar=n=>n+'',N=v=>Number.isFinite(+v)?+v:0,S=s=>String(s??'');
const mk=new Function('iq','ar','N','S',`const P=(n,z,far=false,at=null)=>({n,z,far,at});${blk('const DEF=','const PIC=')};let cfg=structuredClone(DEF);
const NJ=[32.0,44.34],hav=(a,b)=>{const r=Math.PI/180,h=Math.sin((b[0]-a[0])*r/2)**2+Math.cos(a[0]*r)*Math.cos(b[0]*r)*Math.sin((b[1]-a[1])*r/2)**2;return 12742*Math.asin(Math.sqrt(h))},farC=x=>!!x.at&&hav(x.at,NJ)>40;${L[ln('const KIND=')]}
${L[ln('const place=')]}
${L[ln('const fixN=')]}
const GEO=null;${L[ln('const kfO=')]}
${L[ln('const zoT=')]}
${blk('function fareFor(','function fare0(')}
return{DEF,set:c=>{cfg=c},cfg:()=>cfg,fareFor,fpMk,fpS,kadd,place}`)(iq,ar,N,S);
const bad=[];let n=0;const w=(o,x)=>({...o,...x}),B0=base();
const ok=(want,t,r)=>{n++;if(r.ok!==want){bad.push(t);console.log('✗',t,want?'انرفض':'نفذ!',(r.why||'').slice(0,300))}else if(!t.startsWith('.'))console.log('✓',t)};
const conf=(o={},rate={})=>{const c={...structuredClone(mk.DEF),...o};c.kmT=Object.fromEntries(['النجف',...c.places.map(p=>p.n)].map(n=>[n,true]));c.rate={...c.rate,com:15,...rate};mk.set(c);c.fp=mk.fpMk();return c},db=c=>w(B0,{'config/main':c});
const at0=[32,44.33],at1=[32.05,44.4],hav=(a,b)=>{const r=Math.PI/180,h=Math.sin((b[0]-a[0])*r/2)**2+Math.cos(a[0]*r)*Math.cos(b[0]*r)*Math.sin((b[1]-a[1])*r/2)**2;return 12742*Math.asin(Math.sqrt(h))};
const RT='ذهاب وإياب',price=(a,b,k,rt,km)=>{const f=mk.fareFor(mk.place(a),mk.place(b),{km},true),o=Math.max(250,f.f+mk.kadd(k));return rt?{f:Math.round(o*2*(1-N(mk.cfg().rate.rtD)/100)/250)*250,l:RT+'، '+f.l}:{f:o,l:f.l}};
const tr=(a,b,k,rt,o={},p=at1)=>{const q=price(a,b,k,rt,hav(at0,p)*1.3);return trip({from:{n:a,at:at0},to:{n:b,at:p},kind:k,fare:q.f,label:q.l,...o})};
const mkT=(D,t,u='C')=>batch(R,D,u,[['trips/T','set',t]]);
const EMU=!!process.env.EMU,step=EMU?37:1;
const all=(name,c)=>{const D=db(c),P=c.places.map(p=>p.n);let i=0;for(const a of P)for(const b of P)for(const k of['s','e','v'])for(const rt of[false,true]){if(i++%step)continue;const t=tr(a,b,k,rt);ok(true,`.${name} ${a}→${b} ${k}${rt?' رايح راد':''} ${t.fare}`,mkT(D,t));const dist=!mk.fareFor(mk.place(a),mk.place(b),{km:0},true).l.includes('ثابت');
 if(!dist)ok(false,`.${name} ${a}→${b} ${k}${rt?' رايح راد':''} أقل من السعر`,mkT(D,{...t,fare:t.fare-(rt?500:250)}));else ok(false,`.${name} ${a}→${b} ${k}${rt?' رايح راد':''} مسافة، أقل بهواي`,mkT(D,{...t,fare:Math.max(2000,Math.floor(t.fare*.55/250)*250)}))}console.log('✓',name,i,'سعر')};
all('الأسعار الأصلية',conf());
const c2=conf({fix:{...mk.DEF.fix,'حي السعد|حي النداء':3500,'الحيرة|كربلاء':30000,'النجف|العباسية':16000},kp:{e:-750,v:2000},places:[...mk.DEF.places.map(p=>p.n==='حي الأمير'?{...p,far:true}:p),{n:'العباسية',z:'o',far:false,at:[32.07,44.45]},{n:'قرية جديدة',z:'o',far:false,at:null}]},{rtD:15,near:3500,far:4500,man:7000,km:300});all('أسعار غيرها المدير',c2);
const C=conf(),D=db(C),H='حي السعد',M='المناذرة',K='كربلاء';
ok(false,'سعر أقل',mkT(D,tr(H,M,'s',false,{fare:2000})));ok(false,'سعر أقل، مكان بعيد',mkT(D,tr(H,K,'s',false,{fare:3000},[32.6,44.02])));ok(true,'رحلة كربلاء بسعرها',mkT(D,tr(H,K,'s',false,{},[32.6,44.02])));
ok(false,'رايح راد أقل',mkT(D,tr(H,M,'s',true,{fare:6000})));ok(false,'رايح راد بسطرين',mkT(D,tr(H,M,'s',true,{fare:6000,label:RT+'\nس'})));ok(false,'مكان مو بالقائمة',mkT(D,tr(H,M,'s',false,{to:{n:'مكان',at:at1},fare:9000})));ok(false,'نوع سيارة غريب',mkT(D,tr(H,M,'s',false,{kind:'z'})));
ok(false,'بغداد بالحد الأدنى',mkT(D,tr(H,'بغداد','s',false,{fare:4000},[33.315,44.366])));ok(true,'بغداد على المسافة',mkT(D,tr(H,'بغداد','s',false,{},[33.315,44.366])));ok(true,'أعلى من السعر، مثل سعر قبل تغييره',mkT(D,tr(H,M,'s',false,{fare:7000})));
ok(false,'الزبون يعلّم الرحلة محسوبة',mkT(D,tr(H,M,'s',false,{comp:true})));ok(true,'قبل ما ينكتب الجدول، مثل السابق',mkT(db((({fp,...x})=>x)(C)),tr(H,M,'s',false,{to:{n:'مكان',at:at1},fare:2000})));ok(false,'بدون جدول وأقل من الأدنى',mkT(db((({fp,...x})=>x)(C)),tr(H,M,'s',false,{fare:1000})));
// تغيير الوجهة
// الزبون يطلب، والسائق يوافق بنفس المكان والأجرة
const G=(want,t,o,d)=>{const T=tr(H,'حي الغدير','s',false,{status:'ride',drv:{name:'d'},offer:'D',...o}),q={to:d.to||T.to,f:d.fare,com:T.com??0,st:'ask',at:ts(T0-5e3)};ok(false,t+': الزبون وحده',batch(R,w(D,{'trips/T':T}),'C',[['trips/T','up',d]]));ok(want,t,batch(R,w(D,{'trips/T':{...T,chq:q}}),'D',[['trips/T','up',{...d,chq:{...q,st:'ok'}}]]))},to=(n,p=at1)=>({n,at:p,a:'',ap:false});
G(true,'وجهة أبعد بسعرها',{},{to:to(M),fare:6000,xf:3000});G(false,'وجهة أبعد بنفس السعر',{},{to:to(M),fare:3000,xf:0});G(true,'وجهة بنفس السعر',{},{to:to('حي الزهراء'),fare:3000,xf:0});G(false,'أجرة أكثر من سعر المكان',{},{to:to(M),fare:60000,xf:57000});G(false,'يرفعها ونفس المكان',{},{fare:500000,xf:497000});
G(true,'بغداد بعد التغيير',{},{to:to('بغداد',[33.315,44.366]),fare:47000,xf:44000});G(false,'بغداد بسعر قليل',{},{to:to('بغداد',[33.315,44.366]),fare:5000,xf:2000});G(false,'بغداد بسعر خيالي',{},{to:to('بغداد',[33.315,44.366]),fare:900000,xf:897000});G(true,'المكان بدون نقطة على الخارطة',{},{to:to(M,null),fare:6000,xf:3000});G(true,'أجرته الأصلية أعلى',{fare:7000},{to:to(M),fare:7000,xf:0});
// الحجز
const bk=(o={})=>['bk/B','set',{cust:'C',custName:'c',custG:'m',from:{n:H,at:at0},to:{n:M,at:null},note:'',who:'',fare:6000,label:'النجف والمناذرة، سعر ثابت',com:15,kind:'s',want:'',when:ts(T0+5*36e5),drv:'',dn:'',st:'new',by:'',dv:null,sure:false,nx:0,at,...o}];
ok(true,'حجز بسعره',batch(R,D,'C',[bk()]));ok(false,'حجز بأقل',batch(R,D,'C',[bk({fare:2000})]));ok(true,'حجز مميز',batch(R,D,'C',[bk({kind:'v',fare:7000})]));ok(false,'حجز مميز بسعر العادي',batch(R,D,'C',[bk({kind:'v'})]));
console.log('العدد',n,'مشاكل',bad.length,bad.slice(0,10));
