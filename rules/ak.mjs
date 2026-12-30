import{load,base,batch,trip,at,ts,T0}from'./lib.mjs';
const R=load('/home/claude/real/app/firestore.rules'),B=base(),bad=[];
const T=(want,t,o,u,d,x={})=>{const r=batch(R,{...B,'trips/T':trip({status:'here',drv:{name:'d'},...o}),...x},u,[['trips/T','up',d]]);if(r.ok!==want){bad.push(t);console.log('✗',t,r.why||'')}else console.log('✓',t)};
const P={'pins/T':{c:'1234',u:'C'}},W={pay:'w',paid:'ok',wl:4000};
T(true,'جاي',{},'C',{ak:true});T(false,'السايق يضغط جاي',{},'D',{ak:true});T(false,'غيره',{},'X',{ak:true});T(false,'قبل ما يوصل',{status:'acc'},'C',{ak:true});
T(true,'يبدي نقدي',{},'D',{status:'ride',sr:at});T(true,'النسخة القديمة',{},'D',{status:'ride'});T(false,'وقت مزور',{},'D',{status:'ride',sr:ts(T0+9e6)});
T(false,'مدفوعة بدون جاي ولا رمز',W,'D',{status:'ride',sr:at},P);T(true,'مدفوعة وجاي',{...W,ak:true},'D',{status:'ride',sr:at},P);T(true,'مدفوعة بالرمز',W,'D',{status:'ride',pin:'1234'},P);T(false,'رمز غلط',W,'D',{status:'ride',pin:'9999'},P);T(false,'السايق يحط جاي ويبدي',W,'D',{status:'ride',sr:at,ak:true},P);
T(true,'مو بالسيارة',{status:'ride',sr:ts(T0-6e4),ak:true},'C',{status:'here',ak:false,nb:true});T(false,'بعد ١١ دقيقة',{status:'ride',sr:ts(T0-66e4),ak:true},'C',{status:'here',ak:false,nb:true});T(false,'بدون وقت بداية',{status:'ride',ak:true},'C',{status:'here',ak:false,nb:true});T(false,'السايق يرجعها',{status:'ride',sr:at,ak:true},'D',{status:'here',ak:false,nb:true});T(false,'يلغي وهو بالطريق',{status:'ride',sr:at},'C',{status:'cancel'});T(false,'يغير الأجرة',{status:'ride',sr:at},'C',{status:'here',ak:false,nb:true,fare:1});
console.log('مشاكل',bad.length,bad);
