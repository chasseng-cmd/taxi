from h import *
with P() as p:
    db=seed(plan=85);h=H(p,db);c=h.page('c')
    g=h.x.new_page();g.goto('https://app.test/');g.wait_for_selector('#pass');v=g.inner_text('#v');ck('الدخول كلمة المرور','كلمة المرور' in v and 'السري' not in v,v[-300:]);g.screenshot(path='/tmp/p0.png',full_page=True);g.close()
    c.click('[data-nav=acc]');c.wait_for_timeout(300);c.click('[data-pg=pw]');c.wait_for_timeout(300);v=c.inner_text('#v');ck('صفحة التغيير','كلمة المرور الحالية' in v and 'السري' not in v,v);c.screenshot(path='/tmp/p1.png')
    c.click('[data-a=fgt]');c.wait_for_timeout(500);v=c.inner_text('#v');ck('ناسيها','نسيت كلمة المرور؟' in v and 'مراسلة الدعم' in v,v);c.screenshot(path='/tmp/p2.png')
    c.click('[data-nav=acc]');c.wait_for_timeout(200)
    c.evaluate("()=>{const b=document.createElement('button');b.dataset.tz='br:go|upn';document.querySelector('#v').append(b);b.click()}");c.wait_for_timeout(600);v=c.inner_text('#v');ck('رقم الدفع','للدفع والتحويل من رصيدك' in v and 'كلمة المرور اللي تدخل بيها' in v,v[:400]);c.screenshot(path='/tmp/p3.png',full_page=True)
    c.locator('[data-a=fgt]').click();c.wait_for_timeout(500);ck('ناسيها من الدفع','نسيت كلمة المرور؟' in c.inner_text('#v'))
    a=h.page('a');ck('المدير',a.locator('#v').count()==1);end()
