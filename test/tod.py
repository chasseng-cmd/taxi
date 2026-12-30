from h import *
with P() as p:
    db=seed(plan=85,tcOn=True,cards=True);H.ask=True;H.keep=True;h=H(p,db);d=h.page('d');c=h.page('c');d.click('[data-a=on]');d.wait_for_timeout(900)
    ck('قبل الاختيار ماكو زر ثابت',c.locator('.ordm').count()==0);c.select_option('[data-s=to]','حي السعد');c.wait_for_timeout(1300);c.evaluate('scrollTo(0,0)');b=c.locator('.ordm').bounding_box();ck('الزر ظاهر بدون نزول',b and b['y']+b['height']<770,b);ck('السعر عليه','٣٬٠٠٠' in c.inner_text('.ordm'))
    c.click('[data-kind=v]') if c.locator('[data-kind=v]').count() else c.locator('.kind').last.click();c.wait_for_timeout(300);ck('السعر يتحدث','٤٬٠٠٠' in c.inner_text('.ordm'),c.inner_text('.ordm'));c.locator('.kind').nth(1).click();c.wait_for_timeout(300)
    c.fill('#note','يم جامع');c.locator('#note').blur();c.wait_for_timeout(300);c.click('.ordm');c.wait_for_timeout(1800);ck('ماكو دبوس ولا قائمة',c.locator('#pk:not([hidden])').count()+c.locator('#pkl').count()==0);T=[v for v in h.trips(c).values()];ck('انطلب بضغطة',len(T)==1 and T[0]['to']['n']=='حي السعد' and T[0]['status']=='search',T);c.screenshot(path='/tmp/wm/o3.png')
    if not d.locator('[data-a=accept]').count():d.wait_for_selector('[data-a=accept]',timeout=9000)
    t=d.inner_text('#v');ck('السايق يشوف الحي والتك','حي السعد' in t and 'يم جامع' in t and 'المكان تقريبي' not in t,t[:200]);d.click('[data-a=accept]');d.wait_for_timeout(1300);ck('الزبون ما ينسأل',not c.locator('[data-a=apx]').is_visible() and 'وين بالضبط' not in c.inner_text('#v'));c.click('.tmo summary');ck('اختياري جوه',c.locator('[data-a=apx]').is_visible());end()
