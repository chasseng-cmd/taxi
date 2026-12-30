from h import *
N=lambda k:'u'+ph[k]
with P() as p:
    db=seed(plan=85,tcOn=True);db['tc/22223333']={'ser':'M01-001','k':'g','st':'on','u':'','at':TS(now())};db['tcm/22223333']={'bal':6000,'lx':''};db['tcp/22223333']={'c':'5555','nm':'','ph':'','n':0,'g':'','by':'','at':TS(0)}
    h=H(p,db);d=h.page('d');d.click('[data-a=on]');d.wait_for_timeout(700)
    d.click('[data-nav=acc]');d.click('.mny [data-pg=snd]');d.click('[data-tz="br:go|pay2"]')
    d.wait_for_selector('#brn');d.fill('#brn1','2580');d.fill('#brn2','2580');d.fill('#brnp','secret1');d.click('#brn .main');d.wait_for_selector('#brcn');d.fill('#brcn','22223333');d.click('#brc button');d.wait_for_timeout(500);ck('بدون رحلة ما يدفع','ماكو أجرة' in toast(d) and h.db(d,'tcm/22223333')['bal']==6000,toast(d))
    a=h.page('a');a.click('[data-nav=car]');a.wait_for_timeout(600);ck('جدول',a.locator('table.cars tbody tr').count()==2);ck('زر اتصال',a.locator('.cib.cl').count()==2 and a.locator('.cib.cl').first.get_attribute('href').startswith('tel:'));a.screenshot(path='/tmp/v1.png');ck('العرض',wide(a)<=390,wide(a));end()
