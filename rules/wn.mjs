/* رقم المحفظة: ٨ أرقام بس. القصير القديم ما ينكتب من جديد */
import{load,base,batch}from'./lib.mjs';
const R=load('/home/claude/real/app/firestore.rules'),bad=[],B=base();
const T=(want,t,db,u,...o)=>{const r=batch(R,db,u,o,0);if(r.ok!==want){bad.push(t);console.log('✗',t,r.why||'')}else console.log('✓',t);return r.db};
const mk=(i,u='C',nm='c',r='c')=>[['dc/'+i,'set',{u,nm,r}],['users/'+u,'up',{wn:i}]],one=(i,u='C',nm='c',r='c')=>['dc/'+i,'set',{u,nm,r}];
for(const i of['482','4827','48271','482711','4827115','482711533'])T(false,'طول '+i.length,B,'C',one(i));T(false,'٤ وية حسابه',B,'C',...mk('4827'));T(false,'٥ وية حسابه',B,'C',...mk('48271'));T(false,'يكتب wn',B,'C',['users/C','up',{wn:'4827'}]);
T(true,'٨ زبون',B,'C',one('12345678'));T(true,'٨ سائق',B,'D',one('12345678','D','d','d'));T(false,'اسم غيره',B,'C',one('12345678','C','x'));T(false,'لغيره',B,'C',one('12345678','X','x'));T(false,'حروف',B,'C',one('1234567a'));T(false,'مأخوذ',{...B,'dc/12345678':{u:'X',nm:'x',r:'c'}},'C',one('12345678'));
console.log('مشاكل:',bad.length,bad);
