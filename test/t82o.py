from h import *
with P() as p:
    db=seed();h=H(p,db);d=h.page('d');c=h.page('m');a=h.page('a');ck('بدون سلفة ولا وكيل',d.locator('[data-loan],[data-pg=dcard]').count()==0);c.click('[data-nav=acc]');c.wait_for_timeout(300);ck('ماكو زر وكيل',c.locator('.mg [data-pg=tag]').count()==0);c.click('[data-nav=home]')
    d.click('[data-a=on]');d.wait_for_timeout(400);c.select_option('[data-s=to]','المناذرة');c.wait_for_timeout(300);c.click('[data-a=order]');d.wait_for_selector('[data-a=accept]');d.click('[data-a=accept]');d.click('[data-step=here]');w(c,'رمز بدء');d.fill('#pinv',c.inner_text('.pinb b'));d.click('#pinf .main');d.click('[data-step=done]');d.wait_for_timeout(500);ck('الرحلة تكمل',h.db(d,'drivers/u'+ph['d'])['cr']==19100)
    for s in ['bal','tcd','secu','price','net','promo']:
        a.click('[data-nav=hub]');a.locator(f'.mg [data-sec={s}]').click();a.wait_for_timeout(400);ck('ينفتح '+s,len(a.inner_text('#v'))>40)
    end()
