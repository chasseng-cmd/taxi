from h import *
import time
N=lambda k:'u'+ph[k]
with P() as p:
    # إعداد محفوظ قديم ٢٥٠ لازم ما يأثر
    db=seed(plan=85,rate={'whN':1,'whV':250,'whK':100,'whR':0,'whG':0,'whM':50000,'com':15})
    for i in range(12):db['trips/w%d'%i]={'cust':N('c'),'custName':'x','offer':N('d'),'status':'closed','paid':'ok','created':TS(now()-i*9e6),'fare':3000,'com':15,'from':{'n':'حي السعد','at':[32.0,44.3]},'to':{'n':'حي الأمير','at':[32.0,44.3]},'drv':{'name':'d','plate':'1','car':'c','phone':''}}
    h=H(p,db);c=h.page('c');c.wait_for_timeout(500)
    c.evaluate("document.querySelector('#v').insertAdjacentHTML('beforeend','<button id=zz data-a=wheel></button>');document.querySelector('#zz').click()");c.wait_for_timeout(1200)
    t=c.inner_text('.whl');ck('الجوائز ١٠٠ ٢٠٠ ٣٠٠',all(x in t for x in('١٠٠','٢٠٠','٣٠٠')) and '٢٥٠' not in t and '٤٠٠' not in t,t);c.screenshot(path='/tmp/wh.png')
    c.click('[data-a=spin]');c.wait_for_timeout(5600);t=c.inner_text('#v');ck('ربح',any('ربحت '+x in t for x in('١٠٠','٢٠٠','٣٠٠')),t[:300])
    v=[k for k in('١٠٠','٢٠٠','٣٠٠') if 'ربحت '+k in t];n={'١٠٠':100,'٢٠٠':200,'٣٠٠':300}[v[0]]
    b=h.db(c,'users/'+N('c')).get('bal',0);c.click('[data-a=wclaim]');c.wait_for_timeout(700)
    a=h.page('a');a.wait_for_timeout(600);a.evaluate("u=>{document.querySelector('#v').insertAdjacentHTML('beforeend','<button id=zz data-whok=\"'+u+'\"></button>');document.querySelector('#zz').click()}",N('c'));a.wait_for_timeout(1200)
    ck('انضافت',h.db(a,'users/'+N('c')).get('bal',0)==b+n,(b,n,h.db(a,'users/'+N('c')).get('bal'),toast(a)))
    a.click('[data-nav=hub]');a.evaluate("document.querySelector('#v').insertAdjacentHTML('beforeend','<button id=z2 data-sec=prize></button>');document.querySelector('#z2').click()");a.wait_for_timeout(600);t=a.inner_text('#v');ck('خانة الإدارة','أصغر جائزة نقاط' in t,t[:200]);ck('العرض',wide(a)<=390)
    end()
