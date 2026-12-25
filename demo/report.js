/* جدول ← صفحات A4 بالعرض ← PDF. الرسم على canvas حتى يطلع العربي صحيح بدون مكتبات */
const W=1754,H=1240,M=56,FONT='Cairo, "IBM Plex Sans Arabic", Tahoma, sans-serif';
const load=src=>new Promise(ok=>{if(!src)return ok(null);const i=new Image();i.onload=()=>ok(i);i.onerror=()=>ok(null);i.src=src});
export async function tablePdf({title,sub,cols,rows,foot,max}){
 try{await Promise.all([document.fonts.load('500 22px Cairo','نص'),document.fonts.load('800 40px Cairo','نص')])}catch(e){}
 const pics=await Promise.all(rows.map(r=>Promise.all(r.map(c=>c&&typeof c==='object'?load(c.img):null))));
 const sum=cols.reduce((a,c)=>a+c.w,0),ws=cols.map(c=>c.w/sum*(W-2*M)),pages=[];let c,x,y;
 const cell=(t,cx,w,top,h,bold)=>{x.font=(bold?'800 ':'600 ')+'22px '+FONT;const words=String(t??'').split(' '),lines=[];let l='';for(const q of words){const n=l?l+' '+q:q;if(x.measureText(n).width>w-16&&l){lines.push(l);l=q}else l=n}lines.push(l);const k=lines.slice(0,max||3);if(top===null)return k.length;
  k.forEach((s,i)=>{const ltr=/^[\d\s:+.\/-]+$/.test(s);x.direction=ltr?'ltr':'rtl';x.fillText(s,cx,top+h/2+(i-(k.length-1)/2)*31,w-10)});return k.length};
 const head=()=>{c=document.createElement('canvas');c.width=W;c.height=H;x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,W,H);x.fillStyle='#111';x.textBaseline='middle';x.direction='rtl';x.textAlign='right';x.font='800 40px '+FONT;x.fillText(title,W-M,M+20);x.font='600 25px '+FONT;x.fillText(sub,W-M,M+72);x.textAlign='left';x.fillText('تكسي بنات النجف',M,M+20);
  y=M+112;let r=W-M;x.textAlign='center';x.strokeStyle='#777';x.lineWidth=1.5;const hh=Math.max(...cols.map((q,i)=>cell(q.t,0,ws[i],null,0,true)))>1?76:52;cols.forEach((q,i)=>{x.fillStyle='#ececec';x.fillRect(r-ws[i],y,ws[i],hh);x.strokeRect(r-ws[i],y,ws[i],hh);x.fillStyle='#111';cell(q.t,r-ws[i]/2,ws[i],y,hh,true);r-=ws[i]});y+=hh;pages.push(c)};
 head();
 rows.forEach((row,n)=>{const pic=row.some(q=>q&&typeof q==='object'),lines=Math.max(...row.map((t,i)=>t&&typeof t==='object'?1:cell(t,0,ws[i],null))),h=pic?118:Math.max(46,lines*31+16);if(y+h>H-M-46)head();let r=W-M;
  row.forEach((t,i)=>{x.strokeStyle='#999';x.strokeRect(r-ws[i],y,ws[i],h);x.fillStyle='#111';const p=pics[n][i];if(p){const s=Math.min((ws[i]-12)/p.width,(h-12)/p.height);x.drawImage(p,r-ws[i]/2-p.width*s/2,y+h/2-p.height*s/2,p.width*s,p.height*s)}else if(!(t&&typeof t==='object'))cell(t,r-ws[i]/2,ws[i],y,h);r-=ws[i]});y+=h});
 if(foot){if(y+60>H-M-46)head();x.direction='rtl';x.textAlign='right';x.fillStyle='#111';x.font='800 27px '+FONT;x.fillText(foot,W-M,y+38)}
 pages.forEach((p,i)=>{const g=p.getContext('2d');g.direction='rtl';g.textAlign='center';g.fillStyle='#444';g.font='600 20px '+FONT;g.fillText(`صفحة ${i+1} من ${pages.length}`,W/2,H-M+8)});
 return pages.map(p=>p.toDataURL('image/jpeg',.85))}
