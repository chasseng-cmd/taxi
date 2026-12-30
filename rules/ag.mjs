import{load,base,batch,trip,at,ts,T0}from'./lib.mjs';
const R=load('/home/claude/real/app/firestore.rules'),bad=[],w=(o,x)=>({...o,...x}),B=base();
const b={...B,'agents/X':{nm:'x',ph:'',bal:30000,on:true,lx:''},'dc/12345678':{u:'D',nm:'d',r:'d'},'upin/X':{c:'1234',n:1,g:'1234',by:'X',at,tr:''},'upin/D':{c:'1234',n:1,g:'1234',by:'D',at,tr:''},'upin/C':{c:'1234',n:1,g:'1234',by:'C',at,tr:''}};
const T=(want,t,db,u,...o)=>{const r=batch(R,db,u,o);if(r.ok!==want){bad.push(t);console.log('✗',t,want?'انرفض':'نفذ!',r.why||'')}else console.log('✓',t);return r.db};
const c={card:'',ser:'',v:5000,by:'X',nm:'x',at,k:'dr',cm:250,drv:'D',dn:'d'};const P=(o={},cr=13000,bal=25250)=>[['tcc/Z','set',w(c,o)],['agents/X','up',{bal,lx:'Z'}],['drivers/D','up',{cr,tp:'Z'}],['upin/X','up',{n:0,g:''}]];
const d=T(true,'وكيل يشحن سائق',b,'X',...P());
T(false,'بدون خصم من الوكيل',b,'X',P()[0],P()[2],P()[3]);T(false,'بدون ما يوصل للسائق',b,'X',P()[0],P()[1],P()[3]);T(false,'عمولة أكبر',b,'X',...P({cm:1000},13000,26000));T(false,'رصيد أكبر للسائق',b,'X',...P({},23000));
T(false,'وكيل يشحن نفسه',{...b,'agents/D':b['agents/X']},'D',['tcc/Z','set',w(c,{by:'D'})],['agents/D','up',{bal:25250,lx:'Z'}],['drivers/D','up',{cr:13000,tp:'Z'}]);
T(false,'شخص مو وكيل',b,'C',['tcc/Z','set',w(c,{by:'C'})],['drivers/D','up',{cr:13000,tp:'Z'}]);T(false,'نفس العملية مرتين',d,'X',['drivers/D','up',{cr:18000,tp:'Z'}]);T(false,'وكيل يخصم من سائق',b,'X',...P({v:-5000,cm:-250},3000,34750));
T(false,'موقوف',{...b,'agents/X':w(b['agents/X'],{on:false})},'X',...P());T(false,'وقت الطوارئ',{...b,'config/main':w(b['config/main'],{stop:true})},'X',...P());T(false,'أكثر من رصيده',b,'X',...P({v:40000,cm:2000},48000,-8000));
// السلفة
const L=(o={})=>({...b,'drivers/D':w(B['drivers/D'],{cr:100,nt:10,...o})}),ln=(o={})=>['drivers/D','up',{cr:5100,ln:5000,lnn:10,lna:at,ltp:'',...o}];
const l=T(true,'سلفة بعد ١٠ رحلات',L(),'D',ln());T(false,'بعد ٩ رحلات',L({nt:9}),'D',ln({lnn:9}));T(false,'أكثر من ٥ آلاف',L(),'D',ln({ln:6000,cr:6100}));T(false,'رصيد أكثر من السلفة',L(),'D',ln({cr:9100}));T(false,'سلفة ثانية وعليه قديمة',l,'D',ln({cr:10100}));
T(false,'سلفة ثانية بدون ١٠ جديدة',{...l,'drivers/D':w(l['drivers/D'],{ln:0})},'D',ln({cr:10100}));T(false,'موقوفة عنه',L({lnoff:true}),'D',ln());T(false,'يزيد عداد رحلاته',L({nt:5}),'D',['drivers/D','up',{nt:50}]);
T(true,'يرجع السلفة',{...l,'drivers/D':w(l['drivers/D'],{cr:8000,tp:'Z'})},'D',['drivers/D','up',{cr:3000,ln:0,ltp:'Z'}]);T(true,'يرجع جزء',{...l,'drivers/D':w(l['drivers/D'],{cr:2000})},'D',['drivers/D','up',{cr:0,ln:3000,ltp:'Z'}]);T(false,'يمسح السلفة بدون خصم',l,'D',['drivers/D','up',{ln:0,cr:5100,ltp:''}]);
T(false,'يهدي رصيد وعليه سلفة',{...b,'drivers/D':w(B['drivers/D'],{cr:12000,ln:5000})},'D',['gifts/Z','set',{fr:'D',name:'d',toM:'07700000004@phone.banat-taxi.app',toP:'07700000004',amt:1000,status:'new',by:'',at,k:'cr'}],['drivers/D','up',{cr:11000,gl:'Z'}]);
const rd={...b,'trips/T':trip({status:'ride'})};T(true,'نهاية رحلة وعداد',rd,'D',['trips/T','up',{status:'done'}],['drivers/D','up',{cr:7400,lt:'T',nt:1}]);T(false,'عداد برحلتين',rd,'D',['trips/T','up',{status:'done'}],['drivers/D','up',{cr:7400,lt:'T',nt:2}]);T(true,'نهاية رحلة نسخة قديمة',rd,'D',['trips/T','up',{status:'done'}],['drivers/D','up',{cr:7400,lt:'T'}]);
T(true,'رمز سائق',b,'E',['dc/11112222','set',{u:'E',nm:'e',r:'d'}]);T(false,'رمز باسم غيره',b,'E',['dc/11112222','set',{u:'D',nm:'d',r:'d'}]);T(true,'زبون يسوي رمز',b,'C',['dc/11112222','set',{u:'C',nm:'c',r:'c'}]);T(false,'زبون يسوي رمز سائق',b,'C',['dc/11112222','set',{u:'C',nm:'c',r:'d'}]);T(false,'ياخذ رمز غيره',b,'E',['dc/12345678','set',{u:'E',nm:'e',r:'d'}]);
// نسبة المناذرة
const tt=(f,t,com,fare=2500)=>['trips/N','set',trip({from:{n:f,at:[32,44]},to:{n:t,at:[32,44]},com,fare})];const M='المناذرة';T(false,'١٠٪ داخل المناذرة',b,'C',tt(M,M,10));T(true,'١٥٪ داخل المناذرة',b,'C',tt(M,M,15));T(false,'١٠٪ برا المناذرة',b,'C',tt(M,'النجف',10,6000));T(true,'١٥٪ برا',b,'C',tt(M,'النجف',15,6000));T(false,'بدون نسبة',b,'C',tt(M,M,0));
console.log('مشاكل:',bad.length,bad);
