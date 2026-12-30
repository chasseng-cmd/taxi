import re
src=open('t113.py').read().split('with P()')[0]
exec(src)
from playwright.sync_api import Browser
_o=Browser.new_context
def _n(self,**k):k['device_scale_factor']=2;return _o(self,**k)
Browser.new_context=_n
D='/home/claude/pdf/166/'
with P() as p:
    db=seed(plan=85,crOn=True)
    for k in('users/u','drivers/u'):db[k+ph['d']]['name']='أم علي'
    db['users/u'+ph['d']]['g']='f';db['drivers/u'+ph['d']].update(fem=True,photo='')
    h=H(p,db);c=h.page('c');c.wait_for_timeout(1500);b=c.locator('[data-want=f]');ck('زر السائقة',b.locator('image').count()==1);b.scroll_into_view_if_needed();b.click();c.wait_for_timeout(400);c.locator('.want,[data-want=f]').first.evaluate("e=>scrollTo(0,e.getBoundingClientRect().top+scrollY-300)");c.wait_for_timeout(300);c.screenshot(path=D+'5 اختيار السائقة.png')
    t=T(1,status='acc');t.update(cust='u'+ph['c'],custName='نور',custG='f',offer='u'+ph['d'],fare=3000,com=15,disc=0,want='f',drv={'name':'أم علي','car':'كورولا صفراء','plate':'نجف ١١١٢٢','fem':True,'photo':'','phone':'','carPic':''});h.put(c,'trips/TF',t);c.reload();c.wait_for_timeout(2500)
    print(c.inner_text('#v')[:300]);ck('بالرحلة',c.locator('.who image').count()>=1);c.evaluate("scrollTo(0,0)")
    c.locator('.who').first.evaluate("e=>scrollTo(0,Math.max(0,e.getBoundingClientRect().top+scrollY-260))");c.wait_for_timeout(300);c.screenshot(path=D+'6 السائقة بالرحلة.png')
with P() as p:
    db=seed(plan=85,crOn=True);h=H(p,db);c=h.page('c');c.wait_for_timeout(1500);ck('السيارات',c.locator('.kind image').count()==3 and c.locator('[data-want] image').count()==3,(c.locator('.kind image').count(),c.locator('[data-want] image').count()))
    c.locator('.kind').first.evaluate("e=>scrollTo(0,e.getBoundingClientRect().top+scrollY-90)");c.wait_for_timeout(400);c.screenshot(path=D+'5 اختيار السيارة والسائق.png')
    t=T(1,status='acc');t.update(cust='u'+ph['c'],custName='نور',custG='f',offer='u'+ph['d'],fare=3000,com=15,disc=0,want='m',drv={'name':'أبو علي','car':'كورولا صفراء','plate':'نجف ١١١٢٢','fem':False,'photo':'','phone':'07705550101','carPic':''});h.put(c,'trips/TF',t);c.reload();c.wait_for_timeout(2500)
    c.locator('.who').first.evaluate("e=>scrollTo(0,Math.max(0,e.getBoundingClientRect().top+scrollY-260))");c.wait_for_timeout(300);c.screenshot(path=D+'7 السائق بالرحلة.png')
end()
