import{load,base,batch,trip,at,ts,T0}from'./lib.mjs';
const R=load('/home/claude/real/app/firestore.rules'),D0=Math.trunc(T0/864e5),bad=[];
const w=(o,x)=>({...o,...x}),b={...base(),'config/main':{rate:{near:3000,com:15,crG:5000,tcC:15,tcD:10000},verOn:true},
 'tc/K':{ser:'M1-01',k:'p',st:'on',u:'C'},'tcm/K':{bal:20000,lx:''},'tcp/K':{c:'4321',nm:'c',ph:'',n:0,g:'',by:'',at:ts(0)},
 'tc/G':{ser:'M1-02',k:'g',st:'on',u:''},'tcm/G':{bal:5000,lx:''},'tcp/G':{c:'1111',nm:'',ph:'',n:0,g:'',by:'',at:ts(0)},
 'agents/X':{nm:'x',ph:'',bal:30000,on:true,lx:''},'drivers/D':w(base()['drivers/D'],{name:'d'})};
const T=(want,t,db,u,...o)=>{const r=batch(R,db,u,o);if(r.ok!==want){bad.push(t);console.log('✗',t,want?'انرفض':'نفذ!',r.why||'')}else console.log('✓',t);return r.db};
const q=(o={})=>({card:'K',ser:'M1-01',drv:'D',dn:'d',v:4000,com:600,st:'new',m:'',at,u:'C',...o});
let d=T(true,'طلب من السايق',b,'D',['tcx/Q','set',q()]);
let e=T(true,'الزبون يوافق',d,'C',['tcx/Q','up',{st:'ok'}],['tcm/K','up',{bal:16000,lx:'Q'}]);
T(true,'السايق يستلم',e,'D',['tcx/Q','up',{st:'paid',m:'a'}],['drivers/D','up',{cr:11400,tx:'Q'}]);
T(false,'يستلم أكثر',e,'D',['tcx/Q','up',{st:'paid',m:'a'}],['drivers/D','up',{cr:12000,tx:'Q'}]);
T(false,'يستلم بدون موافقة',d,'D',['tcx/Q','up',{st:'paid',m:'a'}],['drivers/D','up',{cr:11400,tx:'Q'}]);
T(false,'يستلم بدون ما يعلّمه مستلم',e,'D',['drivers/D','up',{cr:11400,tx:'Q'}]);
T(true,'الزبون يرفض',d,'C',['tcx/Q','up',{st:'no'}]);
T(false,'يوافق بدون خصم',d,'C',['tcx/Q','up',{st:'ok'}]);
T(false,'السايق يوافق بدل الزبون',d,'D',['tcx/Q','up',{st:'ok'}],['tcm/K','up',{bal:16000,lx:'Q'}]);
T(false,'موافقة بعد انتهاء الوقت',{...d,'tcx/Q':q({at:ts(T0-4*6e4)})},'C',['tcx/Q','up',{st:'ok'}],['tcm/K','up',{bal:16000,lx:'Q'}]);
T(false,'طلب أكثر من الرصيد',b,'D',['tcx/Q','set',q({v:21000,com:3150})]);
T(false,'طلب بدون نسبة',b,'D',['tcx/Q','set',q({com:0})]);
T(false,'طلب باسم سايق ثاني',b,'D',['tcx/Q','set',q({drv:'E'})]);
T(false,'زبون يطلب من كارت',b,'X',['tcx/Q','set',q({drv:'X',dn:'x'})]);
T(false,'بطاقة موقوفة',{...b,'tc/K':w(b['tc/K'],{st:'off'})},'D',['tcx/Q','set',q()]);
T(false,'وقت إيقاف الطوارئ',{...b,'config/main':w(b['config/main'],{stop:true})},'D',['tcx/Q','set',q()]);
const TR=trip({status:'done'});T(true,'أجرة رحلة بدون نسبة ثانية',{...b,'trips/T':TR},'D',['tcx/T','set',q({com:0})]);
T(false,'رحلة سايق ثاني',{...b,'trips/T':w(TR,{offer:'E'})},'D',['tcx/T','set',q({com:0})]);
T(false,'رحلة مدفوعة',{...b,'trips/T':w(TR,{paid:'ok'})},'D',['tcx/T','set',q({com:0})]);
const tr=(g,n=1)=>['tcp/K','up',{n,g,by:'D',at}],day='tcs/K_'+D0;
const pay=(o={})=>[['tcx/Q','up',{st:'paid',m:'p'}],['tcm/K','up',{bal:16000,lx:'Q'}],['tcp/K','up',{n:0,g:''}],[day,'set',{s:4000,lx:'Q'}],['drivers/D','up',{cr:11400,tx:'Q'}]];
let ok=T(true,'محاولة رمز صحيح',d,'D',tr('4321'));T(true,'دفع بالرمز',ok,'D',...pay());
let no=T(true,'محاولة رمز غلط',d,'D',tr('1234'));T(false,'دفع برمز غلط',no,'D',...pay());
T(false,'تصفير المحاولات برمز غلط',no,'D',['tcp/K','up',{n:0,g:''}]);
T(false,'محاولة سادسة',{...d,'tcp/K':w(b['tcp/K'],{n:5})},'D',tr('4321',6));
T(false,'محاولة بدون عد',no,'D',['tcp/K','up',{g:'4321',at}]);
T(false,'دفع بدون محاولة',d,'D',...pay());
T(false,'سايق ثاني يستغل محاولة',{...ok,'tcx/Q':q({drv:'E',dn:'e'})},'E',['tcx/Q','up',{st:'paid',m:'p'}],['tcm/K','up',{bal:16000,lx:'Q'}],['tcp/K','up',{n:0,g:''}],[day,'set',{s:4000,lx:'Q'}],['drivers/E','up',{cr:8400,tx:'Q'}]);
T(false,'بدون تسجيل حد اليوم',ok,'D',...pay().filter(x=>x[0]!==day));
T(false,'عبر حد اليوم',{...ok,[day]:{s:8000,lx:'z'}},'D',...pay().map(x=>x[0]===day?[day,'set',{s:12000,lx:'Q'}]:x));
T(false,'تصغير حد اليوم',{...ok,[day]:{s:8000,lx:'z'}},'D',...pay());
T(true,'ثاني دفعة ضمن الحد',{...ok,[day]:{s:6000,lx:'z'}},'D',...pay().map(x=>x[0]===day?[day,'set',{s:10000,lx:'Q'}]:x));
T(false,'خصم بدون ما يفرغ الرمز',ok,'D',...pay().filter(x=>x[0]!=='tcp/K'));
T(false,'بدون خصم من البطاقة',ok,'D',...pay().filter(x=>x[0]!=='tcm/K'));
T(false,'يدفع مرتين',{...ok,'tcx/Q':q({st:'paid',m:'p'})},'D',...pay());
import{check}from'./rules.mjs';const af={...ok,'tcx/Q':q({st:'paid',m:'p'}),'tcm/K':{bal:16000,lx:'Q'},'tcp/K':w(ok['tcp/K'],{n:0,g:''}),[day]:{s:4000,lx:'Q'},'drivers/D':w(ok['drivers/D'],{cr:11400,tx:'Q'})};let n=0;for(const p of['tcx/Q','tcm/K','tcp/K',day,'drivers/D']){const r=check(R,{path:p,op:ok[p]?'update':'create',uid:'D',email:'',before:ok,after:af,now:T0});n+=r.reads;console.log(p,r.ok,r.reads)}console.log('sum',n)