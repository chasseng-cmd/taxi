from h import *
# كتابة مكان السائق بالرحلة: كل ١٥ ثانية وهو يمشي، كل ٣٠ وهو واگف، وفوراً من تتغير الحالة. والمسافة والطلعة عن الطريق والوجهة ما تتأثر
import os
I=lambda k:'u'+ph[k];tx=lambda g:g.inner_text('#v')
GEO="""(()=>{const o=Date.now.bind(Date);let k=0,cbs=[];Date.now=()=>o()+k;window.__p=[32.0305,44.3655];const mk=(s,a)=>({coords:{latitude:__p[0],longitude:__p[1],accuracy:a||8,speed:s??null}});
Object.defineProperty(navigator,'geolocation',{value:{getCurrentPosition:f=>setTimeout(()=>f(mk(0)),5),watchPosition:f=>{cbs.push(f);return cbs.length},clearWatch:i=>{cbs[i-1]=null}}});
window.W=[];const tk=()=>{try{const d=JSON.parse(localStorage.db);for(const x in d)if(/^trips\\//.test(x)&&d[x].dloc){const s=JSON.stringify([d[x].dloc,d[x].dat]);if(window.__l!==s){window.__l=s;W.push([Date.now(),d[x].dloc,d[x].status])}}}catch(e){}};
/* طريق: [خطوات بالثانية، سرعة متر بالثانية شمال، شرق] */
window.run=async seg=>{for(const[n,vn,ve]of seg)for(let i=0;i<n;i++){k+=1000;__p=[__p[0]+vn/111200,__p[1]+ve/94300];const c=mk(Math.hypot(vn,ve));cbs.forEach(f=>f&&f(c));await new Promise(r=>setTimeout(r,6));tk()}return W.length};window.fw=m=>{k+=m}})()"""
with P() as p:
    db=seed(plan=85,crOn=True);A=[32.0305,44.3655];B=[32.0305+4500/111200,44.3655]
    db['drivers/'+I('d2')]['ok']=0
    db['trips/T1']={'status':'acc','created':TS(now()-300000),'fare':4000,'com':15,'comp':False,'cust':I('c'),'custName':'نور حسين','custG':'f','offer':I('d'),'tried':[],'msgs':[],'code':'1111','rate':0,'kind':'s','want':'x','label':'٤٫٥ كم','drv':{'name':'أبو علي','car':'','plate':'','phone':'','fem':False,'photo':'','payTo':''},'from':{'n':'حي الأمير','a':'','at':A},'to':{'n':'حي السعد','a':'','at':B},'dloc':None}
    h=H(p,db);h.still=True;h.x.add_init_script(GEO);h.x.route('**/route/v1/driving/**',lambda r:r.fulfill(content_type='application/json',headers={'access-control-allow-origin':'*'},body=json.dumps({'routes':[{'distance':4500,'duration':540,'geometry':{'type':'LineString','coordinates':[[A[1],A[0]+i*(B[0]-A[0])/20] for i in range(21)]}}]})))
    d=h.page('d');d.wait_for_timeout(1000)
    if d.locator('[data-a=on]').count():d.click('[data-a=on]')
    d.wait_for_timeout(900);NEWC=d.evaluate("fetch('app.js').then(r=>r.text()).then(t=>t.includes('gapB'))");W=lambda:d.evaluate('W.length')
    # ١ رحلة ١٥ دقيقة: ٣ دقايق للزبون، دقيقة وقفة، ١١ دقيقة بيها ٣ إشارات
    w0=W();d.evaluate("run([[120,7,0],[60,-14,0],[60,0,0]])");n1=W()-w0
    d.evaluate("run([[130,8,0],[40,0,0],[120,8,0],[60,0,0],[130,8,0],[40,0,0],[140,8,0]])");tot=W()-w0;print('كتابات ١٥ دقيقة:',tot,'| الجديد' if NEWC else '| القديم')
    if not NEWC:end();raise SystemExit
    ck('أقل من ٦٥ كتابة بـ١٥ دقيقة',tot<=65,tot);l=d.evaluate('W');g=[(b[0]-a[0])/1000 for a,b in zip(l[w0:],l[w0+1:])];ck('ما يتأخر أكثر من نص دقيقة',min(g)>=9 and max(g)<=33,(min(g),max(g)))
    # ٢ تغير الحالة: فوراً
    d.evaluate("run([[3,0,0]])");w0=W();h.put(d,'trips/T1',{'status':'here'});d.wait_for_timeout(700);d.evaluate("run([[1,0,0]])");ck('من تتغير الحالة ينكتب فوراً',W()>w0,(w0,W()))
    # ٣ العداد من كل موقع، مو من المكتوب
    d.evaluate("p=>{__p=p}",A);h.put(d,'trips/T1',{'status':'ride','sr':TS(now())});d.wait_for_timeout(900);c=h.page('c');c.wait_for_timeout(1200);d.evaluate("run([[1,0,0]])");m0=d.evaluate("JSON.parse(localStorage.odo).m")
    d.evaluate("run([[60,10,0],[30,0,14],[30,0,-14]])");m=d.evaluate("JSON.parse(localStorage.odo).m")-m0;ck('المسافة كاملة ويه اللفة القصيرة',1330<=m<=1460,m)
    # ٤ عند الزبون: السيارة تمشي ناعمة
    x=h.db(c,'trips/T1')['dloc'];
    for k in(1,2):h.put(c,'trips/T1',{'dloc':[x[0]+.0012*k,x[1],40],'dat':TS(now())});c.wait_for_timeout(5000 if k<2 else 300)
    q=[c.evaluate("(()=>{const r=document.querySelector('.tcar').getBoundingClientRect();return r.top+'|'+r.left})()") for _ in range(8) if not c.wait_for_timeout(500)];ck('السيارة تمشي ناعمة بين الموقعين',len(set(q))>=6,q)
    # ٥ طلع عن الطريق: الزبون ينذر بعد نقطتين متباعدات ٥ ثواني
    w0=W();t0=d.evaluate('Date.now()');d.evaluate("run([[1,0,0],[40,0,13]])");c.wait_for_timeout(500);a=[(x[0]-t0)/1000 for x in d.evaluate('W')[w0:]];print('أوقات',a);b=[y-x for x,y in zip(a,a[1:])];ck('نقطتين سريعات وقت الطلعة',any(y<8 for y in b),a);ck('إنذار الزبون طلع','الطريق المرسوم' in tx(c) or 'الاتجاه' in tx(c),tx(c)[:300])
    # ٦ الإنهاء: آخر مكان مكتوب قبلها
    d.evaluate("p=>{__p=p}",[B[0]-.0009,B[1]]);d.evaluate("run([[2,0,0],[9,9,0]])");d.click('[data-step=done]');d.wait_for_timeout(1500)
    if d.locator('#egb [data-a=egf]').count():d.click('#egb [data-a=egf]');d.wait_for_timeout(1500)
    t=h.db(d,'trips/T1');P1=d.evaluate('__p');ck('آخر مكان انكتب قبل الإنهاء',t['status'] in('done','closed') and abs(t['dloc'][0]-P1[0])<.0003,(t['status'],t['dloc'],P1));end()
