/* قواعد ١٧٥: اسم الواتساب، وظهور رقم السائق الرجل اختياري إذا الإدارة سمحت */
import{load,base,batch,trip,at,ts,T0}from'./lib.mjs';
const R=load('/home/claude/real/app/firestore.rules'),bad=[],B=base(),w=(o,x)=>({...o,...x}),H=36e5;
const T=(want,t,db,u,...o)=>{const r=batch(R,db,u,o,0);if(r.ok!==want){bad.push(t);console.log('✗',t,r.why||'')}else console.log('✓',t)};
/* الخانة بالحساب */
for(const u of['C','F','D'])T(true,'يكتب اسمه '+u,B,u,['users/'+u,'up',{wu:'noor.app_1'}]);T(true,'يمسحه',{...B,'users/C':w(B['users/C'],{wu:'noor'})},'C',['users/C','up',{wu:''}]);
for(const v of['ab','a'.repeat(36),'Noor','نور','a b','<b>x','x/y',5])T(false,'اسم غلط '+v,B,'C',['users/C','up',{wu:v}]);
T(false,'يكتب اسم لغيره',B,'X',['users/C','up',{wu:'hacker'}]);T(false,'يكتب اسمه ويزيد رصيده',B,'C',['users/C','up',{wu:'noor',cb:90000}]);T(true,'رجل يخفي رقمه',B,'C',['users/C','up',{hp:'n'}]);T(true,'سائق يخفي رقمه',B,'D',['drivers/D','up',{hp:'n'}]);
for(const v of['n','f','a'])for(const u of['F','D'])T(true,'تختار لمن يطلع '+u+v,B,u,['users/'+u,'up',{wh:v}]);T(false,'اختيار غلط',B,'F',['users/F','up',{wh:'z'}]);T(false,'اختيار لغيرها',B,'X',['users/F','up',{wh:'a'}]);T(true,'سوه',B,'F',['users/F','up',{wh:'a',wu:'noor'}]);T(false,'سوه وية رصيد',B,'F',['users/F','up',{wh:'a',bal:9}]);T(true,'مسح والاختيار باقي',{...B,'users/F':w(B['users/F'],{wu:'noor',wh:'a'})},'F',['users/F','up',{wu:''}]);
/* الرحلة: الزبون */
const dr={name:'d',phone:'07700000003',plate:'1',payTo:'',fem:false,photo:''},tr=(s,o={})=>({...B,'trips/T':trip({status:s,drv:dr,...o})}),cw=v=>['trips/T','up',{custWu:v}];
for(const s of['acc','here'])T(true,'الاسم يوصل للسائق '+s,tr(s),'C',cw('noor'));for(const s of['search','ride','done','cancel'])T(false,'ما يوصل '+s,tr(s),'C',cw('noor'));for(const s of['ride','done','closed','cancel','none'])T(true,'ينمسح '+s,tr(s,{custWu:'noor'}),'C',cw(''));
T(true,'زبونة تكتب اسمها',{...B,'trips/T':trip({status:'acc',cust:'F',custName:'f',custG:'f',custPhone:'',drv:dr})},'F',cw('fnoor'));T(false,'السائق يغير اسم الزبون',tr('acc'),'D',cw('x12'));T(false,'غريب يكتب',tr('acc'),'X',cw('x12'));T(false,'رابط بدل الاسم',tr('acc'),'C',cw('https://x.co'));T(false,'اسم وأجرة',tr('acc'),'C',['trips/T','up',{custWu:'noor',fare:1000}]);
T(true,'طلب بدون رقم',B,'C',['trips/N','set',(({custPhone,...x})=>x)(trip())]);T(false,'اسم وقت الطلب',B,'C',['trips/N','set',trip({custWu:'noor'})]);
/* الرحلة: السائق */
const op={...B,'config/main':w(B['config/main'],{numD:'o'}),'trips/T':trip()},mu={...B,'trips/T':trip()},ac=(o={})=>['trips/T','up',{status:'acc',drv:{...dr,...o}}];
T(true,'اختياري: سائق يخفي رقمه',op,'D',ac({phone:''}));T(true,'اختياري: سائق يبين رقمه',op,'D',ac());T(false,'إجباري: ما يخفيه',mu,'D',ac({phone:''}));T(false,'إجباري مكتوب m',{...mu,'config/main':w(B['config/main'],{numD:'m'})},'D',ac({phone:''}));T(false,'رقم غيره',op,'D',ac({phone:'07700000009'}));T(true,'ويا اسم الواتساب',op,'D',ac({phone:'',wu:'ali.taxi'}));
/* الحجز */
const F={n:'a',at:[32,44],a:''},bk=(o={})=>({cust:'C',custName:'c',custG:'m',from:F,to:{...F,n:'b'},note:'',who:'',fare:15000,label:'',com:15,kind:'s',want:'',when:ts(T0+5*H),drv:'',dn:'',st:'new',by:'',dv:null,sure:false,nx:0,at,...o});
for(const[v,ok]of[['07700000009',true],['noor.app',true],['No or',false],['http://x',false],['ab',false]])T(ok,'رقم تواصل الحجز '+v,B,'C',['bk/B','set',bk()],['bkp/B','set',{p:v}]);
const a=c=>({...B,'config/main':w(B['config/main'],c),'bk/B':bk({st:'ok',by:'D',dv:{...dr,car:'k'}})}),go=o=>[['trips/B','set',{cust:'C',custName:'c',custG:'m',from:F,to:{...F,n:'b'},note:'',fare:15000,label:'',pay:'c',paid:'cash',want:'',kind:'s',status:'acc',offer:'D',tried:[],code:'1234',msgs:[],drv:{name:'d',car:'k',plate:'1',fem:false,photo:'',phone:'07700000003',...o},dloc:null,rate:0,created:at,com:15,comp:false,bk:true}],['bk/B','up',{st:'done'}]];
T(true,'رحلة حجز برقم مخفي',a({numD:'o'}),'D',...go({phone:'',wu:'ali.taxi'}));T(false,'إجباري',a({}),'D',...go({phone:''}));T(true,'عادي',a({}),'D',...go({}));
console.log('مشاكل:',bad.length,bad);
