from h import *
# البحث: خارطة كبيرة ورادار يستمر، سيارات حقيقية، والزبون يوافق أو يطلب سائق ثاني
import h as HH
I=lambda k:'u'+ph[k];tx=lambda g:g.inner_text('#v');S='/tmp/p247_'
tr=lambda h,g:sorted([(k,v) for k,v in h.db(g).items() if k.startswith('trips/')],key=lambda z:z[1]['created']['__t'])
def order(c,to='حي السعد'):
    c.wait_for_timeout(600);c.select_option('[data-s=to]',to);c.wait_for_timeout(600);c.locator('[data-a=order]').evaluate('e=>e.click()');c.wait_for_timeout(900)
def on(g):
    for _ in range(5):
        if g.locator('[data-a=off]').count():return
        b=g.locator('[data-a=on]')
        if b.count():b.first.evaluate('e=>e.click()')
        g.wait_for_timeout(700)
with P() as p:
    db=seed(plan=85,crOn=True,cardcar=1)
    for k in('d','d2'):db['drivers/'+I(k)].update(cr=50000)
    db['config/main']['cls']={'x8':'v','x9':'e'}
    for i,(a,b,f) in enumerate(((32.036,44.360,0),(32.024,44.372,0))):db[f'live/x{8+i}']={'fem':False,'card':False,'lat':a,'lng':b,'at':TS(now()+600000)}
    h=H(p,db);h.x.add_init_script('window.__rt=1500;window.__cf=+(localStorage.__c||9000)')
    c=h.page('c');c.wait_for_timeout(1500);order(c)
    t=tr(h,c);ck('الطلب انفتح حتى بدون سائق',len(t)==1 and t[0][1]['offer']=='' and t[0][1]['status'] in('search','none'),(t and t[0][1]['status'],toast(c)))
    ck('رادار وخارطة كبيرة',c.locator('.rdr').count()==1 and c.evaluate("document.querySelector('#map').offsetHeight")>=480,c.evaluate("document.querySelector('#map').offsetHeight"));ck('يگول ندور',('ندور لك سائق' in tx(c)) and c.locator('[data-a=cancel]').is_visible(),tx(c)[:300]);c.screenshot(path=S+'1.png')
    c.wait_for_timeout(4000);t=tr(h,c);ck('السيارات الحقيقية بس على الخارطة',c.locator('.nbc').count()==2,c.locator('.nbc').count());c.screenshot(path=S+'1.png');ck('يستمر بالبحث',t[0][1]['status'] in('search','none') and c.locator('.rdr').count()==1)
    d=h.page('d');on(d);d.wait_for_selector('[data-a=accept]',timeout=15000);ck('أول ما يجي سائق يوصله',True);None
    d.click('[data-a=accept]');c.wait_for_selector('.cfb',timeout=8000);c.wait_for_timeout(500);X=tx(c);ck('يشوف السائق وسيارته','أبو علي' in X and 'كورولا صفراء' in X and '11122' in X and c.locator('[data-a=cfy]').is_visible() and c.locator('[data-a=cfn]').is_visible(),X);c.screenshot(path=S+'2.png');d.wait_for_timeout(300);ck('السائق ينتظر وما يشوف رقمها','لحظة قبل ما تتحرك' in tx(d) and not h.db(c,tr(h,c)[0][0]).get('custPhone'),tx(d)[:300]);d.screenshot(path=S+'3.png')
    d2=h.page('d2');on(d2);d2.wait_for_timeout(500)
    c.click('[data-a=cfn]');c.wait_for_timeout(1500);t=tr(h,c);ck('القديمة انلغت والجديدة للثاني',len(t)==2 and t[0][1]['status']=='cancel' and t[1][1]['status']=='search' and t[1][1]['offer']==I('d2') and I('d') in t[1][1]['tried'] and t[1][1]['fare']==t[0][1]['fare'],[(x[1]['status'],x[1]['offer'],x[1]['tried']) for x in t])
    d.wait_for_timeout(600);ck('الأول: سطر لطيف بدون لوم','ما ينحسب عليك شي' in tx(d),tx(d)[:300]);ck('ما وصله رقم',not t[0][1].get('custPhone'));d.screenshot(path=S+'4.png')
    d2.wait_for_selector('[data-a=accept]',timeout=8000);d2.click('[data-a=accept]');c.wait_for_selector('.cfb',timeout=8000);ck('باقيله تغييرين','تغييرين' in tx(c),tx(c)[-120:]);c.click('[data-a=cfy]');c.wait_for_timeout(1500);ck('وافق: شاشة الرحلة',c.locator('.cfb').count()==0 and 'أبو حسن' in tx(c),tx(c)[:200]);ck('السائق الثاني يتحرك',d2.locator('[data-step=here],[data-a=arman]').count()>=1 or 'روح' in tx(d2),tx(d2)[:200]);ck('رحلة وحدة شغالة',[x[1]['status'] for x in tr(h,c)]==['cancel','acc'],[x[1]['status'] for x in tr(h,c)])
    k=tr(h,c)[1][0];h.put(c,k,{'status':'cancel'});c.wait_for_timeout(800)
    # ما جاوب: تعتبر موافقة. واللي اعتذر ما يرجعله
    m=h.page('m');order(m);T=tr(h,m)[-1];A=d if T[1]['offer']==I('d') else d2;B=d2 if A is d else d;A.wait_for_selector('[data-a=reject]',timeout=8000);A.click('[data-a=reject]');B.wait_for_selector('[data-a=accept]',timeout=8000);B.click('[data-a=reject]');m.wait_for_timeout(5000);T=tr(h,m)[-1];ck('اللي اعتذر ما يرجعله والبحث يبقى',T[1]['status']=='none' and m.locator('.rdr').count()==1,(T[1]['status'],T[1]['tried']))
    m.click('[data-a=cancel]');m.wait_for_timeout(900);ck('الإلغاء يشتغل',tr(h,m)[-1][1]['status']=='cancel' and m.locator('.rdr').count()==0)
    order(m);T=tr(h,m)[-1];A=d if T[1]['offer']==I('d') else d2;A.wait_for_selector('[data-a=accept]',timeout=8000);A.click('[data-a=accept]');m.wait_for_selector('.cfb');m.wait_for_timeout(10500);ck('بدون جواب: موافقة',m.locator('.cfb').count()==0 and tr(h,m)[-1][1]['status']=='acc' and A.locator('.cfb').count()==0);ck('موافقة مخزونة',any(x.get('c')=='ok' for x in tr(h,m)[-1][1].get('sig',[])+tr(h,m)[-1][1].get('msgs',[])),tr(h,m)[-1][1]);m.reload();m.wait_for_timeout(4000);ck('يرجع يفتح: ما يسأله مرة ثانية',m.locator('.cfb').count()==0 and 'أبو' in tx(m),tx(m)[:200]);end()
