import{load,base,batch,trip,at,ts,T0}from'./lib.mjs';
const R=load('/home/claude/real/app/firestore.rules'),bad=[],w=(o,x)=>({...o,...x}),B=base();let n=0;
const T=(want,t,db,u,...o)=>{n++;const r=batch(R,db,u,o,0);if(r.ok!==want){bad.push(t);console.log('✗',t,want?'انرفض':'نفذ!',r.why||'')}else console.log('✓',t)};
const card=(o={})=>({ser:'001-001',v:5000,b:'B',st:'new',...o}),drv={name:'d',phone:'07700000003',plate:'1',car:'k',fem:false,payTo:''};
const own=(u,to,nm,o={})=>[['cards/K','up',{st:'used',by:u,name:nm,to,ut:at,...o}],to==='d'?['drivers/'+u,'up',{cr:13000,gl:'K'}]:['users/'+u,'up',{cd:5000,gl:'K'}]];
T(true,'كارت سايق بحساب السايق',{...B,'cards/K':card({kd:'d'})},'D',...own('D','d','d'));
T(false,'كارت زبون بحساب السايق',{...B,'cards/K':card({kd:'c'})},'D',...own('D','d','d'));
T(true,'كارت زبون بحساب الزبون',{...B,'cards/K':card({kd:'c'})},'C',...own('C','c','c'));
T(false,'كارت سايق بحساب الزبون',{...B,'cards/K':card({kd:'d'})},'C',...own('C','c','c'));
T(false,'السايق يدخل كارت زبون بمحفظته كزبون ... kd d',{...B,'cards/K':card({kd:'d'})},'D',['cards/K','up',{st:'used',by:'D',name:'d',to:'c',ut:at}],['users/D','up',{cd:5000,gl:'K'}]);
T(true,'القديم بلا نوع: سايق',{...B,'cards/K':card()},'D',...own('D','d','d'));T(true,'القديم بلا نوع: زبون',{...B,'cards/K':card()},'C',...own('C','c','c'));
// كارت الزبون على الرحلة
const db=(t={},c={},x={})=>({...B,'trips/T':trip({status:'done',drv,...t}),'cards/K':card({kd:'c',...c}),...x});
const pay=(o={})=>[['cards/K','up',{st:'used',by:'C',name:'c',to:'c',ut:at,tr:'T',dv:'D',...o.k}],['tcx/T','set',{card:'',ser:'K',drv:'D',dn:'d',v:4000,com:0,st:'paid',m:'k',at,u:'C',...o.t}],...(o.nu?[]:[['users/C','up',{cd:1000,gl:'K',...o.u}]]),['drivers/D','up',{cr:12000,tx:'T',...o.d}]];
T(true,'الأجرة للسايق والباقي للزبون',db(),'D',...pay());
T(true,'قيمته بقدر الأجرة',db({},{v:4000}),'D',...pay({u:{cd:0}}));
T(false,'السايق ياخذ الباقي',db(),'D',...pay({d:{cr:13000},u:{cd:0}}));T(false,'ما ينضاف الباقي',db(),'D',...pay({nu:1}));T(false,'باقي ناقص',db(),'D',...pay({u:{cd:500}}));T(false,'باقي زايد',db(),'D',...pay({u:{cd:3000}}));
T(false,'أجرة أكثر',db(),'D',...pay({t:{v:5000},d:{cr:13000},u:{cd:0}}));T(false,'كارت أقل من الأجرة',db({},{v:3000}),'D',...pay({u:{cd:0}}));
T(false,'رحلة ملغية',db({status:'cancel'}),'D',...pay());T(false,'رحلة بعدها ماشية',db({status:'ride'}),'D',...pay());T(false,'رحلة مدفوعة',db({paid:'ok'}),'D',...pay());
T(false,'رحلة سايق ثاني',db({offer:'E'}),'D',...pay());T(false,'كارت سايق على رحلة',db({},{kd:'d'}),'D',...pay());T(false,'كارت مستعمل',db({},{st:'used'}),'D',...pay());T(false,'كارت مربوط برقم',db({},{ph:'07700000001'}),'D',...pay());
T(false,'يكتبه بإسم غير الزبون',db(),'D',...pay({k:{by:'X',name:'x'}}));T(false,'الكارت ينحرق بلا دفعة',db(),'D',['cards/K','up',{st:'used',by:'C',name:'c',to:'c',ut:at,tr:'T',dv:'D'}]);
T(false,'دفعة بلا كارت',db(),'D',...pay().slice(1));T(false,'إيقاف الطوارئ',{...db(),'config/main':{...B['config/main'],stop:true}},'D',...pay());T(false,'شخص غريب',db(),'X',...pay());
T(false,'يزيد رصيد زبون بلا شي',db(),'D',['users/C','up',{cd:9000,gl:'K'}]);
// باقي نقد ملغي
const P={'upin/C':{c:'1234',n:1,g:'1234',by:'C',at,tr:'T'}},wp=v=>[['tcx/T','set',{card:'',ser:'',drv:'D',dn:'d',v,com:0,st:'ok',m:'',at,u:'C'}],['users/C','up',{cb:10000-v,mx:'T'}],['upin/C','up',{n:0,g:''}]];
T(true,'يدفع الأجرة من رصيده',{...db(),...P},'C',...wp(4000));T(false,'يدفع وياها باقي نقد',{...db(),...P},'C',...wp(5000));
// الرحلة
const tr=(o,...x)=>[{...B,'trips/T':trip(o)},...x],up=x=>['trips/T','up',x],old=ts(T0-6*6e4),nw=ts(T0-2*6e4);
T(true,'وصل ويا الوقت',...tr({status:'acc',drv},'D',up({status:'here',hr:at})));T(true,'وصل بلا وقت',...tr({status:'acc',drv},'D',up({status:'here'})));T(false,'وقت مزور',...tr({status:'acc',drv},'D',up({status:'here',hr:old})));
T(true,'يعتذر قبل الوصول',...tr({status:'acc',drv},'D',up({status:'rejected',drv:null,dloc:null})));T(false,'يعتذر بعد الوصول',...tr({status:'here',drv},'D',up({status:'rejected',drv:null,dloc:null})));T(false,'يعتذر وقت الرحلة',...tr({status:'ride',drv},'D',up({status:'rejected',drv:null,dloc:null})));T(false,'غيره يعتذر عنه',...tr({status:'acc',drv},'E',up({status:'rejected',drv:null,dloc:null})));T(false,'يلغي الرحلة',...tr({status:'acc',drv},'D',up({status:'cancel'})));
T(true,'الزبون يحولها لغيره',...tr({status:'rejected'},'C',up({offer:'E',tried:['D'],status:'search'})));
T(true,'ما طلع بعد ٥ دقايق',...tr({status:'here',drv,hr:old},'D',up({status:'none',ns:true,ak:false})));T(false,'قبل ٥ دقايق',...tr({status:'here',drv,hr:nw},'D',up({status:'none',ns:true,ak:false})));T(false,'بلا وقت وصول',...tr({status:'here',drv},'D',up({status:'none',ns:true,ak:false})));T(false,'وقت الرحلة',...tr({status:'ride',drv,hr:old},'D',up({status:'none',ns:true,ak:false})));
T(true,'يطلب مرة ثانية',...tr({status:'none',ns:true},'C',up({offer:'E',tried:[],status:'search',ns:false})));T(true,'يلغي ويرجع رصيده',{...B,'trips/T':trip({status:'none',ns:true,pay:'w',paid:'ok',wl:4000}),'users/C':w(B['users/C'],{last:'T',cb:6000})},'C',up({status:'cancel'}),['users/C','up',{cb:10000}]);
T(false,'الزبون يحط ما طلع',...tr({status:'none'},'C',up({status:'search',offer:'E',tried:[],ns:true})));
const ev=(k,w,u)=>['ev/T_'+k+'_0','set',{t:'T',k,i:0,u,w,at}];
for(const k of['dcx','ns','np']){T(true,'سجل '+k,...tr({status:'here',drv},'D',ev(k,'d','D')));T(false,'الزبون يسجل '+k,...tr({status:'here',drv},'C',ev(k,'c','C')))}T(true,'سجل إلغاء الزبون',...tr({status:'here',drv},'C',ev('can','c','C')));
console.log('العدد',n,'مشاكل:',bad.length,bad);
