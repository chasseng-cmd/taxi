/* حذف الحساب: السائق يحذف حسابه بنفسه، والزبون مثل قبل */
import{load,base,batch,at,ts,trip}from'./lib.mjs';
const R=load('/home/claude/real/app/firestore.rules'),bad=[],B={...base(),'support/D':{name:'d',phone:'07700000003',role:'d',msgs:[{w:'u',t:'x'}]},'docs/D':{lic:'x',reg:'y',at:ts(5)},'upin/D':{c:'1234',n:0,g:'',by:'',at:ts(5),tr:''},'team/D':{l:[],p:{}},'dir/D':{name:'d'},'live/D':{name:'d'},'dc/4444':{u:'D',nm:'d',r:'d'},
 'upin/C':{c:'1234',n:0,g:'',by:'',at:ts(5),tr:''},'support/C':{name:'c',phone:'07700000001',role:'c',msgs:[{w:'u',t:'x'}]},'docs/E':{lic:'x',reg:'y',at:ts(5)},'upin/E':{c:'1',n:0},'team/E':{l:[]}};
const T=(want,t,db,u,...o)=>{const r=batch(R,db,u,o,0);if(r.ok!==want){bad.push(t);console.log('✗',t,r.why||'')}else console.log('✓',t);return r.db};
const P={D:'07700000003',E:'07700000004',C:'07700000001'},g=(u,p=P[u])=>['gone/'+u,'set',{at,...(p?{p}:{})}],d=k=>[k,'del'],all=(u='D')=>[g(u),...['drivers','docs','upin','team','support','users'].map(k=>d(k+'/'+u))];
const w=(k,o)=>({...B,[k]:{...B[k],...o}});
T(true,'سائق يحذف حسابه كله',B,'D',...all());
T(true,'بدون مستمسكات ولا رقم سري',Object.fromEntries(Object.entries(B).filter(([k])=>!['docs/D','upin/D','team/D','support/D'].includes(k))),'D',...all());
T(true,'سائق بعده ما مقبول',(x=>{delete x['drivers/D'].cr;return x})(w('drivers/D',{ok:0})),'D',...all());
T(false,'عليه سلفة',w('drivers/D',{ln:2000}),'D',...all());T(false,'رصيده ناقص',w('drivers/D',{cr:-500}),'D',...all());T(false,'موقوف سائق',w('drivers/D',{ok:-1}),'D',...all());T(false,'موقوف حساب',w('users/D',{off:true}),'D',...all());
T(false,'ملف السائق وحده',B,'D',d('drivers/D'));T(false,'ملف السائق بدون الحساب',B,'D',g('D'),d('drivers/D'));T(false,'الحساب وحده ويبقى ملف السائق',B,'D',g('D'),d('users/D'));T(false,'بدون تسجيل الوقت',B,'D',d('drivers/D'),d('users/D'));T(false,'بدون الرقم',B,'D',g('D',''),d('drivers/D'),d('users/D'));T(false,'رقم غيره',B,'D',g('D',P.E),d('drivers/D'),d('users/D'));
T(false,'وقت قديم',B,'D',['gone/D','set',{at:ts(5),p:P.D}],d('drivers/D'),d('users/D'));
T(false,'مستمسكاته وحدها',B,'D',d('docs/D'));T(false,'رقمه السري وحده',B,'D',d('upin/D'));T(false,'شجرته وحدها',B,'D',d('team/D'));
T(false,'حساب غيره',B,'D',...all('E'));T(false,'مستمسكات غيره ويا حسابه',B,'D',...all(),d('docs/E'));T(false,'رقم غيره السري ويا حسابه',B,'D',...all(),d('upin/E'));T(false,'شجرة غيره',B,'D',...all(),d('team/E'));
T(true,'باركوده',B,'D',d('dc/4444'));T(true,'من الدليل والمتاحين',B,'D',d('dir/D'),d('live/D'));
T(true,'الإدارة تحذف سائق',B,'A',d('drivers/D'),d('docs/D'),d('support/D'),d('upin/D'),d('team/D'),d('users/D'));
const C0=w('users/C',{cb:0});T(true,'زبون مثل قبل',C0,'C',['gone/C','set',{at}],d('users/C'));T(true,'زبون ورقمه السري',C0,'C',['gone/C','set',{at}],d('upin/C'),d('support/C'),d('users/C'));T(false,'زبون عنده رصيد',B,'C',['gone/C','set',{at}],d('users/C'));
T(true,'زبون يصفر رصيده الصغير',B,'C',['users/C','up',{cb:0,cd:0}]);
/* هدية التسجيل ما تنصرف مرتين */
const N=w('drivers/D',{ok:0});delete N['drivers/D'].cr;const y=(cr)=>['drivers/D','up',{ok:1,okBy:'H',cr,...(cr?{tl:'L1'}:{})}],lg=n=>['ledger/L1','set',{uid:'D',name:'d',k:'free',f:'cr',n,by:'H',at}];T(true,'المساعد يقبل بالهدية',N,'H',y(5000),lg(5000));T(true,'المساعد يقبل بدون هدية',N,'H',y(0));T(false,'المساعد يزيد الهدية',N,'H',y(9000),lg(9000));T(false,'مبلغ ثاني',N,'H',y(2500),lg(2500));
console.log('مشاكل:',bad.length,bad);
