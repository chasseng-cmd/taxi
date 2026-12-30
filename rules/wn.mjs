import{load,base,batch,at}from'./lib.mjs';
const R=load('/home/claude/real/app/firestore.rules'),bad=[],B=base();
const T=(want,t,db,u,...o)=>{const r=batch(R,db,u,o,0);if(r.ok!==want){bad.push(t);console.log('✗',t,r.why||'')}else console.log('✓',t);return r.db};
const mk=(i,u='C',nm='c',r='c')=>[['dc/'+i,'set',{u,nm,r}],['users/'+u,'up',{wn:i}]];
const a=T(true,'أول رقم ٤',B,'C',...mk('4827'));T(true,'خمسة',B,'C',...mk('48271'));T(true,'سايق',B,'D',...mk('4827','D','d','d'));T(false,'ثاني رقم',a,'C',...mk('4828'));T(false,'رقم مأخوذ',a,'X',...mk('4827','X','x'));T(false,'بدون تسجيله بحسابه',B,'C',mk('4827')[0]);T(false,'تسجيل بدون رقم',B,'C',mk('4827')[1]);T(false,'ثلاثة',B,'C',...mk('482'));T(false,'ستة',B,'C',...mk('482711'));T(false,'اسم غيره',B,'C',['dc/4827','set',{u:'C',nm:'x',r:'c'}],['users/C','up',{wn:'4827'}]);T(false,'لغيره',B,'C',['dc/4827','set',{u:'X',nm:'x',r:'c'}],['users/X','up',{wn:'4827'}]);T(true,'القديم ٨',B,'C',['dc/12345678','set',{u:'C',nm:'c',r:'c'}]);T(false,'يغير رصيده وياه',B,'C',mk('4827')[0],['users/C','up',{wn:'4827',cb:99999}]);
console.log('مشاكل:',bad.length,bad);
