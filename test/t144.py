from h import *
with P() as p:
    db=seed(plan=85,crOn=True);h=H(p,db)
    c=h.page('c');c.click('[data-nav=acc]');c.locator('[data-pg=apq]').click();c.wait_for_selector('.dqr');c.wait_for_timeout(400);ck('صفحة الزبون',wide(c)<=390);c.screenshot(path='/tmp/q1.png')
    L=c.locator('[data-copy]').get_attribute('data-copy');ck('بدون رقمها',ph['c'] not in L and 'r=u' in L or L.endswith('?r=u'+ph['c']),L)
    with c.expect_download() as d:c.click('[data-a=apqs]')
    d.value.save_as('/tmp/q3.png')
    h.fold=True;a=h.page('a');a.wait_for_timeout(400);ck('برا القوائم',a.locator('.mg:not(.fold)>.mrow[data-pg=apq]').is_visible() and a.locator('.mg:not(.fold)>.mrow[data-a=out]').is_visible() and a.locator('details [data-pg=apq],details [data-a=out]').count()==0);a.evaluate('scrollTo(0,1e6)');a.wait_for_timeout(200);a.screenshot(path='/tmp/ah.png');a.locator('[data-pg=apq]').first.evaluate('e=>e.click()');a.wait_for_selector('.dqr');a.wait_for_timeout(400);ck('عام للإدارة',a.locator('[data-copy]').get_attribute('data-copy')=='https://banat-taxi.pages.dev/');a.screenshot(path='/tmp/q2.png')
    end()
