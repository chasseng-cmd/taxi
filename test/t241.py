from h import *
# الإدارة: «بيها سواق» لكل محافظة، وتأثيره على التجوال
S='/tmp/p241_'
with P() as p:
    db=seed(plan=85,crOn=True);db['config/main']['gvs']={'كربلاء':True};h=H(p,db);h.ask=True
    a=h.page('a');a.wait_for_timeout(2500);a.evaluate("()=>{const b=document.createElement('button');b.dataset.sec='gov';document.querySelector('#v').append(b);b.click()}");a.wait_for_timeout(700)
    ck('زر بيها سواق للمفتوحة بس',1<=a.locator('[data-gvd]').count()<=3 and a.get_attribute('[data-gvd="كربلاء"]','aria-checked')=='false' and a.locator('[data-gvd="النجف"],[data-gvd="ديالى"]').count()==0,a.locator('[data-gvd]').count());a.locator('[data-gvd="كربلاء"]').scroll_into_view_if_needed();a.screenshot(path=S+'gov.png')
    def soon():
        c=h.page('c');c.wait_for_timeout(1200);c.click('#tjbt');c.wait_for_selector('#tj');c.wait_for_timeout(1000)
        c.click('[data-tj=a]');c.select_option('#tjg','كربلاء');c.wait_for_timeout(700);c.mouse.click(120,240);c.wait_for_timeout(700);c.mouse.click(220,320);c.wait_for_timeout(1200);t=c.inner_text('#tjs');n=c.locator('[data-tj=book]').count();c.close();global LT;LT=t;return'الخدمة هنا قريباً' in t,n
    ck('قبل: الخدمة قريباً وبدون حجز',soon()==(True,0));a.click('[data-gvd="كربلاء"]');a.wait_for_timeout(700);ck('انحفظ',h.db(a)['config/main'].get('gvd')=={'كربلاء':True},h.db(a)['config/main'].get('gvd'));ck('بعد: بدون قريباً وبيها حجز',soon()==(False,1),LT)
    # طلب يوصل للسائق والتجوال مفتوح: ينسد وحده
    h.ask=False;d=h.page('d');c=h.page('c');d.wait_for_timeout(600);d.click('[data-a=on]');w(d,'متاح');d.click('#tjbt');d.wait_for_selector('#tj');c.wait_for_timeout(1200)
    c.select_option('[data-s=to]','حي السعد');c.wait_for_timeout(900);c.click('[data-a=order]');d.wait_for_selector('[data-a=accept]',timeout=9000);ck('الطلب يسد التجوال',d.locator('#tj').count()==0)
    end()
