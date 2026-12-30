import{load,base,batch,trip}from'./lib.mjs';
const R=load('/home/claude/real/app/firestore.rules'),B=base(),bad=[];
const T=(want,t,o,u,d,x={})=>{const r=batch(R,{...B,'trips/T':trip({status:'ride',drv:{name:'d'},...o})},u,[['trips/T','up',d]]);if(r.ok!==want){bad.push(t);console.log('✗',t,r.why||'')}else console.log('✓',t)};
for(const s of['acc','here','ride','done'])T(true,'الزبون يغير '+s,{status:s},'C',{pv:'m'});
T(true,'من تحويل إلى نقد',{pay:'m',paid:'no'},'C',{pv:'c'});T(false,'غيره يغير',{},'X',{pv:'m'});T(false,'السايق يغير وقت الرحلة',{},'D',{pv:'m'});T(false,'قيمة غريبة',{},'C',{pv:'free'});T(false,'مدفوعة',{status:'done',paid:'ok'},'C',{pv:'m'});T(false,'مدفوعة من الرصيد مسبقاً',{pay:'w',paid:'ok',wl:4000},'C',{pv:'c'});T(false,'يغير الأجرة وياها',{},'C',{pv:'m',fare:1});T(false,'يغير الدفع وياها',{},'C',{pv:'m',paid:'ok'});T(false,'ملغية',{status:'cancel'},'C',{pv:'m'});
T(true,'السايق يستلم نقد',{status:'done'},'D',{paid:'ok',pv:'c'});T(true,'يستلم تحويل',{status:'closed'},'D',{paid:'ok',pv:'m'});T(true,'النسخة القديمة',{status:'done'},'D',{paid:'ok'});T(false,'سايق ثاني',{status:'done'},'E',{paid:'ok',pv:'c'});T(false,'قبل ما تخلص',{},'D',{paid:'ok',pv:'c'});T(false,'السايق يغير بدون استلام',{status:'done'},'D',{pv:'m'});T(false,'رصيد مسبق',{status:'done',pay:'w',paid:'ok',wl:4000},'D',{paid:'ok',pv:'c'});
console.log('مشاكل',bad.length,bad);
