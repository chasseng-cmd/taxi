import{load,base,batch,trip,at,ts,mail,T0}from'./lib.mjs';const R=load(process.argv[2]||'../app/firestore.rules');let bad=0;const I=process.argv[3]||'';
const no=(n,db,u,...w)=>{const r=batch(R,db,u,w,T0/1000);if(r.ok)bad++;console.log(r.ok?'❌ نفذ  ':'✓ مرفوض',n,r.ok?'':'| '+String(r.why).slice(0,60))};
const day=Math.floor(T0/864e5),pin=(u,by=u,x={})=>({['upin/'+u]:{c:'1234',n:1,g:'1234',by,at,tr:'',...x}}),CL=u=>['upin/'+u,'up',{n:0,g:''}];
const B0=base(),B={...B0,'config/main':{...B0['config/main'],rate:{near:3000,com:15,crG:0}}};
const mv=(id,o={})=>['mv/'+id,'set',{fr:'C',to:'X',frn:'c',ton:'x',v:9000,k:'cc',at,...o}],D=(id,s=9000,u='C')=>[`mvd/${u}_${day}`,'set',{s,lx:id}];
const tx=(o={})=>['tcx/T','set',{card:'',ser:'',drv:'D',dn:'d',v:4000,com:0,st:'ok',m:'',at,u:'C',...o}];
const done={'trips/T':trip({status:'done',drv:{name:'d'}})};
// ١: يستعمل خصم رحلة قديمة كأنه خصم تحويل جديد
let a={...B,...pin('C'),...done,'users/C':{...B['users/C'],cb:6000,mx:'T'},'tcx/T':tx()[2]};
no('تحويل ٩٠٠٠ بدون خصم، بعد دفع رحلة',a,'C',mv('T'),D('T'),['users/X','up',{cb:9000,rx:'T'}],CL('C'));
// ٢: يستعمل خصم تحويل صغير كأنه دفع رحلة
a={...B,...pin('C'),...done,'users/C':{...B['users/C'],cb:9750,mx:'m_T'},'mv/m_T':mv('T',{v:250})[2]};
no('يدفع أجرة بدون خصم، بعد تحويل صغير',a,'C',tx(),CL('C'));
// ٣: ثنينهن سوة بخصم الصغير
a={...B,...pin('C'),...done};
no('دفع أجرة ٤٠٠٠ وتحويل ٢٥٠ بخصم واحد',a,'C',tx(),mv('T',{v:250}),D('T',250),['users/C','up',{cb:9750,cd:0,mx:'T'}],['users/X','up',{cb:250,rx:'T'}],CL('C'));
no('تحويل ٩٠٠٠ ودفع ٤٠٠٠ بخصم الأجرة بس',a,'C',tx(),mv('T'),D('T'),['users/C','up',{cb:6000,cd:0,mx:'T'}],['users/X','up',{cb:9000,rx:'T'}],CL('C'));
// ٤: كارت مشوار: السائق ياخذ الأجرة وصاحب الكارت ما ينخصم منه
const K={'tc/22':{ser:'M',k:'g',st:'on',u:'X',np:false,d:false,dn:'x'},'tcm/22':{bal:0,lx:''},'tcp/22':{c:'5555',n:1,g:'5555',by:'D',at,nm:'',ph:''}};
a={...B,...done,...K,'users/X':{...B['users/X'],cb:100,mx:'m_T'},'mv/m_T':mv('T',{fr:'X',to:'C',v:250})[2]};
no('كارت مشوار بدون خصم من صاحبه',a,'D',tx({card:'22',ser:'M',st:'paid',m:'c',u:'X'}),[`tcs/22_${day}`,'set',{s:4000,lx:'T'}],['tcp/22','up',{n:0,g:''}],['drivers/D','up',{cr:12000,tx:'T'}]);
// ٥: سائق لسائق
a={...B,...pin('D'),...done,'drivers/D':{...B['drivers/D'],mx:'T'},'tcx/T':tx({u:'D',drv:'E',m:'c',st:'paid'})[2]};
no('سائق يحول بدون خصم',a,'D',mv('T',{fr:'D',to:'E',frn:'d',ton:'e',k:'dd'}),D('T',9000,'D'),['drivers/E','up',{cr:14000,tp:'T'}],CL('D'));
no('رحلة برقم يشبه رقم التحويل',B,'C',['trips/m_AA','set',trip()]);
no('زبون يقرا رقم سري مال غيره ويصفره',{...B,...pin('X','X')},'C',['upin/X','up',{n:0,g:''}]);
no('محاولة سادسة على الرقم السري',{...B,...pin('C','C',{n:5,g:''})},'C',['upin/C','up',{n:6,g:'1111',by:'C',at,tr:''}]);
no('يصفر المحاولات بدون ما يعرف الرقم',{...B,...pin('C','C',{n:4,g:'0000'})},'C',CL('C'));
no('كارت موقوف ينصرف',{...B,...done,...K,'tc/22':{...K['tc/22'],st:'off'},'users/X':{...B['users/X'],cb:9000}},'D',tx({card:'22',ser:'M',st:'paid',m:'c',u:'X'}),[`tcs/22_${day}`,'set',{s:4000,lx:'T'}],['tcp/22','up',{n:0,g:''}],['users/X','up',{cb:5000,cd:0,mx:'T'}],['drivers/D','up',{cr:12000,tx:'T'}]);
no('واحد ياخذ كارت مثبت لغيره',{...B,...K},'C',['tc/22','up',{u:'C',np:false,d:false,dn:'c'}],['tcp/22','up',{c:'1111',n:0,g:'',by:'C',at}]);
no('يغير رقم كارت غيره',{...B,...K},'C',['tcp/22','up',{c:'1111',n:0,g:''}]);
no('ياخذ كارت مشحون بدون رقمه',{...B,...K,'tc/22':{...K['tc/22'],u:''},'tcm/22':{bal:9000,lx:''},'tcp/22':{...K['tcp/22'],g:'',by:''}},'C',['tc/22','up',{u:'C',np:false,d:false,dn:'c'}],['tcp/22','up',{c:'1111',n:0,g:'',by:'C',at}]);
no('يشحن كارته بنفسه',{...B,...K},'X',['tcm/22','up',{bal:50000,lx:'Q'}]);
no('يشغل كارت وقفته الإدارة',{...B,...K,'tc/22':{...K['tc/22'],st:'off'}},'X',['tc/22','up',{st:'on'}]);
no('يغير حد الكارت',{...B,...K},'X',['tc/22','up',{lim:999999}]);
no('يصير وكيل بنفسه',B,'C',['agents/C','set',{on:true,bal:99999,nm:'c'}]);
no('زبون يغير جنسه حتى تجيه سائقة',B,'C',['users/C','up',{g:'f'}]);
no('زبون يوثق رقمه بنفسه',B,'C',['users/C','up',{ver:'1'}]);
no('زبون يغير دوره',B,'C',['users/C','up',{role:'d'}]);
console.log('نفذ',bad);

{const r=batch(R,{...B,...pin('C')},'C',[mv('T',{v:250}),D('T',250),['users/C','up',{cb:9750,mx:'T'}],['users/X','up',{cb:250,rx:'T'}],CL('C')],T0/1000);console.log(r.ok?'❌':'✓ مرفوض','تحويل برقم رحلة')}
