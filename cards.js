/*v167*//* كارتات التعبئة: صفحة A4 بيها ١٠ كارتات. خفيفة الحبر، ومكان الشطب ثابت ٦٠×١٠ ملم */
const load=src=>new Promise((ok,no)=>{const i=new Image();i.onload=()=>ok(i);i.onerror=()=>ok(null);i.src=src}),K=200/25.4,W=Math.round(210*K),H=Math.round(297*K),FC='Cairo, Tahoma, sans-serif',F='TKD, '+FC,ft=s=>/[A-Za-z]/.test(s)?FC:F,tkd=()=>Promise.all(['500','800'].map(w=>document.fonts.load(w+' 30px TKD','1'))),ar=n=>String(n).replace(/\B(?=(\d{3})+(?!\d))/g,'٬').replace(/\d/g,d=>'٠١٢٣٤٥٦٧٨٩'[d]);
/* دائرة نوع الكارت: دائم أو مؤقت */
const badge=(x,s,X,Y,r,perm,z)=>{x.save();x.beginPath();x.arc(X,Y,r,0,7);x.fillStyle=perm?'#fff':'#ffc44d';x.fill();x.lineWidth=r*.11;x.strokeStyle=perm?'#0c6a5a':'#8a1538';x.stroke();x.font=`900 ${z}px ${F}`;x.textAlign='center';x.textBaseline='middle';x.direction='rtl';x.fillStyle=perm?'#0c6a5a':'#35071a';x.fillText(s,X,Y+r*.04);x.restore()};
export async function cardsPdf(L,v,kd){const M=kd==='d'?'#142F59':'#8a1538',NM=kd==='d'?'كارت السائق':kd==='c'?'كارت الزبون':'كارت مشوار ورقي';try{await tkd();await Promise.all([document.fonts.load('800 40px Cairo','نص'),document.fonts.load('600 20px Cairo','نص')])}catch(e){}
 const logo=await load('icon-192.png?v=4'),qr=await load('qr.png'),out=[];
 for(let p=0;p<L.length;p+=10){const c=document.createElement('canvas');c.width=W;c.height=H;const x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,W,H);
  const t=(s,X,Y,z,w=600,al='right',col='#2b0b17',dir='rtl')=>{x.font=`${w} ${z*K}px ${ft(s)}`;x.textAlign=al;x.direction=dir;x.fillStyle=col;x.textBaseline='middle';x.fillText(s,X*K,Y*K)};
  L.slice(p,p+10).forEach((k,i)=>{const w=88,h=54,X=(210-2*w-6)/2+(i%2)*(w+6),Y=8+(i/2|0)*(h+2.5),R=X+w-4;x.save();x.strokeStyle=kd?M:'#d79a1e';x.lineWidth=(kd?.6:.35)*K;x.beginPath();x.roundRect(X*K,Y*K,w*K,h*K,3*K);x.stroke();
   if(logo)x.drawImage(logo,(R-11)*K,(Y+3)*K,11*K,11*K);t('تكسي مشوار بنات',R-13,Y+6.4,3.5,800);t(NM,R-13,Y+12,kd?4.6:3,kd?900:600,'right',kd?M:'#2b0b17');t(ar(v),X+5,Y+7,6.8,900,'left',M,'ltr');badge(x,'مؤقت',(X+35)*K,(Y+9)*K,6.3*K,false,3.7*K);t('دينار',X+5,Y+13.4,3.2,700,'left',M);
   x.setLineDash([1.6*K,1*K]);x.strokeStyle=M;x.strokeRect((X+14)*K,(Y+18)*K,60*K,10*K);x.setLineDash([]);t(k.c.replace(/(\d{4})(?=\d)/g,'$1 '),X+44,Y+23.2,5.6,800,'center','#111','ltr');
   ['١. افتح التطبيق، وبعدها حسابي',kd==='d'?'٢. محفظتي، وبعدها «كارت ورقي مؤقت»':'٢. اضغط «كارت مشوار ورقي مؤقت»','٣. اشطب واكتب الـ ١٤ رقم'].forEach((s,j)=>t(s,R,Y+32.6+j*5,3.1));if(qr)x.drawImage(qr,(X+4)*K,(Y+31)*K,16*K,16*K);
   t(kd==='d'?'للسواق بس، ومرة وحدة':kd==='c'?'للزبائن بس، ومرة وحدة. لا تنطي الرمز لأحد':'الكارت يشتغل مرة وحدة بس',R,Y+49.6,2.6,600,'right','#6b4a55');t(k.ser,X+4,Y+50.4,2.8,700,'left','#6b4a55','ltr');x.restore()});
  out.push(new Uint8Array(await(await new Promise(r=>c.toBlob(r,'image/jpeg',.9))).arrayBuffer()))}
 return wrap(out)}
function wrap(out){const enc=new TextEncoder(),o=[],off=[];let len=0;const put=v=>{const b=typeof v==='string'?enc.encode(v):v;o.push(b);len+=b.length},obj=(n,f)=>{off[n]=len;put(n+' 0 obj\n');f();put('\nendobj\n')},A='595.28 841.89';
 put('%PDF-1.4\n');obj(1,()=>put('<</Type/Catalog/Pages 2 0 R>>'));obj(2,()=>put(`<</Type/Pages/Count ${out.length}/Kids[${out.map((_,i)=>3+i*3+' 0 R').join(' ')}]>>`));
 out.forEach((b,i)=>{const n=3+i*3,s='q 595.28 0 0 841.89 0 0 cm /I Do Q';obj(n,()=>put(`<</Type/Page/Parent 2 0 R/MediaBox[0 0 ${A}]/Resources<</XObject<</I ${n+2} 0 R>>>>/Contents ${n+1} 0 R>>`));obj(n+1,()=>put(`<</Length ${s.length}>>stream\n${s}\nendstream`));obj(n+2,()=>{put(`<</Type/XObject/Subtype/Image/Width ${W}/Height ${H}/ColorSpace/DeviceRGB/BitsPerComponent 8/Filter/DCTDecode/Length ${b.length}>>stream\n`);put(b);put('\nendstream')})});
 const at=len,k=3+out.length*3;put(`xref\n0 ${k}\n0000000000 65535 f \n`);for(let i=1;i<k;i++)put(String(off[i]).padStart(10,'0')+' 00000 n \n');put(`trailer<</Size ${k}/Root 1 0 R>>\nstartxref\n${at}\n%%EOF`);return new Blob(o,{type:'application/pdf'})}

/* صورة الكارت الإلكتروني: تنرسل بالواتساب وبيها الرمز */
export async function ecardPng({c,v,name,ph,ser}){try{await tkd();await Promise.all(['900 90px','800 40px','600 30px'].map(f=>document.fonts.load(f+' Cairo','نص ١')))}catch(e){}
 const logo=await load('icon-192.png?v=4'),W=1080,H=900,n=document.createElement('canvas');n.width=W;n.height=H;const x=n.getContext('2d');x.fillStyle='#faf4f5';x.fillRect(0,0,W,H);
 x.save();x.beginPath();x.roundRect(40,40,1000,820,54);x.clip();const g=x.createLinearGradient(40,40,1040,860);g.addColorStop(0,'#a01a45');g.addColorStop(1,'#55082a');x.fillStyle=g;x.fillRect(40,40,1000,820);x.strokeStyle='#ffc44d26';x.lineWidth=70;x.beginPath();x.arc(150,820,280,0,7);x.stroke();x.restore();
 const t=(s,X,Y,z,w,col='#fff',al='right',dir='rtl')=>{x.font=`${w} ${z}px ${ft(s)}`;x.textAlign=al;x.direction=dir;x.fillStyle=col;x.textBaseline='middle';x.fillText(s,X,Y)};
 if(logo){x.save();x.beginPath();x.roundRect(866,88,126,126,30);x.clip();x.drawImage(logo,866,88,126,126);x.restore()}
 t('تكسي مشوار بنات',838,128,50,800);t('كارت مشوار إلكتروني',838,186,32,600,'#ffdb91');badge(x,'مؤقت',165,160,82,false,46);t(ar(v),992,320,132,900,'#ffd270','right','ltr');const w=x.measureText(ar(v)).width;t('دينار',992-w-28,340,46,800);
 x.fillStyle='#fff';x.beginPath();x.roundRect(88,440,904,170,30);x.fill();t('رمز الكارت',W/2,474,28,600,'#7a5260','center');t(c.replace(/(\d{4})(?=\d)/g,'$1 '),W/2,548,76,800,'#35071a','center','ltr');
 t('خاص بـ',992,668,28,600,'#ffdb91');let nm=name;x.font=`800 42px ${F}`;while(nm.length>3&&x.measureText(nm).width>560)nm=nm.slice(0,-1);t(nm,992,716,42,800);t(ph.slice(0,4)+' ••• '+ph.slice(-4),992,768,34,600,'#fff','right','ltr');
 t('رقم الكارت',88,668,28,600,'#ffdb91','left');t(ser,88,716,42,800,'#fff','left','ltr');t('من «حسابي». يشتغل بحساب هذا الرقم بس، ومرة وحدة.',W/2,824,28,600,'#ffdb91','center');
 return new Promise(r=>n.toBlob(r,'image/png'))}

/* بطاقة المشوار: صفحة الوجه (باركود ورقم)، وبعدها صفحة الظهر (الرقم السري تحت الحك) */
export async function tcPdf(L,{url,tel,ig}){try{await tkd();await Promise.all(['900 40px','800 40px','600 20px'].map(f=>document.fonts.load(f+' Cairo','نص')))}catch(e){}
 const logo=await load('icon-192.png?v=4'),out=[],w=86,h=54,m='#8a1538',P='#fff';
 for(let p=0;p<L.length;p+=10)for(const back of[false,true]){const c=document.createElement('canvas');c.width=W;c.height=H;const x=c.getContext('2d');x.fillStyle=P;x.fillRect(0,0,W,H);
  const t=(s,X,Y,z,b=600,al='right',col='#2b0b17',dir='rtl')=>{x.font=`${b} ${z*K}px ${ft(s)}`;x.textAlign=al;x.direction=dir;x.fillStyle=col;x.textBaseline='middle';x.fillText(s,X*K,Y*K)},rr=(X,Y,a,b,r)=>{x.beginPath();x.roundRect(X*K,Y*K,a*K,b*K,r*K)};
  L.slice(p,p+10).forEach((k,i)=>{const col=back?1-i%2:i%2,X=(210-2*w-6)/2+col*(w+6),Y=8+(i/2|0)*(h+2.5),R=X+w-5;x.save();x.lineWidth=.4*K;x.strokeStyle='#d79a1e';rr(X,Y,w,h,3.2);x.stroke();
   if(!back){x.save();rr(X,Y,w,h,3.2);x.clip();x.strokeStyle='#d79a1e';x.lineWidth=.5*K;for(const r of[15,18,21]){x.beginPath();x.arc((X+w)*K,(Y+h+6)*K,r*K,0,7);x.stroke()}x.restore();
    if(logo)x.drawImage(logo,(R-12)*K,(Y+4.5)*K,12*K,12*K);badge(x,'دائم',(R-21)*K,(Y+10.5)*K,6.6*K,true,4.4*K);
    t('تكسي مشوار بنات',R,Y+22.4,3.9,900,'right',m);t('كارت مشوار',R,Y+30,6.2,900);t('ثبته باسمك بالتطبيق',R,Y+37,3.2,800,'right',m);
    const q=window.qrcode(0,'M');q.addData(url+k.id);q.make();const n=q.getModuleCount(),z=28,u=z*K/n;x.fillStyle='#000';for(let a=0;a<n;a++)for(let b=0;b<n;b++)if(q.isDark(a,b))x.fillRect((X+5)*K+b*u,(Y+5)*K+a*u,u+.6,u+.6);
    t(k.id.replace(/(\d{4})(?=\d)/g,'$1 '),X+5,Y+45,6.4,800,'left','#111','ltr');t('رقم التسلسل',X+5,Y+38,3.2,700,'left','#6b4a55')}
   else{const g='#6b4a55';t('شلون تستعمله؟',R,Y+7.6,4.2,900,'right',m);
    ['١. افتح التطبيق، حسابي، «كارت مشوار دائم»','٢. امسح الباركود، أو اكتب رقم التسلسل','٣. اختار رقم سري للكارت، وصار باسمك','٤. من تدفع، السائق يمسحه وتكتب الرقم السري','٥. تنطيه لغيرك؟ حرره من التطبيق، وهو يثبته'].forEach((s,j)=>t(s,R,Y+13.6+j*5,3.2));
    t(k.ser,X+5,Y+36.4,2.6,600,'left',g,'ltr');
    x.strokeStyle='#d79a1e';x.lineWidth=.3*K;x.beginPath();x.moveTo((X+5)*K,(Y+39.6)*K);x.lineTo(R*K,(Y+39.6)*K);x.stroke();
    if(tel){t('الدعم واتساب',R,Y+42.6,2.7,700,'right',g);t(tel,R,Y+46.4,tel[0]==='@'?Math.min(3.3,80/tel.length):3.9,800,'right',m,'ltr')}t('إنستغرام وفيسبوك',X+5,Y+42.6,2.7,700,'left',g);t(ig,X+5,Y+46.4,3.3,800,'left',m,'ltr');
    t(url.replace(/^https:\/\/|\/?#.*$/g,''),X+5,Y+50.6,2.6,600,'left',g,'ltr');t('ينشحن من الوكيل أو الإدارة',R,Y+50.6,2.5,600,'right',g)}
   x.restore()});
  out.push(new Uint8Array(await(await new Promise(r=>c.toBlob(r,'image/jpeg',.92))).arrayBuffer()))}
 return wrap(out)}
