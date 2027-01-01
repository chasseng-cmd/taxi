from h import *
# جدول الأسعار بالإعدادات: ينكتب من لوحة الإدارة، والطلب والحجز وتغيير الوجهة يمشون وياه
with P() as p:
    I=lambda k:'u'+ph[k];db=seed(plan=85);db['drivers/'+I('d')].update(cr=50000)
    db['users/'+I('d2')].update(name='أم علي',g='f');db['drivers/'+I('d2')].update(name='أم علي',fem=True,fw=False)
    h=H(p,db);fp=lambda g:(h.db(g,'config/main') or {}).get('fp')
    a=h.page('a');a.wait_for_timeout(2000);f=fp(a);ck('الجدول انكتب وحده',bool(f) and f['m'].get('n|n')==3000 and f['m'].get('n|المناذرة')==6000 and f['k']['e']==-500,str(f)[:300]);ck('الإعدادات بقت',h.db(a,'config/main')['rate']['com']==15 and h.db(a,'config/main')['payTo']=='wallet-admin')
    d=h.page('d');d.click('[data-a=on]');w(d,'متاح');c=h.page('m');c.wait_for_timeout(1500)
    def order(to,rt=False):
        c.select_option('[data-s=to]',to);c.wait_for_timeout(300);c.click(f'[data-a={"rt1" if rt else "rt0"}]');c.wait_for_timeout(300);c.click('[data-a=order]');c.wait_for_timeout(1500);l=[t for t in h.trips(c).values() if t['status']=='search'];return l[-1] if l else None
    def stop():
        c.click('[data-a=cancel]');c.wait_for_timeout(400)
        if c.locator('[data-can=oth]').count():c.locator('[data-can=oth]').click()
        c.wait_for_timeout(900)
    for to,rt,n in(('حي السعد',0,3000),('حي النداء',0,4000),('المناذرة',0,6000),('المناذرة',1,12000),('المشخاب',0,15000),('كربلاء',1,70000)):
        t=order(to,rt);ck(f'طلب {to}{" رايح راد" if rt else ""}',t and t['fare']==n,t['fare'] if t else toast(c));stop() if t else None;d.wait_for_timeout(300)
    # الأرخص من السعر ما يعبر، حتى لو انكتب مباشرة على قاعدة البيانات
    t=order('المناذرة')
    tid=[k for k,v in h.trips(c).items() if v['status']=='search'][-1]
    # تغيير الوجهة
    d.wait_for_selector('[data-a=accept]');d.click('[data-a=accept]');d.wait_for_timeout(600);c.click('[data-a=dch]');c.select_option('#dcs','المشخاب');c.wait_for_timeout(800);c.click('[data-a=dchok]');c.wait_for_timeout(900);d.click('#chv [data-a=chyes]');d.wait_for_timeout(700);c.wait_for_timeout(300);t=h.db(c,tid);ck('تغيرت الوجهة بسعرها',t['fare']==15000 and t['to']['n']=='المشخاب',str((t['fare'],toast(c))))
    d.click('[data-step=here]');d.wait_for_timeout(500);c.wait_for_timeout(300)
    if c.locator('.pinb b').count():d.fill('#pinv',c.inner_text('.pinb b'));d.click('#pinf .main')
    d.wait_for_timeout(1200);t=h.db(c,tid);ck('بدت وانخصمت النسبة كاملة',t['status']=='ride' and t.get('cp')==2250,str((t['status'],t.get('cp'),toast(d))));d.click('[data-step=done]');d.wait_for_timeout(900);ck('خلصت',h.db(c,tid)['status']=='done');cr=h.db(d,'drivers/'+I('d'))['cr'];ck('رصيد السائق',cr==50000-2250,cr)
    # المدير يغير سعر: الجدول يتغير والزبون يطلب بالجديد
    a.evaluate("document.querySelector('[data-nav=hub]').click()");a.wait_for_timeout(400);a.locator('.mg [data-sec=price]').first.click();a.wait_for_timeout(700)
    i=a.locator('input[data-rate=near]').first;i.fill('3500');i.dispatch_event('change');a.wait_for_timeout(900);f=fp(a);ck('السعر الجديد بالجدول',f['m']['n|n']==3500 and h.db(a,'config/main')['rate']['near']==3500,str(f['m'].get('n|n')))
    ck('العرض',wide(c)<=390)
    for z,n in((a,'a'),(c,'m'),(d,'d')):
        q=[x for x in z.evaluate('window.__deny||[]')];ck('ماكو رفض '+n,not q,q)
    # الحجز: كل سائق يشوف اللي يخصه
    g=h.page('c');e=h.page('d2');at=int(time.time()*1000)+6*3600000;mk=lambda i,want:h.put(g,'bk/'+i,{'cust':I('c'),'custName':'نور حسين','custG':'f','from':{'n':'حي الأمير','at':[32.03,44.36],'a':'','ap':False},'to':{'n':'المناذرة','at':None,'a':'','ap':True},'note':'','who':'حجز '+i,'fare':6000,'label':'','com':15,'kind':'s','want':want,'when':TS(at),'drv':'','dn':'','st':'new','by':'','dv':None,'sure':False,'nx':0,'at':TS(now())})
    mk('B1','f');mk('B2','');mk('B3','m');d.reload();d.wait_for_timeout(2500);e.reload();e.wait_for_timeout(2500);x,y=d.inner_text('#v'),e.inner_text('#v');ck('السائق ما يشوف حجز يريد سائقة','حجز B1' not in x and 'حجز B2' in x and 'حجز B3' in x,x[:400]);ck('السائقة تشوفه','حجز B1' in y and 'حجز B2' in y and 'حجز B3' not in y,y[:400])
end()
