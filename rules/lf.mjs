import{load,base,batch,at,ts,T0}from'./lib.mjs';import{check}from'./rules.mjs';
const R=load('/home/claude/real/app/firestore.rules'),bad=[],w=(o,x)=>({...o,...x}),B0=base();let n=0;
const ok=(want,t,got,why='')=>{n++;if(got!==want){bad.push(t);console.log('✗',t,why)}else console.log('✓',t)};
const T=(want,t,db,u,...o)=>{const r=batch(R,db,u,o);ok(want,t,r.ok,r.why);return r.db};
const rd=(want,t,db,u,p,op='list')=>{const r=check(R,{path:p,op,uid:u,email:'',before:db,after:db,now:T0});ok(want,t+' '+op,r.ok,r.why)};
// D سائقة للنساء بس، E سائقة للكل، G سائق. N زبونة بعدها ما موثقة
const B=w(B0,{'users/F':w(B0['users/F'],{ver:'07700000005'}),'users/N':{name:'n',phone:'07700000009',role:'c',g:'f'},'users/M':{name:'m',phone:'07700000008',role:'c',g:'m'},
 'users/Z':{name:'z',phone:'07700000010',role:'c',g:'f',ver:'07700000010',off:true},
 'drivers/D':w(B0['drivers/D'],{fem:true,fw:true}),'drivers/E':w(B0['drivers/E'],{fem:true,fw:false}),'users/G':{name:'g',phone:'07700000011',role:'d',g:'m',ver:'07700000011'},'drivers/G':w(B0['drivers/D'],{name:'g',phone:'07700000011',fem:false})});
const o=(x={})=>({card:false,lat:32,lng:44,at,...x}),lv=(x={})=>({fem:false,card:false,lat:32,lng:44,at,...x});
const S=T(true,'للنساء تسجل نفسها',B,'D',['lf/D','set',o()]);const Q=T(true,'للكل تسجل نفسها',S,'E',['la/E','set',o()]);
T(false,'للنساء بمجموعة الكل',B,'D',['la/D','set',o()]);T(false,'للكل بمجموعة النساء',B,'E',['lf/E','set',o()]);T(false,'سائقة بالقديم',B,'D',['live/D','set',lv({fem:true})]);T(false,'سائقة بالقديم بدون صفة',B,'E',['live/E','set',lv({fem:true})]);
T(false,'اسم وية المكان',B,'D',['lf/D','set',o({name:'d'})]);T(false,'اسم وية المكان ٢',B,'E',['la/E','set',o({name:'e'})]);T(false,'باسم غيرها',B,'E',['lf/D','set',o()]);T(false,'سائق بمجموعة السائقات',B,'G',['la/G','set',o()]);T(false,'سائق بمجموعة النساء',B,'G',['lf/G','set',o()]);T(false,'زبونة تسجل',B,'F',['lf/F','set',o()]);T(false,'وقت كذب',B,'D',['lf/D','set',o({at:ts(1)})]);
T(true,'السائق عادي',B,'G',['live/G','set',lv()]);T(false,'السائق واسمه وية المكان',B,'G',['live/G','set',lv({name:'g'})]);T(false,'بدون رصيد',{...B,'drivers/D':w(B['drivers/D'],{cr:0})},'D',['lf/D','set',o()]);
for(const op of['get','list']){
 rd(true,'زبونة موثقة تلگى للنساء',Q,'F','lf/D',op);rd(true,'زبونة موثقة تلگى للكل',Q,'F','la/E',op);rd(false,'زبون موثق بمجموعة النساء',Q,'C','lf/D',op);rd(true,'زبون موثق يلگى للكل',Q,'C','la/E',op);
 for(const[u,t]of[['N','زبونة ما موثقة'],['Z','زبونة موقوفة'],['M','زبون ما موثق'],['G','سائق'],['Y','بدون حساب'],[null,'بدون دخول']]){rd(false,t+' للنساء',Q,u,'lf/D',op);rd(false,t+' للكل',Q,u,'la/E',op)}
 rd(true,'المدير',Q,'A','lf/D',op);rd(true,'المساعد',Q,'H','la/E',op);for(const[u,y]of[['F',true],['C',true],['M',false],['N',false],['Z',false],['E',false],['A',true],['H',true]])rd(y,'مكان السائق الرجل '+u,{...Q,'live/G':lv()},u,'live/G',op)}
rd(true,'نفسها',Q,'D','lf/D','get');rd(false,'سائقة ثانية',Q,'E','lf/D','get');
const V={...Q,'config/main':w(Q['config/main'],{verOn:false})};rd(true,'التوثيق مطفي: زبونة',V,'N','lf/D');rd(false,'التوثيق مطفي: زبون',V,'M','lf/D');
T(true,'تمسح نفسها',Q,'D',['lf/D','del']);T(false,'غيرها يمسحها',Q,'E',['lf/D','del']);T(true,'المدير يمسح',Q,'A',['la/E','del']);
const di=(x={})=>({name:'d',car:'k',fem:true,photo:'',rat:0,n:0,at,...x}),U=T(true,'سائقة بدليل الزبونات',Q,'D',['dirf/D','set',di()]);T(false,'سائقة بالدليل العام',Q,'D',['dir/D','set',di()]);T(false,'صورتها ما تنزل',Q,'D',['dirf/D','set',di({photo:'q'})]);T(false,'سائق بدليل السائقات',Q,'G',['dirf/G','set',di({name:'g'})]);T(true,'السائق بالدليل العام',Q,'G',['dir/G','set',di({name:'g',fem:false})]);
rd(true,'زبونة تشوف الدليل',U,'F','dirf/D');for(const u of['C','M','N','G','E'])rd(false,'غيرها بالدليل '+u,U,u,'dirf/D');rd(true,'نفسها بالدليل',U,'D','dirf/D','get');
T(true,'المدير ينقل القديم',{...Q,'dir/D':di()},'A',['dirf/D','set',di()],['dir/D','del']);rd(true,'رقم النسخة',B,'C','rv/168','get');
console.log('العدد',n,'مشاكل:',bad.length,bad);
