import sys,re
from h import *
N=lambda k:'u'+ph[k]
src=open('t92.py').read().split("    T=lambda")[1].split("\n")[0];exec('T=lambda'+src)
with P() as p:
    db=seed(plan=85,cards=True,tcOn=False,ad=True,pin2=False,rate={'whN':10,'crG':5000,'wd':10000},payTo='')
    for k in 'cd':db['upin/'+N(k)]={'c':'2580','n':0,'g':'','by':'','at':TS(now()),'tr':''}
    db['users/'+N('c')].update(cb=20000,bal=12000);db['users/'+N('d')].update(bal=1000);db['drivers/'+N('d')].update(cr=8000)
    h=H(p,db);h.ask=True
    c=h.page('c');c.wait_for_timeout(900);v=c.inner_text('#v');ck('زر مطفي ما يطلع','اختار مكان الوصول' not in v and c.locator('[data-a=order]').count()==0,v[-400:]);c.screenshot(path='/tmp/x0.png',full_page=True)
    c.click('[data-nav=acc]');c.wait_for_timeout(500);ck('رصيدي ونقاطي',c.locator('.wcr .sq').count()==3 and c.locator('.wpt .sq').count()==3 and '١٢٬٠٠٠' in c.inner_text('.wpt') and '٢٠٬٠٠٠' in c.inner_text('.wcr'));c.screenshot(path='/tmp/x1.png')
    c.click('.wpt [data-pg=pts]');c.wait_for_timeout(500);v=c.inner_text('#v');ck('المقارنة','٩٬٦٠٠' in v and '١٢٬٠٠٠' in v,v[:400]);c.click('[data-a=cash]');c.wait_for_timeout(200);ck('كلها تنسحب',c.input_value('#cn')=='12000');c.fill('#ca','0770 123 4567');c.screenshot(path='/tmp/x2.png',full_page=True);c.click('#cashf .main');c.wait_for_timeout(600)
    a=h.page('a');a.click('[data-nav=hub]');a.wait_for_timeout(400);a.screenshot(path='/tmp/x3.png');a.locator('[data-sec=pcq]').first.click();a.wait_for_timeout(500);v=a.inner_text('#v');ck('الإدارة: نقاط لوحدها','٩٬٦٠٠' in v and '07701234567' in v and 'سحب الرصيد' not in v,v[:400]);a.screenshot(path='/tmp/x4.png');a.locator('[data-cashok]').first.click();a.wait_for_timeout(1500);d0=h.db(a);ck('انخصمت النقاط',d0['users/'+N('c')]['bal']==0 and d0['users/'+N('c')]['cb']==20000,(d0['users/'+N('c')]['bal'],toast(a)))
    # السايق
    d=h.page('d');d.wait_for_timeout(700);d.click('[data-nav=acc]');d.wait_for_timeout(500);d.screenshot(path='/tmp/x5.png');d.click('.wpt [data-pg=pts]');d.wait_for_timeout(500);v=d.inner_text('#v');ck('مفتاح النقاط',d.locator('[data-a=dpo][aria-checked=true]').count()==1,v[:500]);d.screenshot(path='/tmp/x6.png',full_page=True)
    d.click('[data-a=back]') if d.locator('[data-a=back]').count() else 0;d.click('[data-nav=acc]');d.click('.mny [data-pg=wal]');d.wait_for_timeout(500);ck('ماكو تحويل نقاط لرصيد','من نقاطي' not in d.inner_text('#v'))
    def ride(tid,**o):
        t=T(1,status='ride',paid='cash');t.update(cust=N('c'),custName='نور',custG='f',offer=N('d'),fare=3000,com=15,disc=0,**o);h.put(a,'trips/'+tid,t);d.wait_for_timeout(1200);d.click('[data-nav=home]') if d.locator('[data-nav=home]').is_visible() else 0;d.wait_for_timeout(300)
        B=d.locator('#v [data-step=done]:visible,[data-a=nvs]:visible')
        if not B.count():d.screenshot(path='/tmp/xx.png');print(d.inner_text('body')[:700])
        B.first.click(timeout=4000);d.wait_for_timeout(1200)
        x=h.db(d);return x['trips/'+tid],x['drivers/'+N('d')]['cr'],x['users/'+N('d')]['bal']
    t,cr,b=ride('R1');ck('النقاط سددت ٤٥٠',t['status']=='done' and t.get('dp')==450 and cr==8000 and b==550,(t['status'],t.get('dp'),cr,b,toast(d)))
    h.put(a,'trips/R1',{**t,'paid':'ok','status':'closed'})
    t,cr,b=ride('R2');ck('الثانية هم',t.get('dp')==450 and cr==8000 and b==100,(t.get('dp'),cr,b));h.put(a,'trips/R2',{**t,'paid':'ok','status':'closed'})
    t,cr,b=ride('R3');ck('خلصت: ١٠٠ نقاط و٣٥٠ رصيد',t.get('dp')==100 and cr==7650 and b==0,(t.get('dp'),cr,b));h.put(a,'trips/R3',{**t,'paid':'ok','status':'closed'})
    t,cr,b=ride('R4');ck('بدون نقاط ٤٥٠ رصيد',not t.get('dp') and cr==7200,(t.get('dp'),cr,b));h.put(a,'trips/R4',{**t,'paid':'ok','status':'closed'})
    d.click('[data-nav=acc]');d.click('.wpt [data-pg=log]');d.wait_for_timeout(500);ck('السجل','سددت نسبة' in d.inner_text('#v'),d.inner_text('#v')[:300]);d.screenshot(path='/tmp/x7.png')
    # زبون يحول لسايق
    d.click('[data-nav=acc]');d.click('.mny [data-pg=snd]');d.click('[data-pg=bar]');d.wait_for_timeout(1500);code=re.sub(r'\D','',d.locator('.dcv bdi').last.inner_text())
    c.click('[data-nav=home]');c.wait_for_timeout(300);c.click('[data-nav=acc]');c.click('.mny [data-pg=snd]');c.wait_for_timeout(300);c.locator('[data-tz="br:go|pay2"]').last.click();c.wait_for_timeout(600);c.fill('#brcn',code);c.click('#brc button');c.wait_for_timeout(900);ck('ماكو خلط نقاط',c.locator('.seg').count()==0 and c.locator('#brsv').count()==1,c.inner_text('#v')[:300]);c.fill('#brsv','2000');c.click('#brs .main');c.fill('#brpp','2580');c.screenshot(path='/tmp/x8.png');c.click('#brp .main');c.wait_for_timeout(1200)
    x=h.db(c);ck('وصلت للسايق بدون عمولة',x['users/'+N('c')]['cb']==18000 and x['drivers/'+N('d')]['cr']==9200,(x['users/'+N('c')]['cb'],x['drivers/'+N('d')]['cr'],toast(c)))
    # هدية نقاط لوحدها
    h.put(a,'users/'+N('c'),{'bal':1000});c.click('[data-nav=home]');c.wait_for_timeout(300);c.click('[data-nav=acc]');c.click('[data-tz="br:go|pay2p"]');c.wait_for_timeout(600);ck('عنوان النقاط','اهدي نقاط' in c.inner_text('#v'));c.fill('#brcn',code);c.click('#brc button');c.wait_for_timeout(900);c.fill('#brsv','500');c.click('#brs .main');c.fill('#brpp','2580');c.click('#brp .main');c.wait_for_timeout(1200);x=h.db(c);ck('نقاط بس',x['users/'+N('c')]['bal']==500 and x['users/'+N('d')]['bal']==500 and x['users/'+N('c')]['cb']==18000,toast(c))
    # الفحص
    a.click('[data-nav=hub]');a.wait_for_timeout(300);a.locator('[data-sec=secu]').first.click();a.wait_for_timeout(400);v=a.inner_text('#v');ck('إعدادات بدون مدة','بعد كم يوم' not in v and 'عمولة سحب الرصيد' in v);ck('العرض',wide(c)<=390 and wide(d)<=390 and wide(a)<=390);end()
