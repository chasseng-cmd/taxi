from h import *
with P() as p:
    db=seed(wa='07801234567',rate={'wd':5000});db['team/u'+ph['d']]={'l':[],'p':{'x':10000}};h=H(p,db);c=h.page('c');c.wait_for_timeout(600);ck('الشريط يطلع',c.locator('#ban .bn').count()>=5,c.locator('#ban .bn').count());c.screenshot(path='/tmp/s1.png')
    ck('إعلان الرقم للبنات بس','رقم البنية غير مرئي' in c.inner_text('#ban'));m=h.page('m');ck('الإعلانات للكل','رقم البنية' in m.inner_text('#ban'))
    c.locator('[data-bn=o_sos]').evaluate('e=>e.click()');c.wait_for_timeout(300);ck('الطوارئ تنفتح','اتصل بالطوارئ' in c.inner_text('#v'));c.click('[data-a=back]');c.wait_for_timeout(300)
    for o in ['num','ad','win','pts','rew']:
        c.click('[data-nav=home]');c.wait_for_timeout(300);c.locator(f'[data-bn=o_{o}]').evaluate('e=>e.click()');c.wait_for_timeout(400);ck('ينفتح '+o,c.locator('[data-nav=home]').get_attribute('aria-current') is None,c.inner_text('#v')[:60])
    c.click('[data-nav=rew]');c.wait_for_timeout(500);c.screenshot(path='/tmp/s2.png',full_page=True);ck('أقسام مقفولة',c.locator('.lk').count()==4);c.click('[data-wantc="مكياج"]');c.wait_for_timeout(400);ck('أريدها',c.locator('.lk button').count()==3,toast(c));m.click('[data-nav=rew]');m.wait_for_timeout(300)
    if m.locator('[data-wantc="مكياج"]').count():m.click('[data-wantc="مكياج"]');m.wait_for_timeout(300)
    a=h.page('a');a.click('.mg [data-sec=promo]');a.wait_for_timeout(700);ck('العدد بالإدارة','شخص يريدها' in a.inner_text('#v'));a.screenshot(path='/tmp/s3.png',full_page=True);a.click('[data-oad=job]');a.wait_for_timeout(300);ck('طفى الإعلان',h.db(a,'config/main')['oad']['job'] is True)
    c.click('[data-nav=home]');c.wait_for_timeout(400);ck('اختفى عند الزبون','اشتغل ويانا' not in c.inner_text('#ban'))
    a.click('[data-nav=hub]');a.click('.mg [data-sec=net]');a.wait_for_timeout(300);a.click('[data-refsw]');a.wait_for_timeout(300);r=h.db(a,'config/main');ck('إطفاء ٥٠٠',r['rate']['ref']==0 and r['refV']==500);a.click('[data-refsw]');a.wait_for_timeout(300);ck('تشغيل ٥٠٠',h.db(a,'config/main')['rate']['ref']==500);a.fill('[data-rate=wf]','1');a.press('[data-rate=wf]','Tab');a.wait_for_timeout(300);a.screenshot(path='/tmp/s4.png',full_page=True)
    d=h.page('d');h.put(d,'users/u'+ph['d'],{'bal':10000});d.wait_for_timeout(300);d.click('[data-nav=rew]');d.wait_for_timeout(300);d.screenshot(path='/tmp/s5.png',full_page=True);d.locator('.of [data-pg=pts]').click();d.wait_for_timeout(300);d.click('[data-a=cash]');d.wait_for_timeout(200);ck('الخصم مكتوب','٨٠٠' in d.inner_text('#v'));d.fill('#ca','زين كاش: 07705550101');d.click('#cashf .main');d.wait_for_timeout(500);ck('ذكّر بالواتساب',d.locator('a[href*="wa.me"]').count()>0)
    a.click('[data-nav=hub]');a.locator('[data-sec=pcq]').last.click();a.wait_for_timeout(400);ck('حوله بعد الخصم','٨٬٠٠٠' in a.inner_text('#v'),a.inner_text('#v')[:300]);a.click('[data-cashok]');a.wait_for_timeout(700);ck('انخصمت النقاط',h.db(a,'users/u'+ph['d'])['bal']==0,toast(a))
    for g in(a,c,d,m):ck('العرض',wide(g)<=390,wide(g))
    end()
