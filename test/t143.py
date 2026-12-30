from h import *
with P() as p:
    db=seed(plan=85);h=H(p,db)
    g=h.x.new_page();g.route('**/firebase-app.js',lambda r:None);g.add_init_script("sessionStorage.u='u%s'"%ph['c'])
    g.goto('https://app.test/',wait_until='commit');g.wait_for_timeout(3000);ck('أول شي ينتظر','جاري الفتح' in g.inner_text('#bt'));g.wait_for_timeout(6500);ck('زر الإعادة','حاول مرة ثانية' in g.inner_text('#bt'),g.inner_text('#v'));g.screenshot(path='/tmp/bt.png');g.unroute('**/firebase-app.js');g.click('#bt button');g.wait_for_selector('#nav:not([hidden])',timeout=9000);ck('انفتح بعد الإعادة',g.locator('#bt').count()==0)
    c=h.page('c');c.wait_for_timeout(9000);ck('ما يطلع إذا انفتح عادي','حاول مرة ثانية' not in c.inner_text('body'))
    end()
