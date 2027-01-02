import h as HM
from h import *
import re,math
# الرحلة المكتملة: المسافة، سلّمت واستلمت، التك بس للمكتملة ومكتوب منو، الأجرة على اللي انمشى وترجيع الفرق، الموقع الضعيف، مراجعة الإدارة، التك القديمة، وسجل الأخطاء
S='/tmp/p232_';I=lambda k:'u'+ph[k];NEW=sum(1 for _ in open(RULES))>950;FULL=sum(1 for _ in open(RULES))>1000
def hv(a,b):
    r=math.pi/180;x=(b[0]-a[0])*r;y=(b[1]-a[1])*r;q=math.sin(x/2)**2+math.cos(a[0]*r)*math.cos(b[0]*r)*math.sin(y/2)**2;return 12742*math.asin(math.sqrt(q))
HM.ROUTE=lambda a,b:hv((a[1],a[0]),(b[1],b[0]))*1250
def go(g,a):g.evaluate("a=>{document.querySelector('#zz')?.remove();const b=document.createElement('button');b.id='zz';Object.assign(b.dataset,a);document.querySelector('#v').append(b);b.click()}",a);g.wait_for_timeout(500)
def shot(g,n,full=False):
    g.evaluate("document.querySelector('#toast').hidden=true");g.evaluate("f=>{for(const q of['#nav'])if(document.querySelector(q))document.querySelector(q).style.display=f?'none':''}",full);g.wait_for_timeout(500);g.screenshot(path=S+n+'.png',full_page=full);g.evaluate("for(const q of['#nav'])if(document.querySelector(q))document.querySelector(q).style.display=''")
tx=lambda g:g.inner_text('#v')
def geo(la,lo,acc=10):h.x.set_geolocation({'latitude':la,'longitude':lo,'accuracy':acc})
BAD="window.confirm=t=>{window.__c=t;return true}"
CLK="(()=>{const o=Date.now.bind(Date);let k=0;window.__t=m=>{k+=m};Date.now=()=>o()+k})()"
P0=(32.0305,44.3655)
def drive(d,a,b,n=6):
    for i in range(1,n+1):d.evaluate('__t(40000)');geo(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n);d.wait_for_timeout(260)
def start(c,d,to='حي السعد',pay=None):
    # طلب وقبول ووصول وبداية، والسائق يتحرك فعلاً
    geo(*P0);c.wait_for_timeout(200);go(c,{'a':'gps'});c.wait_for_timeout(900)
    if c.locator('[data-a=cgx]').count():c.click('[data-a=cgx]')
    c.select_option('[data-s=to]',to);c.wait_for_timeout(900)
    go(c,{'pay':pay or 'c'});c.wait_for_timeout(300)
    c.click('[data-a=order]');geo(P0[0]+.006,P0[1]);d.wait_for_selector('[data-a=accept]');d.wait_for_timeout(300);d.click('[data-a=accept]');d.wait_for_timeout(900);k=[k for k,t in h.trips(c).items() if t['status']=='acc'][0].split('/')[1]
    drive(d,(P0[0]+.006,P0[1]),P0,3);
    try:d.wait_for_selector('[data-step=here]',timeout=6000)
    except Exception:print('DBG',tx(d)[:600],d.evaluate('localStorage.acp'));d.screenshot(path='/tmp/dbg.png');raise
    d.click('[data-step=here]');d.wait_for_timeout(700)
    if c.locator('#arv [data-a=ak]').count():c.click('#arv [data-a=ak]');c.wait_for_timeout(300)
    if d.locator('#pinv').count() and c.locator('.pinb b').count():d.fill('#pinv',re.sub(r'\D','',c.inner_text('.pinb b')));d.locator('#pinf button').first.click()
    else:d.locator('[data-step=ride]').first.click()
    d.wait_for_timeout(900);geo(P0[0]+1e-5,P0[1]);d.wait_for_timeout(500);t=h.db(c,'trips/'+k);ck('بدت الرحلة',t['status']=='ride',t['status']);return k,t
def fin(d):d.wait_for_selector('[data-step=done]');d.click('[data-step=done]');d.wait_for_timeout(1500);print('عداد',d.evaluate('localStorage.odo'),toast(d)[:80],d.locator('#egb').count())
def close(c,d):
    d.evaluate("document.querySelector('#brg button')?.click()");c.evaluate("document.querySelector('#mvb [data-a=mvy]')?.click()");c.wait_for_timeout(500);c.evaluate("document.querySelector('[data-a=close]')?.click()");c.wait_for_timeout(900);d.wait_for_timeout(300)
    if d.locator('[data-a=on]').count():d.click('[data-a=on]');d.wait_for_timeout(500)
with P() as p:
    db=seed(plan=85,tcOn=True,kmT={},rate={'whN':0,'loyN':5});A=I('a');db['drivers/'+I('d2')]['ok']=0;M=I('m')
    for k in'cd':db['users/'+I(k)].update(ref=M,refS='ok')
    db['users/'+I('c')].update(cb=30000,bal=0);db['users/'+M].update(bal=74,log=[{'k':now()-6e6,'n':37,'t':'رحلة من جماعتك، المستوى ١'},{'k':now()-5e6,'n':37,'t':'رحلة من جماعتك، المستوى ١'}])
    db['upin/'+I('c')]={'c':'2468','n':0,'g':'','by':'','at':TS(now()),'tr':''}
    # رحلة قديمة انطت تك والسيارة واگفة، وثانية مشت
    O=lambda i,l,**x:{'status':'closed','created':TS(now()-9e6-i*1000),'fare':5000,'com':15,'comp':True,'cust':I('c'),'custName':'نور حسين','custG':'f','offer':I('d'),'drv':{'name':'أبو علي','car':'','plate':'','phone':'','fem':False,'photo':''},'from':{'n':'حي الأمير','a':'','at':[32.0305,44.3655]},'to':{'n':'حي السعد','a':'','at':[32.0,44.33]},'dloc':l,'code':'1111','pay':'c','paid':'cash','label':'','kind':'s','msgs':[],'tried':[],'rate':0,**x}
    db['trips/o1']=O(1,[32.0306,44.3655,0]);db['trips/o2']=O(2,[32.0005,44.3301,0])
    h=H(p,db);h.still=True;h.keep=True
    a=h.page('a');a.evaluate(BAD);a.wait_for_timeout(1500);cf=h.db(a,'config/main');ck('تاريخ البداية ينكتب بس ويه القواعد الجديدة',bool(cf.get('okT'))==NEW,cf.get('okT'))
    d=h.page('d');d.evaluate(BAD);d.evaluate(CLK);d.click('[data-a=on]');w(d,'متاح');c=h.page('c');c.wait_for_timeout(900);c.evaluate(BAD)
    u=lambda k:h.db(c,'users/'+I(k));dr=lambda:h.db(c,'drivers/'+I('d'))
    if not FULL:
        # قواعد ٩١٩: الرحلة تخلص مثل قبل، والتك تنتظر وما تنطي لرحلة واگفة
        k,t=start(c,d);fin(d);q=h.db(c,'trips/'+k);ck('تنتهي بدون القواعد الجديدة',q['status']=='done',q['status']);ck('ماكو زر سلّمت',c.locator('[data-a=cgv]').count()==0);a.wait_for_timeout(900);ck('ماكو تك للواگفة',u('m')['bal']==74 and h.db(a,'trips/'+k)['comp']==False);go(a,{'sec':'wait'});a.wait_for_timeout(600);ck('تطلع للمراجعة','ما مشت مسافتها' in tx(a),tx(a)[:300])
        go(a,{'sec':'erl'});a.wait_for_timeout(900);ck('سجل الأخطاء يفتح','هذا الموبايل' in tx(a))
    else:
        # ١ رحلة كاملة نقد: سلّمت واستلمت
        k,t=start(c,d);B=tuple(t['to']['at']);F=t['fare'];print('المسافة',hv(P0,B),F,t['label']);r0=u('m')['bal'];cr0=dr()['cr']
        drive(d,P0,B);fin(d);q=h.db(c,'trips/'+k);ck('تنتهي بضغطة وحدة وأجرتها كاملة',q['status']=='done' and q['fare']==F and 'rw' not in q and q['gm']>q['rm']*.75,q);X=tx(c);ck('زر سلّمت الأجرة',c.locator('[data-a=cgv]').count()==1,X[:300]);shot(c,'c1');shot(d,'d1')
        a.wait_for_timeout(700);ck('قبل التأكيد: ماكو تك',u('m')['bal']==r0);d.locator(f'[data-paid="{k}"]').first.click();a.wait_for_timeout(900);ck('السائق وحده ما يكفي',u('m')['bal']==r0 and h.db(a,'trips/'+k)['comp']==False);go(a,{'sec':'wait'});a.wait_for_timeout(300)
        c.click('[data-a=cgv]');c.wait_for_timeout(600);ck('انكتبت سلّمت',h.db(c,'trips/'+k).get('cg')==True and '✓ سلّمت' in tx(c),tx(c)[:300]);shot(c,'c2');a.wait_for_timeout(1200);m=u('m');L=[x['t'] for x in m['log'][-2:]];print(L);s=int(F*.15*.05);ck('هسه نزلت التك مرتين وكل وحدة مكتوب منو',m['bal']==r0+2*s and h.db(a,'trips/'+k)['comp']==True and any('نور حسين كزبونة' in x for x in L) and any('أبو علي كسائق' in x for x in L),(m['bal'],r0,s,L));ck('النسبة على الأجرة',dr()['cr']==cr0,(cr0,dr()['cr']));ck('رحلات الاثنين',u('c').get('rn')==1 and u('d').get('rn')==1)
        close(c,d)
        # ٢ ما تحركت أبد
        r0=u('m')['bal'];k,t=start(c,d);fin(d);X=tx(d);ck('ما مشت: تطلع نافذة','السيارة بعدها ما مشت' in X and h.db(c,'trips/'+k)['status']=='ride',X[:500]);ck('ماكو وصلنا الوجهة',d.locator('[data-a=egf]').count()==0);shot(d,'egb0');d.click('[data-a=egn]');d.wait_for_timeout(300);ck('أكمل الرحلة',d.locator('#egb').count()==0 and d.locator('[data-step=done]').count()==1)
        fin(d);cr1=dr()['cr'];d.click('[data-a=ege]');d.wait_for_timeout(1500);q=h.db(c,'trips/'+k);ck('الأجرة صارت الفتحة',q['status']=='done' and q['fare']==1500 and q['f0']==F and q['rw']=='early',q);ck('النسبة نزلت وياها',dr()['cr']==cr1+int(F*.15)-225,(cr1,dr()['cr']));X=tx(c);ck('ما تحركت: الأجرة مسدودة لحد ما تجاوب','وصلتي للوجهة' in X and c.locator('[data-a=cgv],[data-tz="br:fare|"],[data-pv]').count()==0 and d.locator(f'[data-paid="{k}"]').count()==0 and 'ما تحركت' in tx(d),(X[:400],tx(d)[:500]));shot(c,'mv0');shot(d,'mv1');c.click('[data-a=mvn]');c.wait_for_timeout(700);ck('گالت ما صارت',h.db(c,'trips/'+k).get('mvd')==False and 'لا تدفعين شي' in tx(c) and d.locator(f'[data-paid="{k}"]').count()==0,tx(c)[:300]);shot(c,'mv2');c.click('[data-a=mvy]');c.wait_for_timeout(800);ck('صلحتها: صارت',h.db(c,'trips/'+k).get('mvd')==True and d.locator(f'[data-paid="{k}"]').count()>=1);X=tx(c);ck('الزبونة تشوف ليش','الأجرة نزلت' in X and '١٬٥٠٠' in X,X[:400]);shot(c,'c3')
        d.locator(f'[data-paid="{k}"]').first.click();c.click('[data-a=cgv]');a.wait_for_timeout(1200);ck('حتى لو أكدوا الاثنين: ماكو تك',u('m')['bal']==r0 and h.db(a,'trips/'+k)['comp']==False,u('m')['bal']);go(a,{'sec':'wait'});a.wait_for_timeout(700);X=tx(a);ck('تطلع للإدارة وبيها السبب','رحلات ما مشت مسافتها' in X and 'نزلت قبل الوجهة' in X and '✓ سلّم' in X,X[:700]);shot(a,'rv',True)
        cr=dr()['cr'];a.click(f'[data-cpb="{k}"]');a.wait_for_timeout(1500);q=h.db(a,'trips/'+k);ck('ترجيع النسبة',q.get('cpb')==True and q['comp']==True and dr()['cr']==cr+225 and u('m')['bal']==r0,(q.get('cpb'),q['comp'],dr()['cr'],cr));ck('طلعت من القائمة',a.locator(f'[data-cpb="{k}"]').count()==0)
        close(c,d)
        # ٣ نزلت بالنص، مدفوعة من المحفظة
        cb=u('c')['cb']+u('c').get('cd',0);cr0=dr()['cr'];k,t=start(c,d);z=u('c');h.put(c,'trips/'+k,{'wl':F,'pay':'w','paid':'ok','sr':TS(now()-600000)});h.put(c,'users/'+I('c'),{'cb':z['cb']-F});h.put(c,'drivers/'+I('d'),{'cr':cr0-int(F*.15)});d.wait_for_timeout(500);ck('رحلة قديمة مدفوعة من قبل',h.db(c,'trips/'+k).get('wl')==F);H=(P0[0]+(B[0]-P0[0])*.5,P0[1]+(B[1]-P0[1])*.5);drive(d,P0,H);fin(d);X=tx(d);ck('باقي على الوجهة','على الوجهة' in X and 'بدل' in X,X[:400]);shot(d,'egb1');d.click('[data-a=ege]');d.wait_for_timeout(1600);q=h.db(c,'trips/'+k);f=q['fare'];print('نص الطريق',q['gm'],q['rm'],f,F);ck('بين الفتحة والكاملة',1500<=f<F and q['status']=='done',q)
        x=u('c');ck('الفرق رجع لمحفظتها',x['cb']+x.get('cd',0)==cb-f and q['rf']==F-f and q['wl']==f,(x['cb'],cb,f,q.get('rf')));ck('السائق وصلته الأجرة الجديدة ناقص نسبتها',dr()['cr']==cr0+f-int(f*.15),(dr()['cr'],cr0,f));X=tx(c);ck('مكتوب رجعلك','رجعلك لمحفظتك' in X,X[:400]);shot(c,'c4');a.wait_for_timeout(900);ck('ماكو تك، وتنغلق بدون مراجعة',u('m')['bal']==r0 and h.db(a,'trips/'+k)['comp']==True);close(c,d)
        # ٤ موقع ضعيف
        k,t=start(c,d);geo(P0[0]+.002,P0[1],900);d.wait_for_timeout(600);fin(d);d.wait_for_selector('#egb',timeout=12000);X=tx(d);ck('موقع ضعيف: الأجرة ما تنقص','موقعك ضعيف' in X and d.locator('[data-a=ege]').count()==0,X[:400]);shot(d,'egb2');d.click('[data-a=egf]');d.wait_for_timeout(1500);q=h.db(c,'trips/'+k);ck('كاملة وتروح للمراجعة',q['status']=='done' and q['fare']==F and q['rw']=='gps',q);a.wait_for_timeout(500);go(a,{'sec':'wait'});a.wait_for_timeout(500);ck('السبب عند الإدارة','موقع السائق ضعيف' in tx(a));a.click(f'[data-rvk="{k}"]');a.wait_for_timeout(700);ck('النسبة تبقى وتنغلق',h.db(a,'trips/'+k)['comp']==True and u('m')['bal']==r0)
        # ٥ سدها بدون تأكيد: السؤال بالرئيسية
        close(c,d);k,t=start(c,d);drive(d,P0,B);fin(d);d.locator(f'[data-paid="{k}"]').first.click();close(c,d);c.wait_for_timeout(700);ck('سؤال بالرئيسية',c.locator(f'[data-cg="{k}"]').count()==1,tx(c)[:200]);shot(c,'cg');go(a,{'sec':'wait'});a.wait_for_timeout(300);c.click(f'[data-cg="{k}"]');c.wait_for_timeout(500);a.wait_for_timeout(1000);ck('أكدت بعدين ونزلت التك',h.db(c,'trips/'+k)['cg'] and u('m')['bal']==r0+2*s,(u('m')['bal'],r0));ck('السؤال اختفى',c.locator('.cgb').count()==0)
        go(c,{'nav':'past'});c.wait_for_timeout(300);go(c,{'a':'past'});c.wait_for_timeout(900);X=tx(c);ck('رحلاتي تگول ليش ما انحسبت','ما انحسبت' in X,X[:500]);shot(c,'past',True)
        # ٦ التك القديمة
        go(a,{'sec':'wait'});a.click('[data-a=og]');a.wait_for_timeout(1200);X=tx(a);ck('القديمة اللي ما تحركت بس',a.locator('[data-ogb]').count()==1 and a.locator('[data-ogb=o1]').count()==1 and 'مهند' in X,X[-600:]);shot(a,'og',True);b0=u('m')['bal'];a.click('[data-ogb=o1]');a.wait_for_timeout(1200);m=u('m');ck('انشالت وانكتبت',m['bal']==b0-74 and h.db(a,'trips/o1').get('tb')==True and 'رجوع تك' in m['log'][-1]['t'],(m['bal'],b0,m['log'][-1]))
        # ٧ سجل الأخطاء
        h.put(c,'drivers/'+I('d'),{'ok':-1});d.evaluate("window.__x=1");d.wait_for_timeout(500);h.put(c,'drivers/'+I('d'),{'ok':1});d.wait_for_timeout(600)
        go(d,{'paid':'zzz'});d.wait_for_timeout(2200);E=[v for kk,v in h.db(d).items() if kk.startswith('er/')];print(E);ck('الخطأ انكتب للإدارة',len(E)>=1 and all(not re.search(r'07\d{9}',str({**x,'u':'','k':0})) for x in E) and 'trips: paid' in E[0]['m'] and E[0]['s']=='الأجرة',E)
        go(a,{'sec':'erl'});a.wait_for_timeout(1200);X=tx(a);ck('سجل الأخطاء','سجل الأخطاء' in X and a.locator('.erl tbody tr').count()==len(E),X[:500]);shot(a,'erl',True);a.click('[data-a=ercp]');a.wait_for_timeout(400);z=a.evaluate('navigator.clipboard.readText()');print(z);ck('النسخ نص كامل','سجل أخطاء' in z and len(z.split('\n'))==len(E)+1);a.click('[data-a=erdl]');a.wait_for_timeout(1200);ck('انمسح',not any(kk.startswith('er/') for kk in h.db(a)))
        ck('العرض',all(wide(g)<=390 for g in(a,c,d)))
HM.end()
