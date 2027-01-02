from h import *
N=lambda k:'u'+ph[k]
with P() as p:
    db=seed(plan=85,tcOn=True)
    for i,k in(('22223333','c'),('44445555','d')):db['tc/'+i]={'ser':'M01-00'+i[0],'k':'g','st':'on','u':N(k),'np':False,'d':k=='d','dn':'x','at':TS(now())};db['tcm/'+i]={'bal':0,'lx':''};db['tcp/'+i]={'c':'5555','nm':'','ph':'','n':0,'g':'','by':'','at':TS(0)}
    h=H(p,db)
    for k,i in(('c','2222 3333'),('d','4444 5555'),('m','')):
        c=h.page(k);c.click('[data-nav=acc]');c.click('.wlc');c.wait_for_timeout(900);b=c.locator('.wlx .sq',has_text='باركود الكارت') if i else c.locator('.kno');ck(k+' بالمحفظة',b.count()==1 and (i in c.inner_text('.kcd') if i else 'ما مثبت' in b.inner_text()),b.inner_text())
        if i:
            b.evaluate("e=>scrollTo(0,e.getBoundingClientRect().top+scrollY-560)");c.wait_for_timeout(200);c.screenshot(path='/tmp/wc1%s.png'%k)
            b.click();c.wait_for_selector('.dqr');c.wait_for_timeout(300);t=c.inner_text('#v');ck('رقم وباركود',i in t and wide(c)<=390,t);c.screenshot(path='/tmp/wc2.png');c.click('[data-a=back]');c.wait_for_timeout(300);ck('رجوع للمحفظة',c.locator('.wlx .sq',has_text='باركود الكارت').count()==1)
        else:b.click();c.wait_for_timeout(300);ck('يفتح صفحته',  c.inner_text('#v h2')=='كارت مشوار دائم')
    for k in('c','d'):
        c=h.page(k);c.click('[data-nav=acc]');b=c.locator('.mg [data-tz="br:go|pcr"]');ck('السطر بحسابي '+k,b.count()==1);b.evaluate("e=>scrollTo(0,e.getBoundingClientRect().top+scrollY-400)");c.wait_for_timeout(200);c.screenshot(path='/tmp/wc3.png')
    end()
