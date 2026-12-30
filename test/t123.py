from h import *
N=lambda k:'u'+ph[k]
with P() as p:
    db=seed(plan=85,tcOn=True);db['users/'+N('c')]['cb']=20000
    for i,k,r,n in(('48217730','m','c','مهند'),('57331120','d','d','أبو علي'),('69124456','c','c','نور')):db['dc/'+i]={'u':N(k),'nm':n,'r':r};db['users/'+N(k)]['wn']=i
    h=H(p,db);c=h.page('c');c.click('[data-nav=acc]');c.locator('.mny [data-pg=wal]').click();c.wait_for_selector('#brwn');c.locator('#brwn').evaluate("e=>scrollTo(0,e.getBoundingClientRect().top+scrollY-260)");c.wait_for_timeout(300);c.fill('#brwn','48217730');c.screenshot(path='/tmp/tr1.png');c.click('#brw .main');c.wait_for_timeout(700)
    if c.locator('#brn1').count():c.fill('#brn1','7391');c.fill('#brn2','7391');c.fill('#brnp','secret1');c.click('#brn .main');c.wait_for_timeout(800);ck('يطلب رقم سري أول مرة',True);c.click('[data-nav=acc]');c.locator('.mny [data-pg=wal]').click();c.fill('#brwn','48217730');c.click('#brw .main')
    c.wait_for_selector('#brsv');ck('الاسم','مهند' in c.inner_text('#v'));c.wait_for_timeout(4600);c.fill('#brsv','10000');c.screenshot(path='/tmp/tr2.png');c.click('#brs .main');c.wait_for_selector('#brpp');c.screenshot(path='/tmp/tr3.png');c.fill('#brpp','7391');c.click('#brp .main');c.wait_for_timeout(900);c.screenshot(path='/tmp/tr4.png')
    ck('تحول',h.db(c,'users/'+N('c'))['cb']==10000 and h.db(c,'users/'+N('m')).get('cb')==10000,toast(c))
    c.click('[data-nav=acc]');c.locator('.mny [data-pg=wal]').click();r0=h.db(c,'drivers/'+N('d'))['cr'];c.fill('#brwn','57331120');c.click('#brw .main');c.wait_for_selector('#brsv');c.fill('#brsv','2000');c.click('#brs .main');c.fill('#brpp','7391');c.click('#brp .main');c.wait_for_timeout(900);ck('زبون لسائق',h.db(c,'drivers/'+N('d'))['cr']==r0+2000,toast(c))
    d=h.page('d');d.click('[data-nav=acc]');d.locator('.mny [data-pg=wal]').click();d.wait_for_selector('#brwn');ck('السائق هم',True);d.fill('#brwn','69124456');d.click('#brw .main');d.wait_for_timeout(700)
    if d.locator('#brn1').count():d.fill('#brn1','7391');d.fill('#brn2','7391');d.fill('#brnp','secret1');d.click('#brn .main');d.wait_for_timeout(800);d.click('[data-nav=acc]');d.locator('.mny [data-pg=wal]').click();d.fill('#brwn','69124456');d.click('#brw .main')
    d.wait_for_selector('#brsv');d.fill('#brsv','3000');d.click('#brs .main');d.fill('#brpp','7391');d.click('#brp .main');d.wait_for_timeout(900);ck('سائق لزبون',h.db(d,'users/'+N('c'))['cb']==11000,toast(d));end()
