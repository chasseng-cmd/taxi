// صورة السيارة ويا السائق بالرحلة: تنقبل بالقواعد الحالية، وما يشوفها إلا زبون الرحلة والسائق والإدارة
import{load,base,batch,trip,at,ts,T0}from'./lib.mjs';
const R=load('/home/claude/real/app/firestore.rules'),bad=[],B=base(),w=(o,x)=>({...o,...x});
const T=(want,t,db,u,...o)=>{const r=batch(R,db,u,o);if(r.ok!==want){bad.push(t);console.log('✗',t,want?'انرفض':'نفذ!',r.why||'')}else console.log('✓',t);return r.db};
const pic='data:image/jpeg;base64,'+'A'.repeat(14000),d=B['drivers/D'],dr=(o={})=>({name:d.name,car:d.car,plate:d.plate,phone:d.phone,fem:d.fem,payTo:d.payTo,photo:d.photo||'',...o});
const go=o=>['trips/T','up',{status:'acc',drv:dr(o)}],db=w(B,{'trips/T':trip({status:'search',drv:null})});
T(true,'قبول بدون صورة',db,'D',go());const x=T(true,'قبول ويا صورة السيارة',db,'D',go({cpic:pic}));
T(false,'رقم سيارة ثاني ويا صورة',db,'D',go({cpic:pic,plate:'9'}));T(false,'غيره يقبل',db,'E',go({cpic:pic}));
T(false,'السائق يبدل الصورة بعد القبول',x,'D',['trips/T','up',{drv:dr({cpic:pic+'B'})}]);T(false,'الزبون يبدلها',x,'C',['trips/T','up',{drv:dr({cpic:''})}]);
T(true,'الموقع يتحدث والصورة باقية',x,'D',['trips/T','up',{dloc:[32,44,10],dat:at}]);T(true,'يعتذر وتروح الصورة',x,'D',['trips/T','up',{status:'rejected',drv:null,dloc:null}]);
const bw={cust:'C',custName:'c',custG:'m',from:{n:'حي الأمير',at:[32,44],a:''},to:{n:'المشخاب',at:[31.8,44.4],a:'',ap:true},note:'',fare:15000,label:'',com:15,kind:'s',want:''},bk=w(bw,{who:'',when:ts(T0+18e6),drv:'',dn:'',st:'new',by:'',dv:null,sure:false,nx:0,at}),dv={name:'d',car:'k',plate:'1',fem:false,photo:'',phone:'07700000003',cpic:pic};
const q=T(true,'حجز: قبول ويا الصورة',w(B,{'bk/B':bk}),'D',['bk/B','up',{st:'ok',by:'D',dv:w(dv,{phone:''})}]);
T(true,'حجز: بداية الرحلة ويا الصورة',q,'D',['bk/B','up',{st:'done'}],['trips/B','set',w(bw,{pay:'c',paid:'cash',status:'acc',offer:'D',tried:[],code:'1234',msgs:[],drv:dv,dloc:null,rate:0,created:at,comp:false,bk:true})]);
console.log('ناجح/فاشل',bad.length?bad:'0 فاشل');
