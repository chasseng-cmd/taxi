import * as conf from './config.js';
const {firebaseConfig}=conf,WA=(conf.whatsapp||'').replace(/\D/g,'');
import {initializeApp} from 'https://www.gstatic.com/firebasejs/13.5.1/firebase-app.js';
import {getAuth,onAuthStateChanged,createUserWithEmailAndPassword,signInWithEmailAndPassword,signOut} from 'https://www.gstatic.com/firebasejs/13.5.1/firebase-auth.js';
import {getFirestore,doc,collection,getDoc,getDocs,setDoc,addDoc,updateDoc,deleteDoc,onSnapshot,query,where,runTransaction,serverTimestamp,Timestamp,arrayUnion} from 'https://www.gstatic.com/firebasejs/13.5.1/firebase-firestore.js';

const $=i=>document.getElementById(i),L=window.L;
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
const ar=n=>String(n).replace(/\d/g,d=>'٠١٢٣٤٥٦٧٨٩'[d]);
const lat=v=>esc(v).replace(/[٠-٩]/g,d=>'٠١٢٣٤٥٦٧٨٩'.indexOf(d)),ph=p=>`<bdi dir="ltr" class="ph">${lat(p||'').replace(/^(\d{4})(\d{3})(\d{4})$/,'$1 $2 $3')}</bdi>`,pl8=p=>`<bdi class="ph">${lat(p||'')}</bdi>`;
const iq=n=>ar(Math.round(n||0).toLocaleString('en-US').replace(/,/g,'٬'))+' د.ع';
const toast=t=>{$('toast').textContent=t;$('toast').hidden=false;clearTimeout(toast.t);toast.t=setTimeout(()=>$('toast').hidden=true,5000)};
const fail=e=>{console.error(e);toast(e?.code==='permission-denied'?'العملية مو مسموحة لهذا الحساب.':e?.code==='unavailable'?'ماكو اتصال بالإنترنت.':'صار خطأ، حاول مرة ثانية.')};

// الأسعار والأماكن الابتدائية، تتعدل من لوحة الإدارة
const P=(n,z,far=false,at=null)=>({n,z,far,at});
const DEF={rate:{near:3000,far:4000,man:6000,km:250,sub:25000,free:30,off:0},payTo:'',tel:'',wa:'',places:[
 ...['المدينة القديمة','حي السعد','حي الأمير','حي الغدير','حي الحنانة','حي الزهراء','حي الإمام الحسن','حي المعلمين','حي الكرامة'].map(n=>P(n,'n')),
 ...['حي الأنصار','حي القدس','حي القادسية','حي الجامعة','حي السلام','حي المكرمة','حي النصر','حي النداء','المجمعات السكنية','مطار النجف'].map(n=>P(n,'n',true)),
 P('الكوفة','k',true),P('المناذرة','m'),P('الحيرة','o'),P('المشخاب','o'),P('ناحية القادسية','o'),P('كربلاء','o',false,[32.616,44.025]),P('بغداد','o',false,[33.315,44.366])]};
const PIC={
f:'<svg viewBox="0 0 96 96" aria-hidden="true"><circle cx="48" cy="48" r="48" fill="#ffd9e6"/><path d="M12 96q2-26 36-28 34 2 36 28Z" fill="#5b0f37"/><path d="M48 12c-20 0-27 16-26 33 1 15-3 24-7 31 18 10 48 10 66 0-4-7-8-16-7-31 1-17-6-33-26-33Z" fill="#cf2463"/><path d="M48 23c-12 0-17 9-17 20s7 22 17 22 17-11 17-22-5-20-17-20Z" fill="#f6c9a4"/><path d="M31 41c1-13 8-19 17-19s16 6 17 19c-6-8-28-8-34 0Z" fill="#e8507f"/><path d="M36 40q4-3 8 0M52 40q4-3 8 0" stroke="#4a1029" stroke-width="2" fill="none" stroke-linecap="round"/><circle cx="40" cy="45" r="2.600" fill="#2b0b1a"/><circle cx="56" cy="45" r="2.600" fill="#2b0b1a"/><path d="M42 55q6 5 12 0" stroke="#cf2463" stroke-width="2.500" fill="none" stroke-linecap="round"/><circle cx="36" cy="51" r="3" fill="#f39aa8" opacity=".7"/><circle cx="60" cy="51" r="3" fill="#f39aa8" opacity=".7"/><path d="M30 66q18 12 37-2-2 14-18 15-14 0-19-13Z" fill="#a8275b"/><path d="M24 96a24 22 0 0 1 48 0" fill="none" stroke="#2b0b1a" stroke-width="6"/></svg>',
m:'<svg viewBox="0 0 96 96" aria-hidden="true"><circle cx="48" cy="48" r="48" fill="#ffe7b3"/><path d="M12 96q2-26 36-28 34 2 36 28Z" fill="#0c6a5a"/><path d="M39 58h18v13q-9 8-18 0Z" fill="#dba679"/><path d="M48 19c-13 0-18 9-18 21s7 25 18 25 18-13 18-25-5-21-18-21Z" fill="#efbd92"/><path d="M29 41c-3-18 6-27 20-27s21 9 18 27c-3-8-6-12-10-13-8 3-17 3-22 1-3 3-5 7-6 12Z" fill="#2b1710"/><path d="M36 39q4-3 8-1M52 38q4-2 8 1" stroke="#2b1710" stroke-width="2.500" fill="none" stroke-linecap="round"/><circle cx="40" cy="44" r="2.500" fill="#2b1710"/><circle cx="56" cy="44" r="2.500" fill="#2b1710"/><path d="M39 54q9-6 18 0-9 1-18 0Z" fill="#2b1710"/><path d="M43 58q5 3 10 0" stroke="#a85a44" stroke-width="2" fill="none" stroke-linecap="round"/><path d="M24 96a24 22 0 0 1 48 0" fill="none" stroke="#2b0b1a" stroke-width="6"/></svg>',
a:'<svg viewBox="0 0 96 96" aria-hidden="true"><circle cx="48" cy="48" r="48" fill="#fff"/><path d="M12 62q0-13 10-15l10-3q8-14 20-14h4q12 1 18 14l5 2q8 3 6 16Z" fill="#f5a623"/><path d="M36 43q7-9 13-9v9ZM54 34q9 0 14 9H54Z" fill="#4a1029"/><rect x="42" y="23" width="18" height="8" rx="3" fill="#cf2463"/><circle cx="30" cy="63" r="8" fill="#2b0b1a"/><circle cx="68" cy="63" r="8" fill="#2b0b1a"/><circle cx="30" cy="63" r="3.500" fill="#ffd9e6"/><circle cx="68" cy="63" r="3.500" fill="#ffd9e6"/></svg>'};
const wants=w=>`<div class="who3">${[['m','سايق'],['f','سايقة'],['','الأقرب']].map(([k,l])=>`<button data-want="${k}" aria-pressed="${w===k}">${PIC[k||'a']}<span>${l}</span></button>`).join('')}</div>`;
const waNo=()=>cfg.wa?'964'+cfg.wa.slice(1):WA;
const waBtn=(t,l='راسلنا واتساب')=>waNo()?`<a class="btn teal" target="_blank" rel="noopener" href="https://wa.me/${waNo()}?text=${encodeURIComponent(t)}">${l}</a>`:'';
let picData='',sup=null,SD=null; // sup: محادثة الدعم المفتوحة
const thread=()=>isAdmin?A.support.find(x=>x.id===sup):SD;
const bubbles=(l,me)=>l.map(m=>`<div class="msg ${m.w===me?'me':''}">${esc(m.t)}</div>`).join('')||'<p class="m">ماكو رسائل بعد.</p>';
const mlist=()=>sup?bubbles(thread()?.msgs||[],isAdmin?'s':'u'):T?bubbles(T.msgs,me.role):'';
const typer=(f,i,n)=>`<form id="${f}" class="row"><input id="${i}" class="f" maxlength="${n}" placeholder="اكتب رسالة" autocomplete="off" aria-label="الرسالة"><button class="gold">إرسال</button></form>`;
const contact=()=>cfg.tel||waNo()?`<div class="box"><h3>مسؤول التطبيق</h3>${cfg.tel?tel(cfg.tel,'اتصال'):''}${waBtn(`السلام عليكم، أنا ${me.name} من تكسي بنات النجف (${me.role==='d'?'سايق':'زبون'}).\nرقمي: ${me.phone}\n`,'واتساب '+ph(waNo().replace(/^964/,'0')))}</div>`:'';
function support(){const t=thread(),d=isAdmin&&A.drivers.find(x=>x.id===sup),who=t||d;
 return`<button data-a="supback">رجوع</button><h2>${isAdmin?'مراسلة '+esc(who?.name):'الدعم'}</h2>${isAdmin?`<p>${(t?.role||'d')==='d'?'سايق':'زبون'}</p><div class="row">${tel(who?.phone||'','اتصال')}</div>`:contact()}<div class="box">${isAdmin?'':'<h3>محادثة مباشرة</h3><p class="m">اكتب مشكلتك أو سؤالك، ويوصلك رد الإدارة هنا.</p>'}<div id="mlist" class="mlist">${mlist()}</div>${typer('sform','stext',500)}</div>${isAdmin&&t?.open?'<button data-a="solved">تم الحل بدون رد</button>':''}`}
async function sendSup(text){const m={w:isAdmin?'s':'u',t:text,k:Date.now()},ref=doc(db,'support',isAdmin?sup:U.uid),f=isAdmin?{open:false,seen:false}:{open:true};
 if(thread())return updateDoc(ref,{msgs:arrayUnion(m),at:serverTimestamp(),...f});
 const w=isAdmin?A.drivers.find(x=>x.id===sup):me;return setDoc(ref,{name:w.name,phone:w.phone,role:isAdmin?'d':me.role,msgs:[m],at:serverTimestamp(),open:!isAdmin,seen:!isAdmin})}
const markSeen=()=>{if(SD&&!SD.seen)updateDoc(doc(db,'support',U.uid),{seen:true}).catch(fail)};
const okPic=p=>/^data:image\/jpeg;base64,[A-Za-z0-9+\/=]+$/.test(p||''),face=(p,f)=>okPic(p)?`<img class="face" src="${p}" alt="صورة السايق">`:PIC[f?'f':'m'];
async function shrink(file){const u=URL.createObjectURL(file);try{const i=new Image();i.src=u;await i.decode();const c=document.createElement('canvas'),n=Math.min(i.naturalWidth,i.naturalHeight);c.width=c.height=240;c.getContext('2d').drawImage(i,(i.naturalWidth-n)/2,(i.naturalHeight-n)/2.6,n,n,0,0,240,240);return c.toDataURL('image/jpeg',.72)}finally{URL.revokeObjectURL(u)}}
const picker=(id,l)=>`<label class="pick"><span id="${id}-v">${okPic(picData)?`<img class="face" src="${picData}" alt="">`:PIC.m}</span><span class="btn gold">${l}</span><input type="file" id="${id}" accept="image/*"></label>`;
let mode='a';const adm=()=>isAdmin&&mode==='a';
let db,auth,U=null,me=null,isAdmin=false,cfg=DEF,D=null,T=null,view='',subs=[],pick=null,dest=null,route=null,sel={from:'حي الأمير',to:'المناذرة',pay:'m',want:''},reg=null;
let pos=null,watch=null,online=false,lastPush=0,offerTimer=0,wake=null,hist=[],A={drivers:[],active:[],support:[],live:[]};

/* الحساب بالمتر بين نقطتين */
const hav=(a,b)=>{const r=Math.PI/180,x=(b[0]-a[0])*r,y=(b[1]-a[1])*r,h=Math.sin(x/2)**2+Math.cos(a[0]*r)*Math.cos(b[0]*r)*Math.sin(y/2)**2;return 12742*Math.asin(Math.sqrt(h))};
const place=n=>cfg.places.find(p=>p.n===n)||cfg.places[0],city=p=>p.z==='n'||p.z==='k';
function fare(){const a=place(sel.from),b=place(sel.to),r=cfg.rate;if(a===b)return{e:'الوجهة لازم تختلف عن مكان الانطلاق.'};
 if(city(a)&&city(b))return a.far||b.far?{f:r.far,l:'أحياء بعيدة، سعر ثابت'}:{f:r.near,l:'أحياء قريبة، سعر ثابت'};
 if((a.z==='m'&&b.z==='n')||(a.z==='n'&&b.z==='m'))return{f:r.man,l:'النجف والمناذرة، سعر ثابت'};
 if(!pick||!dest)return{e:'حدد نقطة الانطلاق والوجهة على الخريطة حتى ينحسب السعر.'};
 if(!route)return{e:'نحسب المسافة…'};
 return{f:Math.max(r.far,Math.ceil(route.km*r.km/250)*250),l:(route.est?'مسافة تقديرية ':'مسافة الطريق ')+ar(route.km.toFixed(1))+' كم'}}
const gpsFare=()=>{const a=place(sel.from),b=place(sel.to);return a!==b&&!(city(a)&&city(b))&&!((a.z==='m'&&b.z==='n')||(a.z==='n'&&b.z==='m'))};
let rq=0;
async function calcRoute(){route=null;const n=++rq;drawMap();if(!pick||!dest||!gpsFare())return;let r;
 try{const c=new AbortController();setTimeout(()=>c.abort(),7000);const j=await(await fetch(`https://router.project-osrm.org/route/v1/driving/${pick[1]},${pick[0]};${dest[1]},${dest[0]}?overview=simplified&geometries=geojson`,{signal:c.signal})).json();
  r={km:j.routes[0].distance/1000,line:j.routes[0].geometry.coordinates.map(x=>[x[1],x[0]])}}catch(e){r={km:hav(pick,dest)*1.3,est:true,line:[pick,dest]}}
 if(n===rq){route=r;draw();drawMap(true)}}

const subPrice=()=>Math.round(cfg.rate.sub*(1-cfg.rate.off/100)/250)*250;
/* الخريطة */
let map,mk={},line;
const icon=c=>L.divIcon({className:'',html:`<div class="pin" style="background:${c}"></div>`,iconSize:[24,24],iconAnchor:[12,12]});
function initMap(){if(map)return;map=L.map('map',{zoomControl:false}).setView([32.0,44.34],12);L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:19,attribution:'© OpenStreetMap'}).addTo(map);
 map.on('click',e=>{if(me?.role!=='c'||T)return;const p=[e.latlng.lat,e.latlng.lng];if(gpsFare()&&pick)dest=p;else pick=p;draw();calcRoute()})}
function pin(k,p,c,drag){if(!p){mk[k]?.remove();delete mk[k];return}
 if(!mk[k]){mk[k]=L.marker(p,{icon:icon(c),draggable:true}).addTo(map);if(drag)mk[k].on('dragend',e=>{const q=e.target.getLatLng();drag([q.lat,q.lng]);draw();calcRoute()})}
 mk[k].setLatLng(p);T||!drag?mk[k].dragging.disable():mk[k].dragging.enable()}
function drawMap(fit){if(!map||$('map').hidden)return;
 if(me.role==='c'){pin('a',T?T.from.at:pick,'#cf2463',p=>pick=p);pin('b',T?T.to.at:gpsFare()?dest:null,'#ffc44d',p=>dest=p);pin('d',T&&['acc','here','ride'].includes(T.status)?T.dloc:null,'#0c6a5a')}
 else{const on=T&&['search','acc','here','ride'].includes(T.status);pin('a',on?T.from.at:null,'#cf2463');pin('b',on?T.to.at:null,'#ffc44d');pin('d',pos,'#0c6a5a')}
 line?.remove();line=null;if(me.role==='c'&&!T&&route&&gpsFare())line=L.polyline(route.line,{color:'#cf2463',weight:6}).addTo(map);
 if(fit){const g=Object.values(mk).map(m=>m.getLatLng());if(g.length>1)map.fitBounds(L.latLngBounds(g).pad(.25));else if(g[0])map.setView(g[0],15)}}
const locate=()=>new Promise((ok,no)=>navigator.geolocation?navigator.geolocation.getCurrentPosition(p=>ok([p.coords.latitude,p.coords.longitude]),no,{enableHighAccuracy:true,timeout:15000}):no());

/* الدخول */
const isCard=v=>/\d{16}/.test(v.replace(/[٠-٩]/g,d=>'٠١٢٣٤٥٦٧٨٩'.indexOf(d)).replace(/[\s-]/g,'')),CARDMSG='هذا يشبه رقم بطاقة، ما انحفظ. استخدم رقم المحفظة أو رابط الدفع أو رقم الحساب.',PAYHINT='رقم المحفظة أو رابط الدفع أو رقم الحساب المربوط بالماستر، مو رقم البطاقة نفسه.';
const norm=p=>{p=p.replace(/[٠-٩]/g,d=>'٠١٢٣٤٥٦٧٨٩'.indexOf(d)).replace(/\D/g,'').replace(/^00/,'');if(p.startsWith('964'))p=p.slice(3);p=p.replace(/^0/,'');return/^7\d{9}$/.test(p)?'0'+p:null};
const mail=p=>p+'@phone.banat-taxi.app';
let hi=false;
const SAFE=['كل سايق تراجع الإدارة معلوماته قبل ما يشتغل','تشوفين اسم السايق وصورته ورقم سيارته ورقم هاتفه','تختارين سايقة امرأة أو سايق رجل، مثل ما ترتاحين','رمز خاص بكل رحلة، وتشاركين معلوماتها ويه أهلج'];
const SAFEM=['كل سايق تراجع الإدارة معلوماته قبل ما يشتغل','تشوف اسم السايق وصورته ورقم سيارته ورقم هاتفه','رمز خاص بكل رحلة، وتشارك معلوماتها ويه أهلك'];
const TIPS=['اسمح للتطبيق يشوف موقعك، حتى توصلك الطلبات القريبة منك','من تبدي شغلك، اضغط «ابدأ استقبال الطلبات»','خلي التطبيق مفتوح گدامك والشاشة شغالة. إذا سديته أو قفلت الشاشة أو طلعت لتطبيق ثاني، ما توصلك طلبات','علّي صوت الموبايل، وخليه على الشاحن بالسيارة','من يجيك طلب يظل يرن، وعندك ٣٠ ثانية تقبله قبل ما يروح لسايق ثاني','من تخلص شغلك، اضغط على زر «متاح» حتى يتوقف','الإدارة تشوف سيارتك ومكانك وقت ما تكون متاح أو برحلة'];
const ul=x=>`<ul class="safe">${x.map(t=>`<li>${t}</li>`).join('')}</ul>`;
const welcome=()=>reg==='d'?`<div class="box hi"><h3>أهلاً بيك ويانا</h3><p>بناتنا وعوائلنا أمانة عندك. سجل معلوماتك الصحيحة، وتنفتح إلك الطلبات بعد موافقة الإدارة.</p></div>`:reg==='m'?`<div class="box hi"><h3>أهلاً وسهلاً بيك</h3><p>توصل إنت وعائلتك بأمان وراحة، بكل ثقة.</p></div>`:`<div class="box hi"><h3>أهلاً وسهلاً بيج</h3><p>تكسي بنات النجف، نقل آمن للبنات والعوائل بكل ثقة. راحتج وأمانج أول شي عدنا.</p>${reg?'':ul(SAFE)}</div>`;
const tips=()=>`<h3>تعليمات السايق</h3>${ul(TIPS)}`;let tip=false;
const greet=()=>{const d=me.role==='d',f=me.g==='f';return`<div class="box hi"><h2>${f?'نورتينا':'نورتنا'} يا ${esc(me.name)}</h2><p>${d?'وصل تسجيلك، والإدارة تراجع معلوماتك حتى تفتحلك الطلبات. بناتنا وعوائلنا أمانة عندك.':f?'صار حسابج جاهز. توصلين لمكانج بأمان، بكل ثقة.':'صار حسابك جاهز. توصل إنت وعائلتك بأمان، بكل ثقة.'}</p>${d?tips():ul(f?SAFE:SAFEM)}</div><button class="main" data-a="hi">${d?'قريت التعليمات، متابعة':f?'ابدي واطلبي تكسي':'ابدأ واطلب تكسي'}</button>`};
function login(){const i=(id,l,x='')=>`<label>${l}<input id="${id}" required ${x}></label>`;
 return`${welcome()}<h2>${reg?'حساب جديد':'تسجيل الدخول'}</h2>${reg?`<div class="seg s3"><button type="button" data-reg="f" aria-pressed="${reg==='f'}">زبونة</button><button type="button" data-reg="m" aria-pressed="${reg==='m'}">زبون</button><button type="button" data-reg="d" aria-pressed="${reg==='d'}">سايق</button></div>`:''}
 <form id="auth">${reg?i('name','الاسم','maxlength="50" autocomplete="name"'):''}${i('phone','رقم الموبايل','type="tel" inputmode="tel" autocomplete="username" placeholder="07xxxxxxxxx"')}${i('pass','كلمة المرور',`type="password" minlength="6" autocomplete="${reg?'new-password':'current-password'}"`)}
 ${reg==='d'?`${picker('pic','صورتك الشخصية')}<p class="m">صورة وجه واضحة، تطلع للزبون بعد ما تقبل طلبه. للسايقة اختيارية.</p>`+i('car','نوع السيارة ولونها','maxlength="50"')+i('plate','رقم السيارة','maxlength="20"')+'<label>السايق<select id="fem"><option value="0">رجل</option><option value="1">امرأة</option></select></label>'+`<label>حساب استلام الأجرة بالماستر<input id="payto" maxlength="200"></label><p class="m">${PAYHINT} تگدر تضيفه بعدين.</p>`:''}
 <button class="main">${reg?'إنشاء الحساب':'دخول'}</button></form>${reg==='d'?waBtn('السلام عليكم، أريد أسجل سايق بتكسي بنات النجف.\nالاسم: \nرقم الهاتف: \nنوع السيارة ورقمها: '):''}<button class="ghost" data-a="reg">${reg?'عندي حساب':'إنشاء حساب جديد'}</button>`}
document.addEventListener('submit',async e=>{e.preventDefault();
 if(e.target.id==='mycar'){const v=i=>$(i).value.trim();if(isCard(v('payto')))return toast(CARDMSG);if(me.g!=='f'&&!picData)return toast('ضيف صورتك الشخصية.');return setDoc(doc(db,'drivers',U.uid),{name:me.name,phone:me.phone,car:v('car'),plate:v('plate'),fem:me.g==='f',payTo:v('payto'),photo:picData,ok:0,sub:Timestamp.fromMillis(0),claim:false}).catch(fail)}
 if(['sform','tform'].includes(e.target.id)){const i=e.target.querySelector('input'),t=i.value.trim();if(!t)return;i.value='';try{if(e.target.id==='sform')await sendSup(t);else await updateDoc(tripRef(),{msgs:arrayUnion({w:me.role,t,k:Date.now()})})}catch(x){i.value=t;fail(x)}return}
 if(e.target.id!=='auth')return;const b=e.target.querySelector('.main'),g=i=>$(i).value.trim(),phone=norm(g('phone'));if(!phone)return toast('اكتب رقم الموبايل بصيغة 07xxxxxxxxx.');b.disabled=true;
 try{if(!reg)await signInWithEmailAndPassword(auth,mail(phone),$('pass').value);
  else{const f={name:g('name'),phone,role:reg==='d'?'d':'c',g:reg==='d'?($('fem').value==='1'?'f':'m'):reg},x=reg==='d'?{car:g('car'),plate:g('plate'),fem:$('fem').value==='1',payTo:$('payto').value.trim(),photo:picData}:null;if(x&&!x.fem&&!x.photo){b.disabled=false;return toast('ضيف صورتك الشخصية.')}if(x&&isCard(x.payTo)){b.disabled=false;return toast(CARDMSG)}booting=true;const{user}=await createUserWithEmailAndPassword(auth,mail(phone),$('pass').value);
   if(x)await setDoc(doc(db,'drivers',user.uid),{name:f.name,phone,...x,ok:0,sub:Timestamp.fromMillis(0),claim:false});await setDoc(doc(db,'users',user.uid),f);booting=false;hi=true;await start(user)}}
 catch(err){booting=false;b.disabled=false;const c=err.code||'';toast(c.includes('already-in-use')?'هذا الرقم عنده حساب، سجل دخول.':c.includes('credential')||c.includes('password')||c.includes('user-not')?'الرقم أو كلمة المرور غير صحيحة.':c.includes('network')?'ماكو اتصال بالإنترنت.':'ما اكتملت العملية، حاول مرة ثانية.');console.error(err)}});
let booting=false;
const listen=(q,f)=>subs.push(onSnapshot(q,f,fail));
const rows=s=>s.docs.map(d=>({id:d.id,...d.data()})),byNew=(a,b)=>(b.created?.toMillis()??9e15)-(a.created?.toMillis()??9e15);
async function start(u){ring(false);U=u;subs.forEach(f=>f());subs=[];T=D=SD=sup=null;hist=[];
 const m=await getDoc(doc(db,'users',u.uid));if(!m.exists()){me=null;hi=false;view='broken';return draw()}
 me=m.data();isAdmin=(await getDoc(doc(db,'admins',u.uid))).exists();if(isAdmin)me.role=mode==='d'?'d':'c';view=adm()?'admin':'app';for(const k in mk)pin(k,null);route=null;draw();
 listen(doc(db,'config','main'),s=>{cfg=s.exists()?{...DEF,...s.data(),rate:{...DEF.rate,...s.data().rate}}:DEF;draw()});
 if(!isAdmin)listen(doc(db,'support',u.uid),s=>{const o=SD;SD=s.data()||null;if(SD&&!SD.seen&&(o?.msgs.length||0)<SD.msgs.length){if(sup)markSeen();else{toast('وصلك رد من الدعم.');alarm()}}draw()});
 if(adm()){listen(query(collection(db,'support'),where('at','>',Timestamp.fromMillis(Date.now()-30*864e5))),s=>{const n=A.support.filter(x=>x.open).length;A.support=rows(s).sort((a,b)=>b.open-a.open||(b.at?.toMillis()??9e15)-(a.at?.toMillis()??9e15));if(A.support.filter(x=>x.open).length>n)alarm();draw()});
  listen(collection(db,'drivers'),s=>{A.drivers=rows(s);draw()});listen(collection(db,'live'),s=>{A.live=rows(s);draw()});listen(query(collection(db,'trips'),where('status','in',['search','acc','here','ride'])),s=>{A.active=rows(s);draw()});return}
 $('map').hidden=false;initMap();setTimeout(()=>map.invalidateSize(),50);
 if(me.role==='c'){listen(query(collection(db,'trips'),where('cust','==',u.uid),where('status','in',['search','rejected','none','acc','here','ride','done'])),s=>setTrip(rows(s).sort(byNew)[0]||null));
  locate().then(p=>{pick=p;draw();calcRoute();drawMap(true)},()=>toast('فعّل الموقع، أو اضغط على مكانك بالخريطة.'))}
 else{listen(doc(db,'drivers',u.uid),s=>{D=s.data()||false;if(online&&!canWork())offline();draw()});
  listen(query(collection(db,'trips'),where('offer','==',u.uid),where('status','in',['search','acc','here','ride'])),s=>setTrip(rows(s).filter(t=>t.status!=='search'||!t.created||Date.now()-t.created.toMillis()<6e5).sort((a,b)=>(a.status==='search')-(b.status==='search')||byNew(a,b))[0]||null));
  listen(query(collection(db,'trips'),where('offer','==',u.uid),where('status','in',['done','closed'])),s=>{hist=rows(s);draw()})}}
function setTrip(t){const old=T;T=t;const fresh=t&&(!old||old.id!==t.id||old.status!==t.status);if(fresh){if(old||t.status==='search'&&me.role==='d')sup=null;if(['ttext','stext'].includes(document.activeElement?.id))document.activeElement.blur()}
 if(me.role==='d'){ring(t?.status==='search');if(online&&!t!==!old){lastPush=0;push()}if(old&&!t&&['acc','here'].includes(old.status))toast('الطلب انلغى.')}
 else{if(fresh&&t.status==='here')alarm();dispatch()}
 draw();drawMap(fresh)}

/* توزيع الطلب على أقرب سايق، من موبايل الزبونة */
async function nearest(from,want,card,tried){const s=await getDocs(query(collection(db,'live'),where('at','>',Timestamp.fromMillis(Date.now()-150000))));
 return rows(s).filter(d=>!tried.includes(d.id)&&(!want||(want==='f')===d.fem)&&(!card||d.card)&&d.id!==U.uid).map(d=>({id:d.id,km:hav([d.lat,d.lng],from)})).filter(d=>d.km<40).sort((a,b)=>a.km-b.km)[0]}
function dispatch(){clearTimeout(offerTimer);if(!T)return;if(T.status==='rejected')move();else if(T.status==='search')offerTimer=setTimeout(move,30000)}
let moving=false;
async function move(again){if(moving||!T)return;moving=true;const id=T.id,prev=T.offer,tried=again?[]:[...new Set([...T.tried,prev])];
 try{const n=await nearest(T.from.at,T.want,T.pay==='m',tried);await runTransaction(db,async x=>{const r=doc(db,'trips',id),s=(await x.get(r)).data();if(!['search','rejected','none'].includes(s.status)||s.offer!==prev)return;x.update(r,n?{offer:n.id,tried,status:'search'}:{tried,status:'none'})})}catch(e){fail(e)}moving=false}
const want=()=>me.g==='f'?sel.want:'';
async function order(){const f=fare();if(f.e||!pick)return;const n=await nearest(pick,want(),sel.pay==='m',[]);if(!n)return toast('ماكو تكسي متاح بهاي المواصفات هسه. غيّر الخيارات أو حاول بعد شوية.');
 await addDoc(collection(db,'trips'),{cust:U.uid,custName:me.name,custG:me.g,from:{n:sel.from,at:pick},to:{n:sel.to,at:gpsFare()?dest:null},fare:f.f,label:f.l,pay:sel.pay,paid:sel.pay==='m'?'no':'cash',want:want(),status:'search',offer:n.id,tried:[],code:String(1000+crypto.getRandomValues(new Uint16Array(1))[0]%9000),msgs:[],drv:null,dloc:null,rate:0,created:serverTimestamp()})}

/* السايق */
const canWork=()=>D&&D.ok===1&&D.sub.toMillis()>Date.now(),busy=()=>T&&['acc','here','ride'].includes(T.status);
let ac,liveUp=false,ringer=null;
function alarm(){navigator.vibrate?.([400,200,400,200,400]);if(!ac)return;if(ac.state!=='running')ac.resume().catch(()=>{});for(let i=0;i<4;i++){const o=ac.createOscillator(),g=ac.createGain(),t=ac.currentTime+i*.35;o.type='square';o.frequency.value=i%2?740:988;g.gain.setValueAtTime(.55,t);g.gain.setValueAtTime(.55,t+.22);g.gain.exponentialRampToValueAtTime(.001,t+.32);o.connect(g).connect(ac.destination);o.start(t);o.stop(t+.33)}}
const NAME=document.title;
function ring(on){if(on===!!ringer)return;if(on){let n=0;alarm();ringer=setInterval(()=>{if(++n>45){clearInterval(ringer);document.title=NAME;return}alarm();document.title=document.title===NAME?'طلب جديد!':NAME},2000)}else{clearInterval(ringer);ringer=null;navigator.vibrate?.(0);document.title=NAME}}
const unlock=()=>{try{if(navigator.audioSession)navigator.audioSession.type='playback';ac??=new(window.AudioContext||window.webkitAudioContext)();if(ac.state!=='running')ac.resume().catch(()=>{})}catch(e){}};
for(const e of['pointerdown','touchend','click'])document.addEventListener(e,unlock,true);
const lock=async()=>{try{wake=await navigator.wakeLock?.request('screen')}catch(e){}};
async function push(){if(!pos||!online||!canWork())return;const n=Date.now();if(n-lastPush<(busy()?12000:55000))return;lastPush=n;
 try{if(busy()){if(liveUp){liveUp=false;await deleteDoc(doc(db,"live",U.uid))}await updateDoc(doc(db,'trips',T.id),{dloc:pos})}else if(!T){liveUp=true;await setDoc(doc(db,"live",U.uid),{name:D.name,fem:D.fem,card:!!D.payTo,lat:pos[0],lng:pos[1],at:serverTimestamp()})}}catch(e){fail(e)}}
async function goOnline(){try{pos=await locate()}catch(e){return toast('لازم تسمح بالموقع حتى توصلك الطلبات.')}online=true;lock();watch=navigator.geolocation.watchPosition(p=>{pos=[p.coords.latitude,p.coords.longitude];drawMap();push()},()=>{},{enableHighAccuracy:true});lastPush=0;push();draw();drawMap(true)}
async function offline(){online=false;navigator.geolocation.clearWatch(watch);wake?.release?.();draw();try{await deleteDoc(doc(db,'live',U.uid))}catch(e){fail(e)}}
setInterval(push,15000);document.addEventListener('visibilitychange',()=>{if(!document.hidden&&online){lock();push()}});
const setSt=(from,data)=>runTransaction(db,async x=>{const r=doc(db,'trips',T.id),s=(await x.get(r)).data();if(s.status!==from||(me.role==='d'&&s.offer!==U.uid))throw{code:'gone'};x.update(r,data)}).catch(e=>e.code==='gone'?toast('تغيرت حالة الطلب.'):fail(e));

/* الشاشات */
const names={acc:'بالطريق',here:'وصل',ride:'الرحلة',done:'النهاية'},ord=Object.keys(names);
const steps=s=>`<div class="steps">${ord.map((k,i)=>`<span class="${i<=ord.indexOf(s)?'d':''}">${names[k]}</span>`).join('')}</div>`;
const chat=q=>`<div class="box"><h3>المراسلة</h3><div id="mlist" class="mlist">${mlist()}</div><div class="q">${q.map(t=>`<button data-msg>${t}</button>`).join('')}</div>${typer('tform','ttext',200)}</div>`;
const payBox=to=>to?`<p>الدفع إلى: <b><bdi>${/^https:\/\//.test(to)?`<a href="${esc(to)}" target="_blank" rel="noopener">رابط الدفع</a>`:esc(to)}</bdi></b></p>`:'<p>طريقة الدفع بعدها ما مضافة، راجع إدارة التطبيق.</p>';
const tel=(p,x)=>`<a class="btn teal f" href="tel:${esc(p)}">${x} ${ph(p)}</a>`;
function cust(){
 if(!T){const f=fare(),o=k=>[['أحياء النجف والكوفة',city],['خارج مدينة النجف',p=>!city(p)]].map(([l,t])=>`<optgroup label="${l}">${cfg.places.filter(t).map(p=>`<option ${p.n===sel[k]?'selected':''}>${esc(p.n)}</option>`).join('')}</optgroup>`).join('');
  return`<h2>وين الوجهة؟</h2><button data-a="gps">${pick?'مكانك محدد، تحديث الموقع':'حدد مكاني بالـ GPS'}</button><div class="row"><label class="f">من<select data-s="from">${o('from')}</select></label><label class="f">إلى<select data-s="to">${o('to')}</select></label></div>
  ${gpsFare()?`<p class="m">${dest?'النقطة الذهبية هي الوجهة، اسحبها للمكان المضبوط.':'اضغط على الخريطة بمكان الوجهة.'}</p>`:''}
  ${me.g==='f'?`<h3>منو يوصلج؟</h3>${wants(sel.want)}`:''}
  <label>الدفع<select data-s="pay"><option value="m" ${sel.pay==='m'?'selected':''}>ماستر لصاحب السيارة</option><option value="c" ${sel.pay==='c'?'selected':''}>نقدي للسايق</option></select></label>
  <div><div class="big">${f.e?'—':iq(f.f)}</div><p class="m">${f.e||f.l}</p></div><button class="main" data-a="order" ${f.e||!pick?'disabled':''}>${pick?'اطلب أقرب تكسي':'حدد مكانك أولاً'}</button>`}
 if(T.status==='search'||T.status==='rejected')return`<h2>ندور أقرب تكسي…</h2><p>من ${esc(T.from.n)} إلى ${esc(T.to.n)}، ${iq(T.fare)}</p><p class="m">خلي الشاشة مفتوحة. إذا ما جاوب السايق خلال ٣٠ ثانية ينتقل الطلب للي بعده.</p><button data-a="cancel">إلغاء الطلب</button>`;
 if(T.status==='none')return`<h2>ماكو تكسي متاح هسه</h2><button class="main" data-a="again">حاول مرة ثانية</button><button data-a="cancel">إلغاء الطلب</button>`;
 if(T.status==='done')return`<h2>الحمد لله على السلامة</h2><div class="card"><span>${T.pay==='m'?'حوّل الأجرة إلى ماستر '+esc(T.drv.name):'الدفع نقدي للسايق'}</span><div class="big">${iq(T.fare)}</div>${T.paid==='claimed'?'<span>بانتظار تأكيد السايق</span>':T.paid==='ok'?'<span>تم تأكيد الدفع</span>':''}</div>${T.paid==='no'?payBox(T.drv.payTo)+`<button class="main" data-a="paid">حوّلت المبلغ</button>`:''}
  <div class="box"><h3>تقييم ${esc(T.drv.name)}</h3><div class="stars">${[1,2,3,4,5].map(i=>`<button data-star="${i}" class="${T.rate>=i?'s':''}" aria-label="${ar(i)} نجوم">★</button>`).join('')}</div></div>${T.paid==='no'?'':'<button class="main" data-a="close">رحلة جديدة</button>'}`;
 return steps(T.status)+`<div class="box trk"><div class="who">${face(T.drv.photo,T.drv.fem)}<div><h3>${esc(T.drv.name)}</h3><span>${esc(T.drv.car)}</span></div></div><div class="plate">${pl8(T.drv.plate)}</div><div class="row">${tel(T.drv.phone,'اتصال')}</div><p>رمز الرحلة <b>${ar(esc(T.code))}</b>. اسأل السايق عن الرمز قبل الصعود، لازم يكون نفسه.</p></div><button data-a="share">مشاركة معلومات الرحلة ويه الأهل</button><div class="row"><b>${iq(T.fare)}</b><span>${T.pay==='m'?'ماستر':'نقدي'}</span></div>${T.status==='ride'?'':chat(['أنا يم الباب','دقيقتين وأنزل','وين وصلت؟'])+'<button data-a="cancel">إلغاء الطلب</button>'}`}
const tabs=()=>`<div class="seg s3">${[['a','الإدارة'],['c','الزبون'],['d','السايق']].map(([k,l])=>`<button data-mode="${k}" aria-pressed="${mode===k}">${l}</button>`).join('')}</div>`;
const myCar=()=>`<h2>سجل سيارتك كسايق</h2><p class="m">${isAdmin?'بعد التسجيل اقبل الطلب من شاشة الإدارة.':'حسابك ما بيه سيارة مسجلة. سجلها وانتظر موافقة الإدارة.'}</p><form id="mycar">${picker('pic','صورتك الشخصية')}<p class="m">صورة وجه واضحة، تطلع للزبون بعد ما تقبل طلبه. للسايقة اختيارية.</p><label>نوع السيارة ولونها<input id="car" required maxlength="50"></label><label>رقم السيارة<input id="plate" required maxlength="20"></label><label>حساب استلام الأجرة بالماستر<input id="payto" maxlength="200"></label><p class="m">${PAYHINT} تگدر تضيفه بعدين.</p><button class="main">تسجيل</button></form>`;
function driver(){if(D===null)return'<p>جاري الفتح…</p>';if(D===false)return myCar();
 if(D.ok!==1)return`<h2>${D.ok===0?'حسابك بانتظار الموافقة':'الحساب موقوف'}</h2><p>${D.ok===0?'الإدارة تراجع معلوماتك، وتنفتح الشاشة أول ما توافق.'+(cfg.rate.free?' أول '+ar(cfg.rate.free)+' يوم مجاناً بدون دفع.':''):'راجع إدارة التطبيق.'}</p>${waBtn(`السلام عليكم، سجلت سايق بتكسي بنات النجف.\nالاسم: ${D.name}\nالهاتف: ${D.phone}\nالسيارة: ${D.car}، ${D.plate}`)}${D.ok===0?`<div class="box">${tips()}</div>`:''}`;
 const left=Math.max(0,Math.ceil((D.sub.toMillis()-Date.now())/864e5));let h='';
 if(T&&T.status==='search')h=`<div class="box"><h2>طلب جديد</h2><p>${esc(T.custName)} (${T.custG==='f'?'زبونة':'زبون'})<br>من <b>${esc(T.from.n)}</b>${pos?'، يبعد عنك '+ar(hav(pos,T.from.at).toFixed(1))+' كم':''}<br>إلى <b>${esc(T.to.n)}</b></p><div class="big">${iq(T.fare)}</div><p class="m">${T.pay==='m'?'ماستر':'نقدي'}، ${esc(T.label)}</p><button class="main" data-a="accept">اقبل الطلب</button><button data-a="reject">رفض</button></div>`;
 else if(T){const n={acc:['here','وصلت للزبون'],here:['ride','ابدأ الرحلة'],ride:['done','أنهِ الرحلة']}[T.status],g=T.status==='ride'?T.to.at:T.from.at;
  h=steps(T.status)+`<div class="box"><h3>${esc(T.custName)} (${T.custG==='f'?'زبونة':'زبون'})</h3><p>من <b>${esc(T.from.n)}</b><br>إلى <b>${esc(T.to.n)}</b></p><div class="big">${iq(T.fare)}</div><p>رمز الرحلة <b>${ar(esc(T.code))}</b>، ${T.pay==='m'?'الأجرة تتحول إلى حسابك بالماستر':'استلم المبلغ نقداً'}</p>${g?`<a class="btn gold" target="_blank" rel="noopener" href="https://www.google.com/maps/dir/?api=1&destination=${g[0]},${g[1]}">افتح الطريق بخرائط گوگل</a>`:''}<button class="main" data-step="${n[0]}">${n[1]}</button></div>${T.status==='ride'?'':chat(['أنا بالطريق','وصلت للباب','زحمة، أتأخر شوية'])}`}
 else h=`<button class="main ${online?'gold':''}" data-a="${online?'off':'on'}" ${canWork()?'':'disabled'}>${online?'متاح، اضغط للإيقاف':'ابدأ استقبال الطلبات'}</button><p class="m">${online?'خلي التطبيق مفتوح والشاشة شغالة. من يجيك طلب يظل يرن لحد ما ترد.':canWork()?'ما توصلك طلبات هسه.':'جدد الاشتراك حتى تستقبل طلبات.'}</p><div class="row"><button class="f" data-a="bell">جرب صوت الطلب</button><button class="f" data-a="tips" aria-expanded="${tip}">تعليمات السايق</button></div>${tip?`<div class="box">${tips()}</div>`:''}`;
 const wait=hist.filter(t=>t.paid==='claimed');if(wait.length)h=`<div class="box"><h3>تحويلات بانتظار تأكيدك</h3>${wait.map(t=>`<div class="li"><span><b>${esc(t.custName)}</b> حوّل ${iq(t.fare)}، رمز الرحلة ${ar(esc(t.code))}</span><button class="gold" data-paid="${t.id}">وصل المبلغ</button></div>`).join('')}</div>`+h;
 h+=`<div class="card"><span>الاشتراك الشهري لصاحب التطبيق${cfg.rate.off?'، خصم '+ar(cfg.rate.off)+'٪':''}</span><div class="big">${iq(subPrice())}</div><span>${D.claim?'بانتظار تأكيد الإدارة':left?'باقي '+ar(left)+' يوم':'الاشتراك منتهي'}</span></div>${!D.claim&&left<=7?payBox(cfg.payTo)+`<button data-a="claim" ${cfg.payTo?'':'disabled'}>دفعت الاشتراك</button>`:''}`;
 return h+`<div class="nums"><div><b>${ar(hist.length)}</b>رحلات مكتملة</div><div><b>${iq(hist.reduce((s,t)=>s+t.fare,0))}</b>مجموع الأجور</div></div><div class="box"><h3>صورتي ومعلوماتي</h3><div class="who">${face(D.newPhoto||D.photo,D.fem)}<div><b>${esc(D.name)}</b><br>${esc(D.car)}<br>رقم السيارة: ${pl8(D.plate)}<br>الهاتف: ${ph(D.phone)}</div></div><label class="pick"><span class="btn">${D.photo||D.newPhoto?'تغيير الصورة':'إضافة صورة'}</span><input type="file" id="mypic" accept="image/*"></label><p class="m">${D.newPhoto?'الصورة الجديدة بانتظار موافقة الإدارة.':'هاي المعلومات ورقم هاتفك تطلع للزبون بعد ما تقبل طلبه.'}</p></div><div class="box"><label>حساب استلام الأجرة بالماستر<input data-mypay value="${esc(D.payTo)}" maxlength="200"></label><p class="m">${D.payTo?'يظهر للزبون بعد ما تقبل طلبه.':'بدونه توصلك الطلبات النقدية فقط.'} ${PAYHINT}</p></div>`}
const gmap=a=>a?`<a class="btn" style="background:var(--bg)" target="_blank" rel="noopener" href="https://www.google.com/maps/search/?api=1&query=${+a[0]},${+a[1]}">مكانه بالخريطة</a>`:'';
/* حالة كل سيارة: برحلة، جاهزة (آخر إشارة خلال ١٥٠ ثانية)، أو مو شغالة */
function cars(){const ok=A.drivers.filter(d=>d.ok===1&&d.sub.toMillis()>Date.now()).map(d=>{const t=A.active.find(t=>t.offer===d.id&&t.status!=='search'),l=A.live.find(l=>l.id===d.id&&(l.at?.toMillis()??9e15)>Date.now()-150000);return{d,t,l,k:t?1:l?0:2}}).sort((a,b)=>a.k-b.k),n=k=>ar(ok.filter(x=>x.k===k).length);
 return`<div class="box"><h3>السيارات هسه</h3><div class="nums n3"><div><b>${n(0)}</b>جاهزة</div><div><b>${n(1)}</b>برحلة</div><div><b>${n(2)}</b>مو شغالة</div></div>${ok.map(({d,t,l,k})=>`<div class="li"><div class="row"><span><b>${esc(d.name)}</b>، ${esc(d.car)}<br>رقم السيارة: ${pl8(d.plate)}</span><b class="st st${k}">${['جاهزة','برحلة','مو شغالة'][k]}</b></div>${t?`<span class="m">${{acc:'بالطريق للزبون',here:'وصل للزبون',ride:'الزبون وياه'}[t.status]}، من ${esc(t.from.n)} إلى ${esc(t.to.n)}</span>`:''}${tel(d.phone,'اتصال')}${gmap(t?t.dloc:l?[l.lat,l.lng]:null)}</div>`).join('')||'<p class="m">بعد ماكو سيارات مقبولة ومشتركة.</p>'}<p class="m">«مو شغالة» يعني السايق ساد التطبيق أو ما ضاغط على استقبال الطلبات.</p></div>`}
setInterval(()=>{if(adm()&&U&&!sup)draw()},30000);
function admin(){const pl=d=>d.plate.replace(/[٠-٩]/g,c=>'٠١٢٣٤٥٦٧٨٩'.indexOf(c)).replace(/\s/g,''),w=A.drivers.filter(d=>d.ok===0),c=A.drivers.filter(d=>d.claim);
 const np=A.drivers.filter(d=>d.newPhoto);const info=d=>`<div class="who">${face(d.photo,d.fem)}<span><b>${esc(d.name)}</b> (${d.fem?'امرأة':'رجل'})<br>${esc(d.car)}<br>رقم السيارة: ${pl8(d.plate)}<br>الهاتف: ${ph(d.phone)}</span></div>`,F=[['near','أحياء قريبة'],['far','أحياء بعيدة'],['man','النجف والمناذرة'],['km','خارج النجف، للكيلومتر'],['sub','اشتراك السايق الشهري'],['off','خصم الاشتراك ٪'],['free','أيام مجانية للسايق الجديد']];
 return`<h2>لوحة الإدارة</h2><div class="nums"><div><b>${ar(A.active.length)}</b>طلبات ورحلات جارية</div><div><b>${ar(A.drivers.filter(d=>d.ok===1&&d.sub.toMillis()>Date.now()).length)}</b>سواق مشتركين</div></div>
 ${cars()}
 <div class="box"><h3>بانتظارك</h3>${w.map(d=>`<div class="li">${info(d)}${A.drivers.some(o=>o.id!==d.id&&pl(o)===pl(d))?'<b style="color:var(--p)">انتبه: رقم السيارة مسجل بحساب ثاني.</b>':''}<div class="row"><button class="gold f" data-ok="${d.id}">قبول</button><button class="f" data-stop="${d.id}">رفض</button></div></div>`).join('')}${c.map(d=>`<div class="li"><span><b>${esc(d.name)}</b> يگول دفع الاشتراك ${iq(subPrice())}</span><div class="row"><button class="gold f" data-add="${d.id}">وصل المبلغ</button><button class="f" data-deny="${d.id}">ما وصل</button></div></div>`).join('')}${np.map(d=>`<div class="li"><div class="who">${face(d.newPhoto,d.fem)}<span><b>${esc(d.name)}</b> رفع صورة جديدة</span></div><div class="row"><button class="gold f" data-picok="${d.id}">قبول الصورة</button><button class="f" data-picno="${d.id}">رفض</button></div></div>`).join('')}${w.length+c.length+np.length?'':'<p class="m">ماكو شي ينتظر.</p>'}</div>
 <div class="box"><h3>رسائل الدعم</h3>${A.support.map(t=>`<div class="li"><span><b>${esc(t.name)}</b> (${t.role==='d'?'سايق':'زبون'})${t.open?'، <b style="color:var(--p)">ينتظر الرد</b>':''}<br><span class="m">${esc((t.msgs.at(-1)?.t||'').slice(0,80))}</span></span><button class="${t.open?'gold':''}" data-sup="${t.id}">فتح المحادثة</button></div>`).join('')||'<p class="m">ماكو رسائل.</p>'}</div>
 <div class="box"><h3>أرقام الدعم</h3><label>رقم اتصال مسؤول التطبيق<input data-ct="tel" type="tel" inputmode="tel" placeholder="07xxxxxxxxx" value="${esc(cfg.tel)}"></label><label>رقم الواتساب<input data-ct="wa" type="tel" inputmode="tel" placeholder="07xxxxxxxxx" value="${esc(cfg.wa)}"></label><p class="m">تطلع للزبائن والسواق بشاشة الدعم. إذا خليتها فارغة، ما يطلع الزر.</p></div>
 <div class="box"><h3>الأسعار بالدينار</h3><div class="nums">${F.map(([k,l])=>`<label>${l}<input data-rate="${k}" type="number" min="0" value="${cfg.rate[k]}"></label>`).join('')}</div><label>حساب استلام الاشتراكات بالماستر<input data-pay value="${esc(cfg.payTo)}" maxlength="200"></label><p class="m">يظهر للسواق وقت تجديد الاشتراك. ${PAYHINT}</p></div>
 <div class="box"><h3>الأحياء</h3><p class="m">اضغط على الحي حتى يصير قريب أو بعيد. الغامق بعيد.</p><div class="q">${cfg.places.map((p,i)=>city(p)?`<button data-far="${i}" class="${p.far?'far':''}">${esc(p.n)}</button>`:'').join('')}</div><label>حي جديد<input id="np" maxlength="40"></label><button data-a="addp">إضافة الحي</button></div>
 <div class="box"><h3>السواق</h3>${A.drivers.filter(d=>d.ok).map(d=>`<div class="li">${info(d)}<span class="m">${d.ok!==1?'موقوف':d.sub.toMillis()>Date.now()?'باقي '+ar(Math.ceil((d.sub.toMillis()-Date.now())/864e5))+' يوم':'بدون اشتراك'}</span><div class="row"><button class="f" data-add="${d.id}">زيادة ٣٠ يوم</button><button class="f" data-sup="${d.id}">مراسلة</button>${d.ok===1?`<button class="f" data-stop="${d.id}">إيقاف</button>`:`<button class="f" data-ok="${d.id}">تفعيل</button>`}</div><button style="color:var(--p)" data-del="${d.id}">حذف السايق</button></div>`).join('')||'<p class="m">بعد ماكو سواق.</p>'}</div>`}
function draw(){const a=document.activeElement;if(a&&['stext','ttext'].includes(a.id)){const l=$('mlist');if(l){l.innerHTML=mlist();l.scrollTop=1e6;draw.w=true;return}}if(a?.matches?.('#v input')&&(view==='admin'||a.closest('#mycar')||'mypay'in a.dataset)){draw.w=true;return}
 $('hero').hidden=!!me;$('bar').hidden=!me;$('map').hidden=!me||adm()||!!sup||hi;$('supb').hidden=!me||isAdmin;$('supb').classList.toggle('new',!!SD&&!SD.seen);
 $('v').innerHTML=!U?login():view==='broken'?'<h2>الحساب غير مكتمل</h2><p>سوي حساب جديد أو راجع الإدارة.</p><button data-a="out">خروج</button>':hi?greet():(isAdmin&&!sup?tabs():'')+(sup?support():adm()?admin():(me.role==='c'?cust():driver())+(sup?'':`<p class="m">رمز الحساب: <bdi>${esc(U.uid)}</bdi></p>`));const l=$('mlist');if(l)l.scrollTop=1e6}
document.addEventListener('focusout',()=>setTimeout(()=>{if(draw.w){draw.w=false;draw()}},400));

const drvRef=i=>doc(db,'drivers',i),tripRef=()=>doc(db,'trips',T.id),saveCfg=x=>{cfg={...cfg,...x};return setDoc(doc(db,'config','main'),cfg)};
const act={tips(){tip=!tip;draw()},bell:()=>{unlock();alarm();toast('هذا صوت الطلب. إذا ما سمعته، علّي صوت الموبايل.')},hi(){hi=false;draw();scrollTo(0,0);setTimeout(()=>{map?.invalidateSize();drawMap(true)},50)},support(){hi=false;sup=U.uid;markSeen();draw();scrollTo(0,0)},supback(){sup=null;draw();setTimeout(()=>{map?.invalidateSize();drawMap(true)},50)},solved:()=>updateDoc(doc(db,'support',sup),{open:false}),reg(){reg=reg?null:'f';draw()},async out(){hi=false;ring(false);if(online)await offline();await signOut(auth)},async gps(){try{pick=await locate();draw();calcRoute();drawMap(true)}catch(e){toast('فعلي الموقع من إعدادات الموبايل.')}},order,again:()=>move(true),
 cancel:()=>setSt(T.status,{status:'cancel'}),paid:()=>updateDoc(tripRef(),{paid:'claimed'}),close:()=>updateDoc(tripRef(),{status:'closed'}),
 async share(){const t=`أنا بتكسي ${T.drv.name}، ${T.drv.car}، رقم السيارة ${T.drv.plate}، الهاتف ${T.drv.phone}. من ${T.from.n} إلى ${T.to.n}.`;if(navigator.share)await navigator.share({text:t}).catch(()=>{});else{await navigator.clipboard.writeText(t);toast('انتسخت المعلومات.')}},
 on:goOnline,off:offline,accept:()=>setSt('search',{status:'acc',drv:{name:D.name,car:D.car,plate:D.plate,phone:D.phone,fem:D.fem,payTo:D.payTo,photo:D.photo||''}}),reject:()=>setSt('search',{status:'rejected'}),claim:()=>updateDoc(drvRef(U.uid),{claim:true}),
 addp(){const n=$('np').value.trim();if(!n||cfg.places.some(p=>p.n===n))return toast(n?'هذا الحي موجود.':'اكتب اسم الحي.');return saveCfg({places:[...cfg.places,P(n,'n')]})}};
document.addEventListener('click',async e=>{const b=e.target.closest('button');if(!b||b.disabled)return;const d=b.dataset;if(b.closest('form')&&!d.reg)return;
 try{b.disabled=true;
  if(d.mode){if(d.mode!==mode){if(online)await offline();mode=d.mode;T=D=null;clearTimeout(offerTimer);await start(U)}}
  else if(d.del){const x=A.drivers.find(y=>y.id===d.del);if(A.active.some(t=>t.offer===d.del&&t.status!=='search'))return toast('عنده رحلة جارية، احذفه بعد ما تخلص.');if(!confirm('حذف السايق '+x.name+'؟ تنمسح معلوماته وصورته واشتراكه، وما ترجع.'))return;await deleteDoc(doc(db,'live',d.del));await deleteDoc(drvRef(d.del));toast('انحذف السايق.')}
  else if(d.sup){sup=d.sup;draw();scrollTo(0,0)}else if(d.a)await act[d.a]();else if(d.reg){reg=d.reg;draw()}else if('want'in d){sel.want=d.want;draw()}
  else if('msg'in d)await updateDoc(tripRef(),{msgs:arrayUnion({w:me.role,t:b.textContent,k:Date.now()})});
  else if(d.star)await updateDoc(tripRef(),{rate:+d.star});else if(d.step)await setSt(T.status,{status:d.step});
  else if(d.ok){const x=A.drivers.find(y=>y.id===d.ok);await updateDoc(drvRef(d.ok),x.sub.toMillis()===0&&cfg.rate.free?{ok:1,sub:Timestamp.fromMillis(Date.now()+cfg.rate.free*864e5)}:{ok:1})}
  else if(d.stop){await updateDoc(drvRef(d.stop),{ok:-1});await deleteDoc(doc(db,'live',d.stop))}
  else if(d.add){const x=A.drivers.find(y=>y.id===d.add);await updateDoc(drvRef(d.add),{claim:false,sub:Timestamp.fromMillis(Math.max(Date.now(),x.sub.toMillis())+30*864e5)})}
  else if(d.picok){const x=A.drivers.find(y=>y.id===d.picok);await updateDoc(drvRef(d.picok),{photo:x.newPhoto,newPhoto:''})}else if(d.picno)await updateDoc(drvRef(d.picno),{newPhoto:''});
  else if(d.deny)await updateDoc(drvRef(d.deny),{claim:false});else if(d.paid)await updateDoc(doc(db,'trips',d.paid),{paid:'ok'});
  else if(d.far)await saveCfg({places:cfg.places.map((p,i)=>i==d.far?{...p,far:!p.far}:p)})}
 catch(err){fail(err)}finally{if(b.isConnected)b.disabled=false}});
document.addEventListener('change',async e=>{const t=e.target,d=t.dataset;try{
 if(t.type==='file'){const f=t.files[0];if(!f)return;let p;try{p=await shrink(f)}catch(x){return toast('ما انفتحت الصورة، اختار صورة ثانية.')}
  if(t.id==='mypic'){await updateDoc(drvRef(U.uid),{newPhoto:p});toast('انرفعت الصورة، بانتظار الموافقة.')}else{picData=p;$(t.id+'-v').innerHTML=`<img class="face" src="${p}" alt="">`}return}
 if(d.s){sel[d.s]=t.value;if(d.s==='to')dest=place(sel.to).at;draw();calcRoute()}
 else if(d.rate){const v=Math.round(+t.value);if(d.rate==='off'?!(v>=0&&v<=90):d.rate==='free'?!(v>=0&&v<=365):!(v>0))return toast(d.rate==='off'?'الخصم من ٠ إلى ٩٠.':d.rate==='free'?'الأيام من ٠ إلى ٣٦٥.':'اكتب رقم أكبر من صفر.');await saveCfg({rate:{...cfg.rate,[d.rate]:v}});toast('انحفظ.')}
 else if('mypay'in d){const v=t.value.trim();if(isCard(v))return toast(CARDMSG);await updateDoc(drvRef(U.uid),{payTo:v});lastPush=0;push();toast('انحفظ.')}
 else if('ct'in d){const v=t.value.trim(),n=v?norm(v):'';if(n===null)return toast('اكتب الرقم بصيغة 07xxxxxxxxx.');t.value=n;await saveCfg({[d.ct]:n});toast('انحفظ.')}
 else if('pay'in d){const v=t.value.trim();if(isCard(v))return toast(CARDMSG);await saveCfg({payTo:v});toast('انحفظ.')}}catch(err){fail(err)}});

/* تحديث تلقائي: يقارن رقم النسخة بالمنشور، ولا يقاطع رحلة أو كتابة */
const VER=10;
async function checkUpdate(){try{if(T||online||sup||document.activeElement?.matches?.('input'))return;const r=await fetch('version.txt?t='+Date.now(),{cache:'no-store'});if(!r.ok)return;const v=parseInt(await r.text(),10);if(!(v>VER))return;
 const k='upd'+v,n=+(sessionStorage.getItem(k)||0);if(n>=3)return;sessionStorage.setItem(k,n+1);location.replace('./?v='+v+'.'+n)}catch(e){}}
document.addEventListener('visibilitychange',()=>{if(!document.hidden)checkUpdate()});setInterval(checkUpdate,3e5);setTimeout(checkUpdate,1500);

if(!firebaseConfig.apiKey)$('v').innerHTML='<h2>بعد باقي ربط Firebase</h2><p>الصق إعدادات المشروع بملف config.js.</p>';
else{const app=initializeApp(firebaseConfig);auth=getAuth(app);db=getFirestore(app);
 onAuthStateChanged(auth,u=>{if(booting)return;if(u)start(u).catch(fail);else{subs.forEach(f=>f());subs=[];U=me=T=D=null;isAdmin=false;mode='a';clearTimeout(offerTimer);draw()}})}
