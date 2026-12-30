import{load,base,batch,trip,at,ts,T0}from'./lib.mjs';
const R=load('/home/claude/real/app/firestore.rules'),bad=[],w=(o,x)=>({...o,...x}),B=base();let n=0; // نسبة ٤٠٠٠ = ٦٠٠، الرصيد ٨٠٠٠
const T=(want,t,db,u,...o)=>{n++;const r=batch(R,db,u,o,0);if(r.ok!==want){bad.push(t);console.log('✗',t,want?'انرفض':'نفذ!',r.why||'')}return r.db};
const drv={name:'d',phone:'07700000003',plate:'1',car:'k',fem:false,payTo:''},db=(o={},x={})=>({...B,'trips/T':trip({status:'here',drv,...o}),...x});
const go=(cp,cr,o={})=>[['trips/T','up',{status:'ride',sr:at,...(cp==null?{}:{cp}),...o}],...(cr==null?[]:[['drivers/D','up',{cr,sx:'T'}]])];
T(true,'تبدي وتنخصم',db(),'D',...go(600,7400));T(true,'نسخة قديمة بلا خصم',db(),'D',...go(null,null));
T(false,'تنكتب وما تنخصم',db(),'D',...go(600,null));T(false,'تنخصم أقل',db(),'D',...go(600,7900));T(false,'يزيد رصيده',db(),'D',...go(600,9000));T(false,'أكثر من النسبة',db(),'D',...go(700,7300));T(false,'سالب',db(),'D',...go(-600,8600));T(false,'صفر',db(),'D',...go(0,8000));
T(false,'خصم بلا رحلة',db(),'D',['drivers/D','up',{cr:7400,sx:'T'}]);T(false,'سايق ثاني',db(),'E',...go(600,7400));T(false,'قبل الوصول',db({status:'acc'}),'D',...go(600,7400));T(false,'مو رحلته',db({offer:'E'}),'D',...go(600,7400));
T(true,'مدفوعة مقدم والزبون جاي',db({pay:'w',paid:'ok',wl:4000,ak:true},{'pins/T':{c:'1'}}),'D',...go(600,7400));T(false,'مدفوعة مقدم بلا تأكيد',db({pay:'w',paid:'ok',wl:4000},{'pins/T':{c:'1'}}),'D',...go(600,7400));
// النهاية
const D1=w(B['drivers/D'],{cr:7400,sx:'T'}),rd=(o={})=>db({status:'ride',cp:600,sr:ts(T0-6e5),...o},{'drivers/D':D1}),end=(cr,o={})=>[['trips/T','up',{status:'done',...o}],['drivers/D','up',{cr,lt:'T',nt:1}]];
T(true,'النهاية ما تخصم مرة ثانية',rd(),'D',...end(7400));T(false,'ياخذها بالنهاية',rd(),'D',...end(8000));T(false,'تنتهي بلا حساب',rd(),'D',['trips/T','up',{status:'done'}]);
T(true,'زادت الأجرة ٢٠٠٠: الفرق ٣٠٠',rd({fare:6000,xf:2000}),'D',...end(7100));T(false,'زادت وما انخصم الفرق',rd({fare:6000,xf:2000}),'D',...end(7400));T(true,'مدفوعة من الرصيد',rd({pay:'w',paid:'ok',wl:4000}),'D',...end(11400));T(true,'وية نقاط الزبون',rd({disc:400}),'D',...end(7800));
T(true,'رحلة قديمة بلا خصم أول',db({status:'ride'}),'D',...end(7400));
{const b={...rd(),'users/D':w(B['users/D'],{bal:1000})};T(true,'نقاط السايق تسدد وترجع من رصيده',b,'D',['trips/T','up',{status:'done',dp:600}],['drivers/D','up',{cr:8000,lt:'T',nt:1}],['users/D','up',{bal:400,last:'T'}])}
// مو بالسيارة
const nb=(o={})=>db({status:'here',cp:600,nb:true,ak:false,...o},{'drivers/D':D1}),bk=(cr,o={})=>[['trips/T','up',{cp:0,...o}],['drivers/D','up',{cr,sx:'T'}]];
T(true,'ترجع',nb(),'D',...bk(8000));T(true,'ترجع بعد ما لغى',nb({status:'cancel'}),'D',...bk(8000));T(false,'ترجع أكثر',nb(),'D',...bk(9000));T(false,'ترجع والزبون ما گال',nb({nb:false}),'D',...bk(8000));T(false,'ترجع والرحلة ماشية',nb({status:'ride'}),'D',...bk(8000));T(false,'ترجع بعد النهاية',nb({status:'done'}),'D',...bk(8000));T(false,'ترجع مرتين',nb({cp:0}),'D',...bk(8000));T(false,'يرجع بلا تصفير',nb(),'D',['drivers/D','up',{cr:8000,sx:'T'}]);
T(true,'تبدي ثاني مرة بعد الرجوع',nb({cp:0}),'D',['trips/T','up',{status:'ride',sr:at,cp:600,nb:false}],['drivers/D','up',{cr:6800,sx:'T'}]);T(true,'تبدي وبعدها ما رجعت',nb(),'D',['trips/T','up',{status:'ride',sr:at,nb:false}]);
T(false,'ترجع بعد إلغاء الإدارة',nb({status:'cancel',nb:false}),'D',...bk(8000));
T(false,'الزبون يصفرها',nb(),'C',['trips/T','up',{cp:0}]);T(true,'الإدارة ترجعها',rd(),'A',['trips/T','up',{status:'cancel',cpb:true}],['drivers/D','up',{cr:8000}]);T(false,'السايق يكتب cpb',rd(),'D',['trips/T','up',{cpb:true}]);
T(false,'الزبون يفتح طلب بيه cp',{...B},'C',['trips/Z','set',trip({cp:600,offer:'E'})]);
const q=(m,o={})=>db({status:'ride',cp:600,sr:ts(T0-m*6e4),...o},{'drivers/D':D1}),no=['trips/T','up',{status:'here',ak:false,nb:true}],in_=v=>['trips/T','up',{inn:v}];
T(true,'لا بعد ٥ دقايق',q(5),'C',no);T(false,'لا بعد ١١ دقيقة',q(11),'C',no);T(true,'نعم',q(1),'C',in_(true));T(false,'لا بعد ما گال نعم',q(2,{inn:true}),'C',no);T(false,'يغير جوابه',q(2,{inn:true}),'C',in_(false));T(true,'لا متأخرة تنكتب',q(20),'C',in_(false));T(false,'السايق يجاوب بداله',q(1),'D',in_(true));T(false,'يجاوب قبل الرحلة',db(),'C',in_(true));T(false,'جواب غلط',q(1),'C',in_('x'));
T(true,'بلاغ مو بالسيارة',q(20),'C',['ev/T_nin_0','set',{t:'T',k:'nin',i:0,u:'C',w:'c',at}]);T(false,'السايق يبلغ بداله',q(20),'D',['ev/T_nin_0','set',{t:'T',k:'nin',i:0,u:'D',w:'d',at}]);
console.log('الكل',n,'مشاكل',bad.length,bad);
