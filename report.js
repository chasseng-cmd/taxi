/*v163*//* جدول ← صفحات A4 بالعرض ← PDF. الرسم على canvas حتى يطلع العربي صحيح بدون مكتبات */
const W=1754,H=1240,M=56,FONT='Cairo, "IBM Plex Sans Arabic", Tahoma, sans-serif';
const load=src=>new Promise(ok=>{if(!src)return ok(null);const i=new Image();i.onload=()=>ok(i);i.onerror=()=>ok(null);i.src=src});
export async function tablePdf({title,sub,cols,rows,foot,max}){
 try{await Promise.all([document.fonts.load('500 22px Cairo','نص'),document.fonts.load('800 40px Cairo','نص')])}catch(e){}
 const pics=await Promise.all(rows.map(r=>Promise.all(r.map(c=>c&&typeof c==='object'?load(c.img):null))));
 const sum=cols.reduce((a,c)=>a+c.w,0),ws=cols.map(c=>c.w/sum*(W-2*M)),pages=[];let c,x,y;
 const cell=(t,cx,w,top,h,bold)=>{x.font=(bold?'800 ':'600 ')+'22px '+FONT;const words=String(t??'').split(' '),lines=[];let l='';for(const q of words){const n=l?l+' '+q:q;if(x.measureText(n).width>w-16&&l){lines.push(l);l=q}else l=n}lines.push(l);const k=lines.slice(0,max||3);if(top===null)return k.length;
  k.forEach((s,i)=>{const ltr=/^[\d\s:+.\/-]+$/.test(s);x.direction=ltr?'ltr':'rtl';x.fillText(s,cx,top+h/2+(i-(k.length-1)/2)*31,w-10)});return k.length};
 const head=()=>{c=document.createElement('canvas');c.width=W;c.height=H;x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,W,H);x.fillStyle='#111';x.textBaseline='middle';x.direction='rtl';x.textAlign='right';x.font='800 40px '+FONT;x.fillText(title,W-M,M+20);x.font='600 25px '+FONT;x.fillText(sub,W-M,M+72);x.textAlign='left';x.fillText('تكسي مشوار بنات',M,M+20);
  y=M+112;let r=W-M;x.textAlign='center';x.strokeStyle='#777';x.lineWidth=1.5;const hh=Math.max(...cols.map((q,i)=>cell(q.t,0,ws[i],null,0,true)))>1?76:52;cols.forEach((q,i)=>{x.fillStyle='#ececec';x.fillRect(r-ws[i],y,ws[i],hh);x.strokeRect(r-ws[i],y,ws[i],hh);x.fillStyle='#111';cell(q.t,r-ws[i]/2,ws[i],y,hh,true);r-=ws[i]});y+=hh;pages.push(c)};
 head();
 rows.forEach((row,n)=>{const pic=row.some(q=>q&&typeof q==='object'),lines=Math.max(...row.map((t,i)=>t&&typeof t==='object'?1:cell(t,0,ws[i],null))),h=pic?118:Math.max(46,lines*31+16);if(y+h>H-M-46)head();let r=W-M;
  row.forEach((t,i)=>{x.strokeStyle='#999';x.strokeRect(r-ws[i],y,ws[i],h);x.fillStyle='#111';const p=pics[n][i];if(p){const s=Math.min((ws[i]-12)/p.width,(h-12)/p.height);x.drawImage(p,r-ws[i]/2-p.width*s/2,y+h/2-p.height*s/2,p.width*s,p.height*s)}else if(!(t&&typeof t==='object'))cell(t,r-ws[i]/2,ws[i],y,h);r-=ws[i]});y+=h});
 if(foot){if(y+60>H-M-46)head();x.direction='rtl';x.textAlign='right';x.fillStyle='#111';x.font='800 27px '+FONT;x.fillText(foot,W-M,y+38)}
 pages.forEach((p,i)=>{const g=p.getContext('2d');g.direction='rtl';g.textAlign='center';g.fillStyle='#444';g.font='600 20px '+FONT;g.fillText(`صفحة ${i+1} من ${pages.length}`,W/2,H-M+8)});
 return pdf(await Promise.all(pages.map(p=>new Promise(ok=>p.toBlob(async b=>ok(new Uint8Array(await b.arrayBuffer())),'image/jpeg',.86)))))}
function pdf(imgs){const enc=new TextEncoder(),out=[],off=[];let len=0;const put=v=>{const b=typeof v==='string'?enc.encode(v):v;out.push(b);len+=b.length},obj=(n,f)=>{off[n]=len;put(n+' 0 obj\n');f();put('\nendobj\n')};
 put('%PDF-1.4\n');put(new Uint8Array([37,226,227,207,211,10]));obj(1,()=>put('<</Type/Catalog/Pages 2 0 R>>'));obj(2,()=>put(`<</Type/Pages/Count ${imgs.length}/Kids[${imgs.map((_,i)=>3+i*3+' 0 R').join(' ')}]>>`));
 imgs.forEach((b,i)=>{const n=3+i*3,s='q 841.89 0 0 595.28 0 0 cm /I Do Q';obj(n,()=>put(`<</Type/Page/Parent 2 0 R/MediaBox[0 0 841.89 595.28]/Resources<</XObject<</I ${n+2} 0 R>>>>/Contents ${n+1} 0 R>>`));obj(n+1,()=>put(`<</Length ${s.length}>>stream\n${s}\nendstream`));obj(n+2,()=>{put(`<</Type/XObject/Subtype/Image/Width ${W}/Height ${H}/ColorSpace/DeviceRGB/BitsPerComponent 8/Filter/DCTDecode/Length ${b.length}>>stream\n`);put(b);put('\nendstream')})});
 const at=len,k=3+imgs.length*3;put(`xref\n0 ${k}\n0000000000 65535 f \n`);for(let i=1;i<k;i++)put(String(off[i]).padStart(10,'0')+' 00000 n \n');put(`trailer<</Size ${k}/Root 1 0 R>>\nstartxref\n${at}\n%%EOF`);return new Blob(out,{type:'application/pdf'})}
