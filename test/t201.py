from h import *
import re
# رقم المحفظة بأرقام 123، وكل رقم غيره بالعربي. الخانة تقبل النوعين
S='/tmp/p201_';I=lambda k:'u'+ph[k]
F="e=>getComputedStyle(e).fontFamily.includes('TKD')"
def wal(g):g.evaluate("document.querySelector('[data-nav=acc]').click()");g.wait_for_timeout(300);g.locator('#v [data-pg=wal]').first.click();g.wait_for_timeout(900)
def sndw(g):
    g.evaluate("document.querySelector('[data-nav=acc]').click()");g.wait_for_timeout(300);g.click('.wlc');g.wait_for_timeout(700);g.click('#v [data-pg=snd]');g.wait_for_timeout(300);g.click('[data-tz="br:num|"]');g.wait_for_timeout(600)
with P() as p:
    db=seed(plan=85,cards=True,tcOn=True,crOn=True,cbOn=True,wa='07800000000',pays=[{'n':'زين كاش','a':'07800000000'}]);db['users/'+I('c')].update(cb=20000)
    for k,n in(('c','12345678'),('d','90817263'),('m','55512340')):db['dc/'+n]={'u':I(k),'nm':'نور' if k=='c' else 'أبو علي' if k=='d' else 'مهند','r':'d' if k=='d' else 'c'}
    for k in('c','m','d'):db['upin/'+I(k)]={'c':'5678','n':0,'g':'','by':'','at':TS(1),'tr':''}
    db['agents/'+I('c')]={'nm':'وكيل','ph':ph['c'],'shop':'محل','on':True,'bal':50000,'lx':''}
    h=H(p,db)
    for k,n in(('c','12345678'),('d','90817263')):
        g=h.page(k);g.evaluate("navigator.clipboard.writeText=async t=>{window.__cp=t}");wal(g);b=g.locator('.wno bdi');ck(k+' المحفظة: الرقم',b.inner_text()==n,b.inner_text());ck(k+' إنگليزي',not b.evaluate(F))
        ck(k+' الرصيد بالعربي بصفحة المحفظة',bool(re.search('[٠-٩]',g.locator('#v .card .big').first.inner_text())) and not re.search('[0-9]',g.locator('#v .card .big').first.inner_text()) and '٠' not in g.inner_text('#v .wno'));g.locator(f'[data-copy="{n}"]').click();g.wait_for_timeout(300);ck(k+' النسخ',g.evaluate('window.__cp')==n and 'تم نسخ الرقم' in toast(g),toast(g))
        sndw(g);i=g.locator('#brcn');ck(k+' خانة التحويل إنگليزي',not i.evaluate(F));i.click();g.keyboard.insert_text('٥٥٥١');g.keyboard.type('2340');ck(k+' الخانة تقلب ١٢٣',i.input_value()=='55512340',i.input_value());g.evaluate('scrollTo(0,0)');g.wait_for_timeout(5200);ck(k+' الكتابة ما تنمسح',i.input_value()=='55512340',i.input_value());g.screenshot(path=S+k+'1.png')
        g.click('#brc .main');g.wait_for_timeout(1200);ck(k+' يلگى الشخص','مهند' in g.inner_text('#v'),g.inner_text('#v')[:150])
        wal(g);g.click('#v [data-pg=snd]');g.wait_for_timeout(300);g.locator('#v [data-pg=bar]').first.click();g.wait_for_timeout(1500);b=g.locator('.dcv bdi').last;ck(k+' الباركود',b.inner_text()==n[:4]+' '+n[4:] and not b.evaluate(F),b.inner_text());g.screenshot(path=S+k+'2.png');ck(k+' عرض',wide(g)<=390)
    c=h.page('c');c.evaluate("goPg=null;document.querySelector('[data-nav=acc]').click()");c.wait_for_timeout(300);q=c.locator('#v [data-pg=tag]');ck('زر الوكيل',q.count()>0)
    if q.count():q.first.click();c.wait_for_timeout(1200);c.click('[data-tz="agc|"].main');c.click('[data-tz="agk|p"]');c.wait_for_timeout(900);i=c.locator('#tznn');ck('خانة الوكيل',i.count()==1 and not i.evaluate(F));i.click();c.keyboard.insert_text('٩٠٨١٧٢٦');ck('الوكيل: تتحول',i.input_value()=='9081726',i.input_value());c.screenshot(path=S+'ag.png');c.keyboard.insert_text('٣');c.wait_for_timeout(1200);ck('الوكيل يلگى السائق','أبو علي' in c.inner_text('#v'),c.inner_text('#v')[:200])
    a=h.page('a');a.wait_for_timeout(500);a.locator('.tile[data-sec=bal]').evaluate('e=>e.click()');a.wait_for_timeout(700);i=a.locator('#bsq');ck('الإدارة: إنگليزي',not i.evaluate(F));i.click();a.keyboard.insert_text('١٢٣٤ ٥٦٧٨');ck('الإدارة: تتحول',i.input_value()=='1234 5678',i.input_value());a.screenshot(path=S+'a.png');a.click('#bsf .gold');a.wait_for_timeout(700);ck('الإدارة تلگى','نور' in a.inner_text('#beb'));ck('الإدارة: غيره عربي',a.locator('.tile,.big,h3').first.evaluate(F));end()
