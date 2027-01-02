from h import *
import re
# «استعمال فايربيس» بالإدارة: للمدير بس، رقم تقديري من رحلات اليوم، وما يكتب شي
from datetime import datetime,timedelta
I=lambda k:'u'+ph[k];tx=lambda g:g.inner_text('#v');S='/tmp/p244_'
with P() as p:
    db=seed(plan=85,crOn=True);n0=now()
    def T(i,ago,mins,d='d',st='closed',**x):
        c=n0-ago*60000;db['trips/Z%d'%i]={'status':st,'created':TS(c),'fare':4000,'com':15,'comp':True,'cust':I('c'),'custName':'نور حسين','custG':'f','offer':I(d),'drv':{'name':'أبو علي','car':'','plate':'','phone':'','fem':False,'photo':''},'from':{'n':'حي الأمير','a':'','at':[32.0305,44.3655]},'to':{'n':'حي السعد','a':'','at':[32.04,44.35]},'dloc':[32.04,44.35,0],'dat':TS(c+mins*60000),'tried':[],'msgs':[],'code':'1','rate':0,'kind':'s','want':'x','label':'٣ كم','paid':'ok',**x}
    SF="(t=>{const p=Object.fromEntries(new Intl.DateTimeFormat('en-US',{timeZone:'America/Los_Angeles',hourCycle:'h23',hour:'numeric',minute:'numeric',second:'numeric'}).formatToParts(t).map(x=>[x.type,+x.value]));return (p.hour*3600+p.minute*60+p.second)/60})(Date.now())"
    h=H(p,db);h.x.add_init_script("(()=>{const o=Date.now.bind(Date),t=new Date(o());t.setUTCHours(16,0,0,0);const k=t.getTime()-o();Date.now=()=>o()+k;window.__k=k})()")
    a=h.page('a');a.wait_for_timeout(1200);k=a.evaluate('__k');n0=now()+k;db2={}
    db.clear()
    for i in range(12):T(i,30+i*25,15,'d' if i%3 else 'd2')
    T(50,3,0,'d',st='ride');T(51,60*30,15);T(52,20,0,st='cancel',drv=None)
    for q,v in db.items():h.put(a,q,v)
    h.put(a,'live/'+I('d2'),{'fem':False,'card':True,'lat':32.03,'lng':44.36,'at':TS(n0)});a.wait_for_timeout(600)
    b=a.evaluate("localStorage.db");go=lambda s:(a.evaluate("s=>{document.querySelector('#zz')?.remove();const b=document.createElement('button');b.id='zz';b.dataset.sec=s;document.querySelector('#v').append(b);b.click()}",s),a.wait_for_timeout(900))
    a.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)");ck('بالقائمة مرة وحدة',a.locator('.mrow[data-sec=fbu]').count()==1);a.locator('.mrow[data-sec=fbu]').click();a.wait_for_timeout(1000);X=tx(a);print(X)
    ck('العنوان والتقدير','استعمال فايربيس' in X and 'تقديري' in X);ck('يتصفر ١١ الصبح','١١:٠٠' in X,X[:400]);ck('سواق اثنين ورحلات ١٣',re.search(r'سواق اشتغلوا\s*٢',X) and re.search(r'رحلات\s*١٣',X),X)
    w=a.locator('.fbb i').first.evaluate("e=>parseInt(e.style.width)");ck('نسبة معقولة',3<=w<=12,w)
    e=a.locator('a.btn.gold').last;ck('زر الصفحة',e.get_attribute('href')=='https://console.firebase.google.com/project/taxi-banat-najaf/firestore/usage' and e.get_attribute('target')=='_blank')
    ck('ما كتب شي',a.evaluate("localStorage.db")==b);ck('عرض',wide(a)<=390);a.set_viewport_size({'width':390,'height':1060});a.wait_for_timeout(300);a.screenshot(path=S+'1.png');ck('سطر واحد لكل رقم',a.locator('.fbr').first.evaluate('e=>e.offsetHeight')<60)
    # يوم مزدحم
    for i in range(100,262):T(i,5+(i%450),22,'d')
    a.evaluate("v=>{const d=JSON.parse(localStorage.db);Object.assign(d,v);localStorage.db=JSON.stringify(d)}",{k:json.loads(json.dumps(v)) for k,v in db.items()} );a.evaluate("__k2=6e5;(()=>{const o=Date.now;Date.now=()=>o()+6e5})()");go('');go('fbu');X=tx(a);ck('ينبه من يقترب',a.locator('.fbm.hot').count()>=1 and 'قريب يخلص' in X,X);a.screenshot(path=S+'2.png')
    # المساعد ما يشوفها
    b2=h.db(a,'admins/'+I('a'));h.put(a,'helpers/'+I('m'),{'name':'مهند','p':{'sup':True,'drv':True,'rep':True,'car':True,'usr':True}});m=h.page('m');m.wait_for_timeout(1500);print(tx(m)[:200]);m.evaluate("()=>{const b=document.createElement('button');b.dataset.sec='fbu';document.querySelector('#v').append(b);b.click()}");m.wait_for_timeout(900);ck('المساعد ما يشوفها','استعمال فايربيس' not in tx(m) and 'المجاني لليوم' not in tx(m),tx(m)[:200]);end()
