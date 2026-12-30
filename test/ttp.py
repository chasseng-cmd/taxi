from h import *
from playwright.sync_api import Browser
_o=Browser.new_context
def _n(self,**k):
    k['device_scale_factor']=2;return _o(self,**k)
Browser.new_context=_n
import urllib.parse as U
with P() as p:
    db=seed(plan=85,tcOn=True,cards=True,wa='07800000000',pays=[{'n':'ماستر','a':'wallet-admin'},{'n':'زين كاش','a':'07800000000'},{'n':'نقداً للإدارة','a':''}])
    H.keep=True;h=H(p,db);c=h.page('c');d=h.page('d');a=h.page('a');Nn=lambda k:'u'+ph[k];print([k for k in db if k.startswith('conf')],{k:v for k,v in db.items() if k.startswith('conf')and 0})
    def ask(g,n):
        g.evaluate("window.open=()=>null");g.click('[data-nav=acc]');g.wait_for_timeout(300);g.locator('#v [data-pg=wal]').first.click();g.wait_for_timeout(300);print(g.locator('[data-pg=top],[data-tpc]').evaluate_all('e=>e.map(x=>x.outerHTML.slice(0,90))'));g.locator('#v [data-tpc=m],#v [data-tpc],#v [data-pg=top]').first.click();g.wait_for_timeout(300);g.fill('#crn',str(n));g.locator('[data-tpm]').first.click();g.wait_for_timeout(200);g.evaluate("document.getElementById('toast').style.display='none'")
    ask(c,10000);c.screenshot(path='/tmp/wm/t1.png',full_page=True);print(c.evaluate("[...document.querySelectorAll('#v input')].map(e=>e.id)"));c.click('[data-tops]');c.wait_for_timeout(700);t=c.inner_text('#v');ck('وصل الطلب','وصل طلبك للإدارة' in t and 'رقم الطلب' in t,t[:200]);c.evaluate('scrollTo(0,0)');c.screenshot(path='/tmp/wm/t2.png')
    w=c.locator('#v a[href*="wa.me"]');ck('زر واتساب',w.count()==1);m=U.unquote(w.get_attribute('href')) if w.count() else '';print(m);ck('التفاصيل بالرسالة','نور' in m and ph['c'] in m and '#top='+Nn('c') in m)
    ask(d,5000);d.click('[data-tops]');d.wait_for_timeout(700)
    # الرابط: غير الإدارة ما تشوف شي
    d.goto(d.url.split('#')[0]+'#top='+Nn('c'));d.reload();d.wait_for_timeout(1500);ck('الرابط عند السايق ما يفتح شي',d.locator('[data-crok]').count()==0)
    a.goto(a.url.split('#')[0]+'#top='+Nn('c'));a.reload();a.wait_for_timeout(2500);ck('الرابط يفتح الطلب',a.locator('.crh').count()==1 and 'نور' in a.inner_text('.crh'),a.inner_text('#v')[:200]);ck('ما انضاف بالرابط',(h.db(a,'users/'+Nn('c')).get('cb') or 0)==0)
    a.evaluate("document.getElementById('toast').style.display='none';scrollTo(0,0)");a.screenshot(path='/tmp/wm/t3.png');a.locator('.crh [data-oth]').click();a.wait_for_timeout(300);a.fill('#othn','9000');a.screenshot(path='/tmp/wm/t4.png');a.click('.othf button');a.wait_for_timeout(1500);u=h.db(a,'users/'+Nn('c'));ck('انضاف ٩ آلاف',u.get('cb')==9000,u.get('cb'))
    c.wait_for_timeout(500);x=h.db(c,'support/'+Nn('c'))['msgs'][-1]['t'];print(x);ck('وصل الزبون','هذا المبلغ اللي وصلنا' in x);z=a.locator('#v a[href*="wa.me"]').first;print(U.unquote(z.get_attribute('href')));a.evaluate("scrollTo(0,0)");a.wait_for_timeout(200);a.screenshot(path='/tmp/wm/t7.png');a.click('[data-a=cdx]')
    a.wait_for_timeout(300);b0=h.db(a,'drivers/'+Nn('d')).get('cr') or 0;a.evaluate("id=>{const b=document.querySelector('[data-crok]');b.click();b.click()}",0);a.wait_for_timeout(1800);ck('السايق مرة وحدة',h.db(a,'drivers/'+Nn('d'))['cr']-b0==5000,h.db(a,'drivers/'+Nn('d'))['cr'])
    L=[v for k,v in h.all(a).items() if k.startswith('ledger/')] if hasattr(h,'all') else [];print(L)
    t=a.inner_text('#tpa');ck('الجدول','المبالغ المستلمة' in t and '14,000' in t.replace('٬',',').translate(str.maketrans('٠١٢٣٤٥٦٧٨٩','0123456789')),t);a.evaluate("document.getElementById('tpa').scrollIntoView({block:'start'});scrollBy(0,-20)");a.evaluate("document.getElementById('toast').style.display='none'");a.screenshot(path='/tmp/wm/t5.png');a.locator('#tpa').screenshot(path='/tmp/wm/t6.png')
    a.click('[data-pdf=tpa]');a.wait_for_selector('[data-a=shtpa]',timeout=20000);import base64;b=a.evaluate("fetch(document.querySelector('#tpa a[download]').href).then(r=>r.arrayBuffer()).then(b=>btoa(String.fromCharCode(...new Uint8Array(b))))");open('/tmp/wm/tps.pdf','wb').write(base64.b64decode(b));ck('PDF',len(b)>2000)
    a.click('[data-tpk=p]');a.wait_for_timeout(500);ck('الشهر الفايت فارغ','ماكو مبالغ' in a.inner_text('#tpa'));ck('عرض',wide(a)<=390 and wide(c)<=390);end()
