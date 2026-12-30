import{load,base,batch,trip,at,ts,T0}from'./lib.mjs';
const R=load('/home/claude/real/app/firestore.rules'),bad=[],w=(o,x)=>({...o,...x}),day=Math.floor(T0/864e5),B=base();
const T=(want,t,db,u,...o)=>{const r=batch(R,db,u,o,0);if(r.ok!==want){bad.push(t);console.log('✗',t,want?'انرفض':'نفذ!',r.why||'')}else console.log('✓',t);return r.db};
B['users/D'].bal=1000; // نسبة ٤٠٠٠ = ٦٠٠
const rd=(o={},b=B)=>({...b,'trips/T':trip({status:'ride',...o})}),end=(dp,cr,bal,x={})=>[['trips/T','up',{status:'done',...(dp?{dp}:{}),...x}],['drivers/D','up',{cr,lt:'T',nt:1}],...(bal==null?[]:[['users/D','up',{bal,last:'T'}]])];
T(true,'بدون نقاط',rd(),'D',...end(0,7400,null));T(true,'النقاط تسدد الكل',rd(),'D',...end(600,8000,400));T(true,'قسم من النقاط',rd(),'D',...end(200,7600,800));
T(false,'أكثر من النسبة',rd(),'D',...end(700,8100,300));T(false,'بدون خصم النقاط',rd(),'D',...end(600,8000,null));T(false,'ينقص نقاط أقل',rd(),'D',...end(600,8000,900));T(false,'رصيده يزيد أكثر',rd(),'D',...end(600,9000,400));T(false,'سالب',rd(),'D',...end(-600,6800,1600));
T(false,'نقاط ما عنده',rd({}, {...B,'users/D':w(B['users/D'],{bal:100})}),'D',...end(600,8000,-500));
T(true,'وية نقاط الزبون',rd({disc:400}),'D',...end(200,8000,800));T(false,'المجموع يعبر النسبة',rd({disc:400}),'D',...end(600,8400,400));T(false,'رحلة بدون نسبة',rd({com:0}),'D',...end(600,8600,400));
T(true,'وية دفع من الرصيد',rd({pay:'w',paid:'ok',wl:4000}),'D',...end(600,12000,400));
T(false,'الزبون يكتب نقاط السايق',rd(),'C',['trips/T','up',{dp:600}]);T(false,'بعد ما خلصت',{...B,'trips/T':trip({status:'done'})},'D',['trips/T','up',{dp:600}],['users/D','up',{bal:400,last:'T'}]);
T(false,'رحلتين بنقاط وحدة',{...rd(),'trips/U':trip({status:'ride'})},'D',['trips/T','up',{status:'done',dp:600}],['trips/U','up',{status:'done',dp:600}],['drivers/D','up',{cr:8000,lt:'T',nt:1}],['users/D','up',{bal:400,last:'T'}]);
// زبون لسايق
const P={'upin/C':{c:'1234',n:1,g:'1234',by:'C',at,tr:''}},b={...B,...P},cd=(o={},cb=8000,cr=7000,s=2000)=>[['mv/m_Z','set',{fr:'C',to:'E',frn:'c',ton:'e',v:2000,k:'cd',at,...o}],[`mvd/C_${day}`,'set',{s,lx:'m_Z'}],['users/C','up',{cb,mx:'m_Z'}],['drivers/E','up',{cr,tp:'m_Z'}],['upin/C','up',{n:0,g:''}]];
T(true,'زبون يحول لسايق',b,'C',...cd());T(false,'يوصل أكثر',b,'C',...cd({},8000,9000));T(false,'ينخصم أقل',b,'C',...cd({},9000));T(false,'سايق موقوف',{...b,'drivers/E':w(B['drivers/E'],{ok:-1})},'C',...cd());T(false,'بدون رقم سري',B,'C',...cd());T(false,'مطفي',{...b,'config/main':w(B['config/main'],{mvo:{cd:false}})},'C',...cd());T(false,'نقاط تصير رصيد سايق',b,'C',...cd({k:'pp'}));T(false,'يخصم نقاط بدل رصيد',b,'C',cd()[0],cd()[1],['users/C','up',{bal:-1000,mx:'m_Z'}],cd()[3],cd()[4]);
T(false,'السايق يحول نقاطه لرصيده',{...B,'upin/D':{c:'1',n:1,g:'1',by:'D',at,tr:''}},'D',['users/D','up',{bal:0,mx:'m_Z'}],['drivers/D','up',{cr:9000,mx:'m_Z'}]);
// كل خصم لعملية وحدة
const gf=['gifts/Z','set',{fr:'D',name:'d',toM:'07700000002@phone.banat-taxi.app',toP:'07700000002',amt:600,status:'new',by:'',at}];
T(false,'عمليتين سوا',rd(),'D',['trips/T','up',{status:'done',dp:600}],['drivers/D','up',{cr:8000,lt:'T',nt:1}],['users/D','up',{bal:400,gl:'Z'}],gf);T(true,'هدية وحدها',rd(),'D',['users/D','up',{bal:400,gl:'Z'}],gf);
// استقبال الطلبات: رصيد صفر ونقاط
const lv=['live/D','set',{name:'d',fem:false,card:false,lat:32,lng:44,at}];
T(true,'رصيد صفر وعنده ١٠٠٠ نقطة',{...B,'drivers/D':w(B['drivers/D'],{cr:0})},'D',lv);T(false,'رصيد صفر ونقاط قليلة',{...B,'drivers/D':w(B['drivers/D'],{cr:0}),'users/D':w(B['users/D'],{bal:900})},'D',lv);
console.log('مشاكل:',bad.length,bad);
