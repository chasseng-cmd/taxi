/* أجرة اللي نزل قبل الوجهة، من نفس دالة التطبيق: كيلومتر، سعر ثابت، ذهاب وإياب، انتظار، تصنيف */
import fs from'fs';const s=fs.readFileSync(new URL('../app.js',import.meta.url),'utf8'),i=s.indexOf('egF=(t,g,r)=>'),src=s.slice(i+4,s.indexOf('},\n',i)+1);
const N=v=>Number.isFinite(+v)?+v:0,kfO=()=>1500,kfR=()=>250,kmF=k=>Math.max(250,Math.round((1500+350*k)/250)*250),kadd=k=>({v:1000,e:-500})[k]||0,isRt=t=>t.label.startsWith('ذهاب وإياب');
const F=new Function('N','kfO','kfR','kmF','kadd','isRt','return '+src)(N,kfO,kfR,kmF,kadd,isRt);let bad=0;const T=(n,o,g,r,w)=>{const v=F({label:'مسافة الطريق ٢٠ كم',kind:'s',...o},g,r);if(v!==w){bad++;console.log('✗',n,v,w)}else console.log('✓',n,v)};
T('كيلومتر، ١٠ من ٢٠',{fare:8500},10,20,5000);T('كيلومتر، ما مشى',{fare:8500},0,20,1500);T('لف بزيادة: ما تزيد عن الأصل',{fare:8500},40,20,8500);T('مميز، ١٠ كم',{fare:9500,kind:'v'},10,20,6000);T('اقتصادي قليل: ما ينزل عن الفتحة',{fare:8000,kind:'e'},1,20,1500);
const X={label:'النجف و الكوفة، سعر ثابت'};T('ثابت، نص الطريق',{...X,fare:6000},5,10,3000);T('ثابت، ثلث',{...X,fare:6000},3.3,10,2000);T('ثابت، أول الطريق',{...X,fare:6000},.4,10,1500);T('ثابت، كله',{...X,fare:6000},12,10,6000);
T('ذهاب وإياب، وصل الوجهة وما رجع',{label:'ذهاب وإياب، مسافة الطريق ٢٠ كم',fare:17000},20,40,8500);T('وياها انتظار ١٠٠٠',{label:'ذهاب وإياب، مسافة الطريق ٢٠ كم',fare:18000,wx:1000},20,40,9500);T('أجرة أقل من الفتحة تبقى',{...X,fare:1000},.1,10,1000);
console.log('مشاكل',bad);process.exit(bad?1:0);
