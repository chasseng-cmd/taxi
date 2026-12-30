from h import *
N=lambda k:'u'+ph[k]
with P() as p:
    db=seed(plan=85,ad=True,pin2=False,rate={'whN':10})
    db['drivers/'+N('d')].update(fem=True,name='أم زينب');db['users/'+N('d')].update(g='f',name='أم زينب');del db['drivers/'+N('d2')];db['users/'+N('d2')]['role']='c'
    h=H(p,db);h.ask=True;d=h.page('d');d.wait_for_timeout(900);d.click('[data-a=on]');d.wait_for_timeout(500);ck('لازم تختار أول','اختاري أول' in toast(d) and d.locator('[data-a=off]').count()==0,toast(d));d.screenshot(path='/tmp/y1.png')
    d.click('[data-a=fw1]');d.wait_for_timeout(300);ck('النساء بس',h.db(d,'drivers/'+N('d'))['fw'] is True and d.locator('[data-a=fw1][aria-pressed=true]').count()==1);d.click('[data-a=on]');d.wait_for_timeout(900);ck('اشتغلت',d.locator('[data-a=off]').count()==1,toast(d));d.screenshot(path='/tmp/y2.png')
    m=h.page('m');m.wait_for_timeout(900);ck('الرجل عنده خيارات',m.locator('[data-want]').count()==3 and 'منو يوصلك' in m.inner_text('#v'));m.select_option('[data-s=to]','حي السعد');m.wait_for_timeout(1000);m.click('[data-want=f]');m.wait_for_timeout(200);ck('تنويه','يقبلن طلبات الرجال' in m.inner_text('#v'));m.locator('.who3').scroll_into_view_if_needed();m.screenshot(path='/tmp/y3.png')
    PK=lambda:(m.click('#pks'),m.wait_for_timeout(700)) if m.locator('#pks:visible').count() else None
    m.click('[data-a=order]');m.wait_for_timeout(900);PK();m.wait_for_timeout(1500);ck('ما توصلها طلب رجل',not any(t['status']=='search' and t['offer']==N('d') for t in h.trips(m).values()) and d.locator('[data-a=accept]').count()==0,toast(m))
    d.click('[data-a=fw0]');d.wait_for_timeout(900);ck('قبلت الكل',h.db(d,'drivers/'+N('d'))['fw'] is False)
    if m.locator('[data-a=order]').count()==0:m.reload();m.wait_for_timeout(1500);m.select_option('[data-s=to]','حي السعد') if m.locator('[data-s=to]').count() else 0;m.wait_for_timeout(1000)
    if m.locator('[data-a=again]').count():m.click('[data-a=again]')
    else:m.click('[data-want=f]');m.click('[data-a=order]');m.wait_for_timeout(900);PK()
    d.wait_for_selector('[data-a=accept]',timeout=9000);ck('وصلها طلب الرجل',True);d.click('[data-a=accept]');d.wait_for_timeout(900);ck('انقبل',any(t['status']=='acc' for t in h.trips(d).values()))
    c=h.page('c');c.wait_for_timeout(600);ck('الزبونة نفس الخيارات',c.locator('[data-want]').count()==3 and 'منو يوصلج' in c.inner_text('#v'));ck('العرض',wide(m)<=390 and wide(d)<=390);end()
