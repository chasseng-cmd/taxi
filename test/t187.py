from h import *
with P() as p:
    db=seed(plan=85,crOn=True)
    for i in range(40):db['users/z%d'%i]={'name':'شخص %d'%i,'phone':'0772000%04d'%i,'role':'c','g':'m','bal':0}
    h=H(p,db);a=h.page('a');a.wait_for_timeout(2500);Y=lambda g:round(g.evaluate('scrollY'));sec=lambda:a.evaluate("document.querySelector('.asec')?.id||'hub'")
    a.evaluate("document.querySelectorAll('#v details').forEach(e=>e.open=true)");a.wait_for_timeout(300);b=a.locator('[data-sec=tree]').first;b.scroll_into_view_if_needed();a.wait_for_timeout(200);y=Y(a);b.click();a.wait_for_timeout(700);ck('الشجرة',sec()=='sec-tree' and Y(a)<5,(sec(),Y(a)))
    a.click('[data-sec=""]');a.wait_for_timeout(1200);ck('رجع لنفس المكان',sec()=='hub' and abs(Y(a)-y)<6 and y>50,(sec(),y,Y(a)))
    a.click('[data-nav=rep]');a.wait_for_timeout(700);a.click('[data-nav=car]');a.wait_for_timeout(700);a.click('[data-sec=""]');a.wait_for_timeout(700);ck('رجع للتقارير مو للرئيسية',sec()=='sec-rep',sec());a.click('[data-sec=""]');a.wait_for_timeout(700);ck('بعدها الرئيسية',sec()=='hub',sec());ck('ماكو رجوع بالرئيسية',a.locator('[data-sec=""]').count()==0)
    a.click('[data-nav=hub]');a.wait_for_timeout(300)
    a.evaluate("document.querySelector('[data-sec=reg]').click()");a.wait_for_timeout(1200);a.evaluate("scrollTo(0,1500)");a.wait_for_timeout(200);y=Y(a);a.evaluate("document.querySelector('[data-nav=bal]').click()");a.wait_for_timeout(700);a.click('[data-sec=""]');a.wait_for_timeout(1200);ck('المسجلين ونفس النزول',sec()=='sec-reg' and abs(Y(a)-y)<6,(sec(),y,Y(a)))
    c=h.page('c');c.wait_for_timeout(1500);T=lambda:c.inner_text('#v h2') if c.locator('#v h2').count() else ''
    H2=lambda:c.evaluate("document.querySelector('#v h2')?.innerText||''")
    c.click('[data-nav=acc]');c.wait_for_timeout(500);b=c.locator('[data-pg=ctips]');b.scroll_into_view_if_needed();c.wait_for_timeout(200);y=Y(c);b.click();c.wait_for_timeout(500);ck('تعليمات','تعليمات' in H2(),H2());c.click('[data-a=back]');c.wait_for_timeout(1200);ck('حسابي بنفس المكان',c.locator('[data-pg=ctips]').count()==1 and abs(Y(c)-y)<6,(y,Y(c)))
    c.evaluate("document.querySelector('[data-pg=wal]').click()");c.wait_for_timeout(600);w=H2();k=c.locator('[data-pg=snd],[data-pg=stm],[data-pg=mas]').first;k.click();c.wait_for_timeout(600);x=H2();c.click('[data-a=back]');c.wait_for_timeout(600);ck('رجع للمحفظة',H2()==w and x!=w,(w,x,H2()));c.click('[data-a=back]');c.wait_for_timeout(600);ck('بعدها حسابي',c.locator('[data-pg=ctips]').count()==1)
    c.click('[data-nav=home]');c.wait_for_timeout(500);ck('الرئيسية',c.evaluate("document.body.classList.contains('hom')"));c.click('[data-nav=rew]');c.wait_for_timeout(500);
    if c.locator('[data-a=back]').count():c.click('[data-a=back]');c.wait_for_timeout(500);ck('للرئيسية',c.evaluate("document.body.classList.contains('hom')"))
    c.evaluate("document.querySelector('[data-pg=notif],#supb')?.click()");c.wait_for_timeout(600);print(H2())
end()
