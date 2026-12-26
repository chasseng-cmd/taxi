/* كارتات التعبئة: صفحة A4 بيها ١٠ كارتات. خفيفة الحبر، ومكان الشطب ثابت ٦٠×١٠ ملم */
const load=src=>new Promise((ok,no)=>{const i=new Image();i.onload=()=>ok(i);i.onerror=()=>ok(null);i.src=src}),K=200/25.4,W=Math.round(210*K),H=Math.round(297*K),F='Cairo, Tahoma, sans-serif',ar=n=>String(n).replace(/\B(?=(\d{3})+(?!\d))/g,'٬').replace(/\d/g,d=>'٠١٢٣٤٥٦٧٨٩'[d]);
export async function cardsPdf(L,v){try{await Promise.all([document.fonts.load('800 40px Cairo','نص'),document.fonts.load('600 20px Cairo','نص')])}catch(e){}
 const logo=await load('icon-192.png'),qr=await load('qr.png'),out=[];
 for(let p=0;p<L.length;p+=10){const c=document.createElement('canvas');c.width=W;c.height=H;const x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,W,H);
  const t=(s,X,Y,z,w=600,al='right',col='#2b0b17',dir='rtl')=>{x.font=`${w} ${z*K}px ${F}`;x.textAlign=al;x.direction=dir;x.fillStyle=col;x.textBaseline='middle';x.fillText(s,X*K,Y*K)};
  L.slice(p,p+10).forEach((k,i)=>{const w=88,h=54,X=(210-2*w-6)/2+(i%2)*(w+6),Y=8+(i/2|0)*(h+2.5),R=X+w-4;x.save();x.strokeStyle='#d79a1e';x.lineWidth=.35*K;x.beginPath();x.roundRect(X*K,Y*K,w*K,h*K,3*K);x.stroke();
   if(logo)x.drawImage(logo,(R-11)*K,(Y+3)*K,11*K,11*K);t('تكسي بنات النجف',R-13,Y+6.4,4.6,800);t('كارت تعبئة',R-13,Y+11.8,3.2);t(ar(v),X+5,Y+7,8.5,900,'left','#8a1538','ltr');t('دينار',X+5,Y+13.4,3.2,700,'left','#8a1538');
   x.setLineDash([1.6*K,1*K]);x.strokeStyle='#8a1538';x.strokeRect((X+14)*K,(Y+18)*K,60*K,10*K);x.setLineDash([]);t(k.c.replace(/(\d{4})(?=\d)/g,'$1 '),X+44,Y+23.2,5.6,800,'center','#111','ltr');
   ['١. افتح التطبيق، وبعدها حسابي','٢. اضغط المحفظة، ثم «تعبئة بالكارت»','٣. اشطب واكتب الـ ١٤ رقم'].forEach((s,j)=>t(s,R,Y+32.6+j*5,3.1));if(qr)x.drawImage(qr,(X+4)*K,(Y+31)*K,16*K,16*K);
   t('الكارت يشتغل مرة وحدة، وما ينسحب نقداً',R,Y+49.6,2.6,600,'right','#6b4a55');t(k.ser,X+4,Y+50.4,2.8,700,'left','#6b4a55','ltr');x.restore()});
  out.push(new Uint8Array(await(await new Promise(r=>c.toBlob(r,'image/jpeg',.9))).arrayBuffer()))}
 const enc=new TextEncoder(),o=[],off=[];let len=0;const put=v=>{const b=typeof v==='string'?enc.encode(v):v;o.push(b);len+=b.length},obj=(n,f)=>{off[n]=len;put(n+' 0 obj\n');f();put('\nendobj\n')},A='595.28 841.89';
 put('%PDF-1.4\n');obj(1,()=>put('<</Type/Catalog/Pages 2 0 R>>'));obj(2,()=>put(`<</Type/Pages/Count ${out.length}/Kids[${out.map((_,i)=>3+i*3+' 0 R').join(' ')}]>>`));
 out.forEach((b,i)=>{const n=3+i*3,s='q 595.28 0 0 841.89 0 0 cm /I Do Q';obj(n,()=>put(`<</Type/Page/Parent 2 0 R/MediaBox[0 0 ${A}]/Resources<</XObject<</I ${n+2} 0 R>>>>/Contents ${n+1} 0 R>>`));obj(n+1,()=>put(`<</Length ${s.length}>>stream\n${s}\nendstream`));obj(n+2,()=>{put(`<</Type/XObject/Subtype/Image/Width ${W}/Height ${H}/ColorSpace/DeviceRGB/BitsPerComponent 8/Filter/DCTDecode/Length ${b.length}>>stream\n`);put(b);put('\nendstream')})});
 const at=len,k=3+out.length*3;put(`xref\n0 ${k}\n0000000000 65535 f \n`);for(let i=1;i<k;i++)put(String(off[i]).padStart(10,'0')+' 00000 n \n');put(`trailer<</Size ${k}/Root 1 0 R>>\nstartxref\n${at}\n%%EOF`);return new Blob(o,{type:'application/pdf'})}

/* صورة الكارت الإلكتروني: تنرسل بالواتساب وبيها الرمز */
export async function ecardPng({c,v,name,ph,ser}){try{await Promise.all(['900 90px','800 40px','600 30px'].map(f=>document.fonts.load(f+' Cairo','نص ١')))}catch(e){}
 const logo=await load('icon-192.png'),W=1080,H=900,n=document.createElement('canvas');n.width=W;n.height=H;const x=n.getContext('2d');x.fillStyle='#faf4f5';x.fillRect(0,0,W,H);
 x.save();x.beginPath();x.roundRect(40,40,1000,820,54);x.clip();const g=x.createLinearGradient(40,40,1040,860);g.addColorStop(0,'#a01a45');g.addColorStop(1,'#55082a');x.fillStyle=g;x.fillRect(40,40,1000,820);x.strokeStyle='#ffc44d26';x.lineWidth=70;x.beginPath();x.arc(150,820,280,0,7);x.stroke();x.restore();
 const t=(s,X,Y,z,w,col='#fff',al='right',dir='rtl')=>{x.font=`${w} ${z}px ${F}`;x.textAlign=al;x.direction=dir;x.fillStyle=col;x.textBaseline='middle';x.fillText(s,X,Y)};
 if(logo){x.save();x.beginPath();x.roundRect(866,88,126,126,30);x.clip();x.drawImage(logo,866,88,126,126);x.restore()}
 t('تكسي بنات النجف',838,128,50,800);t('كارت تعبئة إلكتروني',838,186,32,600,'#ffdb91');t(ar(v),992,320,132,900,'#ffd270','right','ltr');const w=x.measureText(ar(v)).width;t('دينار',992-w-28,340,46,800);
 x.fillStyle='#fff';x.beginPath();x.roundRect(88,440,904,170,30);x.fill();t('رمز الكارت',W/2,474,28,600,'#7a5260','center');t(c.replace(/(\d{4})(?=\d)/g,'$1 '),W/2,548,76,800,'#35071a','center','ltr');
 t('خاص بـ',992,668,28,600,'#ffdb91');let nm=name;x.font=`800 42px ${F}`;while(nm.length>3&&x.measureText(nm).width>560)nm=nm.slice(0,-1);t(nm,992,716,42,800);t(ph.slice(0,4)+' ••• '+ph.slice(-4),992,768,34,600,'#fff','right','ltr');
 t('رقم الكارت',88,668,28,600,'#ffdb91','left');t(ser,88,716,42,800,'#fff','left','ltr');t('المحفظة، ثم تعبئة بالكارت. يشتغل بحساب هذا الرقم بس، ومرة وحدة.',W/2,824,28,600,'#ffdb91','center');
 return new Promise(r=>n.toBlob(r,'image/png'))}
