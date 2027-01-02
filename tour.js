/*v167*//* تجوال: خارطة أي محافظة بأحيائها، والأجرة بين أي مكانين. ينزل بس من ينضغط الزر.
   للمشاهدة بس: ما يسوي طلب ولا يكتب شي بالسيرفر. السعر من نفس دالة الطلبات (g.fare)، والأماكن المحفوظة تبقى بالموبايل */
export function tourMake(g){
const{L,esc,ar,iq,S,N,hav,toast,ic,kmT}=g,$=i=>document.getElementById(i);
let M=null,el=null,K='',A=null,B=null,act='b',ed='',pn='',R=null,rq=0,mk={},ln=null,PL=null,qs='',ALL=false,C={};
const G=()=>g.govs(),gv=()=>G().find(x=>x.n===K)||G()[0],key=()=>gv().k||'';
const load=async k=>{try{PL=PL||await g.places();return await PL.build(k)}catch(e){return false}};
/* أقرب اسم محفوظ للنقطة، حتى يطلع اسم قبل ما يجاوب النت */
const near=p=>{const k=(G().find(x=>x.n===g.at(p))||{}).k||'';if(!PL?.ready(k))return null;let b=null,d=9;for(const[t,m]of[['h',1.2],['t',4],['v',2]])for(const x of PL.list(k,t)){const q=hav(p,[x[1],x[2]]);if(q<m&&q/m<d){d=q/m;b=x[0]}}return b};
const P=(p,n,x={})=>({p,n,a:g.at(p)||'',...x});
const sub=x=>x.me?'':[x.h?.n&&x.h.n!==x.n?x.h.n:'',x.a&&x.a!==x.n&&x.a!==x.h?.n?x.a:''].filter(Boolean).join('، ');
const icon=k=>L.divIcon({className:'',html:`<i class="spot sp${k}"></i>`,iconSize:[26,26],iconAnchor:[13,13]});
const pins=()=>{for(const[k,x]of[['a',A],['b',B]]){if(!x){mk[k]?.remove();delete mk[k]}else if(mk[k])mk[k].setLatLng(x.p);else mk[k]=L.marker(x.p,{icon:icon(k),interactive:false}).addTo(M)}
 ln?.remove();ln=null;if(R?.line)ln=L.layerGroup([L.polyline(R.line,{color:'#fff',weight:9,opacity:.9}),L.polyline(R.line,{color:'#760D37',weight:5,...(R.est?{dashArray:'8 8'}:{})})]).addTo(M)};
const row=(k,t,x)=>`<button type="button" class="tjr" data-tj="${k}" aria-pressed="${act===k}"><i class="spot sp${k}"></i><small>${t}</small><span><b>${x?x.me?'موقعي هسه':esc(x.n||'المكان اللي حددته'):'حدده بالخارطة'}</b>${x&&sub(x)?`<em>${esc(sub(x))}</em>`:''}</span>${x?`<i class="tjc">${ed===k?'':'غيّر'}</i>`:''}</button>`;
/* الرجوع خطوة وحدة جوه التجوال: البحث، بعدها «إلى»، بعدها «من». والخروج زر وحده */
const own=()=>!A||A.me,canBk=()=>!$('tjq')?.hidden||!!ed||!!B||!own();
const back=()=>{if(!$('tjq').hidden)return sOpen('');if(ed){ed='';act='b';return sheet()}if(B){B=null;act='b';return void way()}if(!own()){const m=g.here();A=m?P(m,'',{me:1}):null;act=A?'b':'a';return void way()}};
const pill=()=>{const e=$('tjp');if(!e)return;const n=g.saved().length;e.hidden=!n;e.querySelector('b').textContent=n?ar(n):''};
const sheet=()=>{const e=$('tjs');if(!e)return;$('tjbk').hidden=!canBk();pill();const sv=B&&g.saved().some(x=>hav(x.p,B.p)<.02);const f=A&&B?R?g.fare(A,B,R):{e:'نحسب الطريق…'}:null;
 e.innerHTML=`${row('a','من',A)}${row('b','إلى',B)}${act==='a'&&!A?.me?'<button type="button" class="slm" data-tj="me">من موقعي هسه</button>':''}
 ${ed?`<p class="m"><b>اضغط على المكان الجديد بالخارطة، أو ابحث عنه.</b></p>`:''}${!A||!B?ed?'':`<p class="m">${!B&&act==='b'?'اضغط على أي مكان بالخارطة، وتطلع المسافة والأجرة.':'اضغط على المكان بالخارطة.'}</p>`:
 `<div class="tjf" aria-live="polite">${f.e?`<b>${esc(f.e)}</b>`:`<b>${iq(f.f)}</b><span>تقريباً، ${ar(R.km.toFixed(1)).replace('.','٫')} كم${R.min?`، ${kmm(R.min)}`:''}</span>`}</div>${f.soon?`<p class="tjn">الخدمة هنا قريباً${f.soon===1?'':`: ${esc(f.soon)}`}</p>`:''}
 <div class="tjb"><button type="button" data-tj="way">شوف الطريق</button>${sv?'<button type="button" class="tjok" disabled>✓ محفوظ</button>':'<button type="button" data-tj="save">احفظ المكان</button>'}${g.cust()&&!f.soon&&!f.e?'<button type="button" class="gold" data-tj="book">احجز لباجر</button>':''}</div>`}`};
const kmm=m=>m<60?`${ar(m)} دقيقة`:`${ar(Math.floor(m/60))} ساعة${m%60?` و${ar(m%60)} دقيقة`:''}`;
/* طلب واحد للطريق بعد ما ينحدد المكانين، ونفس المشوار ما ينطلب مرتين */
const way=async()=>{R=null;const n=++rq;pins();sheet();if(!A||!B)return;const k=[...A.p,...B.p].map(x=>x.toFixed(4)).join();let r=C[k];if(!r){r=await g.route(A.p,B.p);if(!r.est)C[k]=r}if(n!==rq||!el)return;R=r;pins();sheet();/* العلامة ما تبقى جوّه زر «المحفوظة» */M.invalidateSize({pan:false});if(B)M.panInside(B.p,{paddingTopLeft:[30,60],paddingBottomRight:[30,84],animate:false})};
const put=async(k,x)=>{if(k==='a')A=x;else B=x;const go=way();if(x.me||x.sv)return go;const h=await g.hood(x.p);if((k==='a'?A:B)!==x)return;x.h=h.h||null;if(!x.fix){const t=S(h.t).split('، ');x.n=x.near||t[0]||h.h?.n||''}sheet();await go};
const bare=s=>g.bare(s);
const tap=p=>{if(hav(p,[33.2,43.7])>720)return;const k=act,n=near(p),x=P(p,n||'',{near:n});ed='';if(k==='a')act='b';put(k,x)};
const fly=(p,z)=>M.setView(p,z,{animate:hav([M.getCenter().lat,M.getCenter().lng],p)<60});
/* ===== البحث ===== */
const find=()=>{const k=key(),t=qs.trim(),b=bare(t),r=[];if(b.length<2)return r;const add=(n,a,p,G)=>{if(r.length<24&&!r.some(x=>bare(x.n)===bare(n)&&hav(x.p,p)<1))r.push({n,a,p,G})};
 const c=gv().c;if(PL?.ready(k))for(const x of PL.find(t,c,10,k))add(x.n,[x.a,gv().n].filter(Boolean).join('، '),x.p,gv().n);
 for(const y of G()){if(bare(y.n).includes(b))add(y.n,'محافظة',y.c,y.n);for(const d of y.t||[])if(d[1]&&bare(d[0]).includes(b))add(d[0],[d[3],y.n].filter(Boolean).join('، '),[d[1],d[2]],y.n);if(ALL&&y.n!==gv().n&&PL?.ready(y.k||''))for(const x of PL.find(t,y.c,3,y.k||''))add(x.n,[x.a,y.n].filter(Boolean).join('، '),x.p,y.n)}return r};
let FR=[];const list=()=>{const e=$('tjl');if(!e)return;FR=find();const sv=g.saved();if(pn==='s'&&!sv.length){e.innerHTML='<p>ما عندك مكان محفوظ. اختار مكان بالخارطة واضغط «احفظ المكان».</p>';return}e.innerHTML=(bare(qs).length<2?(sv.length?`${pn==='s'?'<p class="m">اضغط على المكان حتى تروحله.</p>':'<h3>المحفوظة</h3>'}${sv.map((x,i)=>`<div class="tjv"><button type="button" class="crow" data-tjs="${i}"><span class="f"><b>${esc(x.n)}</b><span class="cl">${esc(x.a||x.to||'')}</span></span></button><button type="button" class="tjx" data-tjd="${i}" aria-label="حذف ${esc(x.n)}">×</button></div>`).join('')}`:'')+(pn==='s'?'':'<p class="m">اكتب اسم مدينة أو حي أو قرية بأي محافظة.</p>'):FR.map((x,i)=>`<button type="button" class="crow" data-tjf="${i}"><span class="f"><b>${esc(x.n)}</b><span class="cl">${esc(x.a)}</span></span></button>`).join('')+(FR.length?'':`<p><b>ما لگينا «${esc(qs.trim())}»${ALL?'':' بـ'+esc(gv().n)}.</b></p>`)+(ALL===true||pn==='s'?'':`<button type="button" class="gold" data-tj="all" ${ALL?'disabled':''}>${ALL?'ندور بكل المحافظات…':'دور بكل المحافظات'}</button>`))};
const sOpen=v=>{pn=v||'';$('tjq').hidden=!v;if(v){$('toast').hidden=true;qs='';$('tji').value='';$('tji').hidden=v==='s';$('tjh2').hidden=v!=='s';list();if(v!=='s')$('tji').focus()}else{document.activeElement?.blur();sheet()}};
const allGo=async()=>{ALL=1;list();for(const y of G())await load(y.k||'');ALL=true;if(el)list()};
const pick=(x,z)=>{ed='';sOpen('');if(x.G&&x.G!==K)setG(x.G,true);fly(x.p,z||14);put(act,P(x.p,x.n,{fix:1,...(x.sv?{sv:1,h:x.h}:{})}));if(act==='a')act='b';sheet()};
const setG=(n,stay)=>{K=n;const s=$('tjg');if(s)s.value=n;if(!stay)fly(gv().c,key()?12:13);load(key()).then(()=>{if(el){names?.();list()}})};
let names=null;
const click=e=>{const b=e.target.closest('[data-tj],[data-tjf],[data-tjs],[data-tjd]');if(!b||b.disabled)return;e.stopPropagation();const d=b.dataset,v=d.tj;
 if(d.tjf)return pick(FR[+d.tjf]);if(d.tjs){const x=g.saved()[+d.tjs];return x&&pick({n:x.n,p:x.p,sv:1,h:{n:x.to},G:g.at(x.p)},15)}if(d.tjd){g.unsave(+d.tjd);list();return sheet()}
 if(v==='x')return close();if(v==='bk')return back();if(v==='q')return sOpen('q');if(v==='sv')return sOpen('s');if(v==='qx')return sOpen('');if(v==='all')return allGo();
 if(v==='a'||v==='b'){act=v;const x=v==='a'?A:B;ed=x?v:'';if(x)fly(x.p,Math.max(M.getZoom(),13));return sheet()}
 if(v==='me'){const m=g.here();if(!m)return toast('بانتظار موقعك.');act='b';ed='';return put('a',P(m,'',{me:1}))}
 if(v==='way'&&A&&B)return void M.fitBounds(L.latLngBounds(R?.line||[A.p,B.p]),{padding:[40,40],maxZoom:16});
 if(v==='save'&&B){if(g.save({n:B.n||B.h?.n||'مكان',p:B.p,to:B.h?.n||B.a,a:[B.n,sub(B)].filter(Boolean).join('، ')}))sheet();return}
 if(v==='book'&&A&&B){const a=A,b2=B;close();g.book(a,b2)}};
const key0=e=>{if(e.key==='Escape')canBk()?back():close()};
function close(){if(!el)return;document.removeEventListener('keydown',key0);M?.remove();M=null;el.remove();el=null;mk={};ln=null;names=null;rq++;g.closed?.()}
async function open(){if(el)return;K=g.at(g.here()||gv().c)||'النجف';if(!G().some(x=>x.n===K))K=G()[0].n;A=B=null;R=null;act='b';ed=pn='';ALL=ALL===true;
 el=document.createElement('div');el.id='tj';el.setAttribute('role','dialog');el.setAttribute('aria-label','تجوال');
 el.innerHTML=`<div class="tjh"><button type="button" class="ghost" id="tjbk" data-tj="bk" hidden>رجوع</button><label class="gvs"><b id="tjgn"></b><i>▾</i><select id="tjg" aria-label="المحافظة">${G().map(x=>`<option>${esc(x.n)}</option>`).join('')}</select></label><button type="button" class="tjk" data-tj="q">${ic('search')}<span>ابحث</span></button><button type="button" class="ghost" data-tj="x">خروج</button></div><div id="tjw"><div id="tjm"></div><button type="button" id="tjp" data-tj="sv" hidden>${ic('map-pin')}المحفوظة <b></b></button></div><div id="tjs"></div>
 <div id="tjq" hidden><div class="tjh"><h2 id="tjh2" hidden>المحفوظة</h2><input id="tji" maxlength="60" autocomplete="off" autocorrect="off" spellcheck="false" enterkeyhint="search" placeholder="مدينة، حي، أو قرية" aria-label="ابحث عن مكان"><button type="button" class="ghost" data-tj="qx">إغلاق</button></div><div id="tjl" aria-live="polite"></div></div>`;
 document.body.append(el);el.addEventListener('click',click);document.addEventListener('keydown',key0);const gn=()=>{$('tjgn').textContent=K};$('tjg').value=K;gn();$('tjg').onchange=e=>{setG(e.target.value);gn()};
 let tm=0;$('tji').oninput=e=>{qs=e.target.value;clearTimeout(tm);tm=setTimeout(list,120);if(ALL===1)ALL=false};
 const m0=g.here();M=L.map('tjm',{zoomControl:false,attributionControl:false}).setView(m0||gv().c,13);L.control.attribution({position:'topright',prefix:false}).addTo(M);
 const ra=L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:19,attribution:'© OpenStreetMap'}).addTo(M);
 g.map().then(m=>{if(!M)return;m.clearMap(M,ra);/* أسماء أحياء المحافظة من ملفها. القرى والمدن ترسمها الخارطة نفسها */names=m.areaNames(M,()=>{const z=M.getZoom();return z>=12&&z<15&&key()&&PL?.ready(key())?PL.list(key(),'h').map(d=>({n:d[0],p:[d[1],d[2]],w:2})):[]})}).catch(()=>{});
 M.on('click',e=>tap([e.latlng.lat,e.latlng.lng]));
 M.on('moveend',()=>{const c=M.getCenter(),n=g.at([c.lat,c.lng]);if(n&&n!==K&&G().some(x=>x.n===n)){setG(n,true);gn()}});
 if(m0)A=P(m0,'',{me:1});sheet();pins();await g.geo();if(!el)return;{const s=$('tjg');s.innerHTML=G().map(x=>`<option>${esc(x.n)}</option>`).join('');const h=g.here(),n=h&&g.at(h);if(n&&G().some(x=>x.n===n))K=n;s.value=K;gn()}load(key()).then(()=>names?.());
 if(!A){const p=await g.locate();if(el&&p&&!A){A=P(p,'',{me:1});if(!B)fly(p,13);pins();way()}}}
return{open,close,step:()=>canBk()?back():close(),on:()=>!!el}}
