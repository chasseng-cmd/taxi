from h import *
N=lambda k:'u'+ph[k]
src=open('t92.py').read().split("    T=lambda")[1].split("\n")[0]
exec('T=lambda'+src)
with P() as p:
    db=seed(plan=85,tcOn=True,cards=True,ad=True,rate={'whN':10});db['trips/T1']=T(1,status='done')
    h=H(p,db);h.ask=True;d=h.page('d');d.wait_for_timeout(1500);v=d.inner_text('#v')
    n=d.locator('.sqg .sq').count();ck('ست مربعات',n==6,n);ck('بدون جرب الصوت','جرب صوت' not in v)
    y=d.evaluate("document.querySelector('#feeb').getBoundingClientRect().top");ck('ينزل للأجرة وحده',0<=y<600,y);d.screenshot(path='/tmp/g0.png');d.screenshot(path='/tmp/g1.png',full_page=True)
    d.click('[data-nc="T1|m"]');d.wait_for_timeout(200);ck('تحويل','زين كاش' in d.inner_text('.sqp') and d.locator('[data-paid=T1]').get_attribute('data-by')=='m');d.click('[data-nc="T1|h"]');d.wait_for_timeout(200);ck('حك','كارت ورقي' in d.inner_text('.sqp'));d.click('[data-nc="T1|c"]');d.wait_for_timeout(200)
    d.locator('.sq',has_text='يمسحه').click();d.wait_for_timeout(1200);ck('باركود',d.locator('.dqr').count()==1);d.click('[data-nav=home]');d.wait_for_timeout(300)
    d.locator('.sq',has_text='رقم سري').click();d.wait_for_timeout(500);ck('رقم سري',d.locator('#brdp').count()==1);d.click('[data-nav=home]');d.wait_for_timeout(300)
    d.locator('.sq',has_text='كارت مشوار دائم').click();d.wait_for_timeout(500);ck('مشوار','كارت مشوار' in d.inner_text('#v'));d.click('[data-nav=home]');d.wait_for_timeout(300)
    d.click('[data-paid=T1]');d.wait_for_timeout(500);ck('راحت',d.locator('.sqg').count()==0)
    h.put(d,'drivers/'+N('d'),{'cr':24000});d.wait_for_timeout(600);ck('زاد',"+٤٬٠٠٠" in d.inner_text('.balt'),d.inner_text('.balt'));d.screenshot(path='/tmp/g3.png',full_page=True)
    hs=d.evaluate("[...document.querySelectorAll('.strp')].map(e=>e.getBoundingClientRect().height)");ck('نفس الطول',len(hs)==2 and hs[0]==hs[1],hs)
    y=d.evaluate("['[data-a=on]','[data-bk]','.duo','.strs'].map(s=>document.querySelector(s).getBoundingClientRect().top)");ck('الترتيب',y==sorted(y) and d.locator('.hlp').count()==0 and d.locator('.duo .balt').count()==1,y)
    d.click('[data-nav=acc]');d.wait_for_timeout(500);ck('المحفظة',d.locator('.mny .sq').count()==3);d.screenshot(path='/tmp/g2.png',full_page=True)
    d.locator('.mny [data-pg=wd]').click();d.wait_for_timeout(400);ck('سحب','سحب أموال' in d.inner_text('#v'))
    d.click('[data-nav=home]');h.put(d,'drivers/'+N('d'),{'cr':500});d.wait_for_timeout(600);ck('رقم وتغير بس',d.locator('.balt.low').count()==1 and 'عبّيه' not in d.inner_text('.balt') and '−' in d.inner_text('.balt') and d.locator('button.balt').count()==0,d.inner_text('.balt'));ck('العرض',wide(d)<=390)
    c=h.page('c');c.wait_for_timeout(500);c.screenshot(path='/tmp/g4.png',full_page=True);y=c.evaluate("['.duo','.sosl','.strs'].map(s=>document.querySelector(s).getBoundingClientRect().top)");ck('الزبون',y==sorted(y),y);ck('عرض الزبون',wide(c)<=390)
    h.put(d,'drivers/'+N('d'),{'cr':24000});d.wait_for_timeout(300);d.click('[data-a=on]');d.wait_for_timeout(500);c.select_option('[data-s=to]','المناذرة');c.wait_for_timeout(500);c.click('[data-a=order]');c.wait_for_timeout(400)
    if c.locator('#pkl').count():c.locator('#pkl [data-i=m]').click();c.wait_for_timeout(300)
    if c.evaluate("!document.getElementById('pk').hidden"):
        (c.click('#pks') if c.locator('#pks').is_visible() else c.click('#pkok'))
    d.wait_for_selector('[data-a=accept]');d.click('[data-a=accept]');d.wait_for_selector('[data-step=here]');d.wait_for_timeout(1500);d.screenshot(path='/tmp/n1.png');print('NV',d.locator('#nv').inner_text()[:300].replace(chr(10),'|'));d.locator('#nv [data-step=here]').click() if d.locator('#nv [data-step=here]').count() else (d.click('#nv [data-a=nav]'),d.wait_for_timeout(400),d.click('[data-step=here]'));d.wait_for_timeout(900);d.screenshot(path='/tmp/n2.png');v=d.inner_text('#v');ck('من يوصل: مراسلة واتصال',d.locator('#ttext').count()==1 and d.locator('[data-a=call]').count()>=1,v);ck('المربعات مو مفتوحة بالرحلة',d.locator('#feeb').count()==0);d.screenshot(path='/tmp/g5.png',full_page=True)
    d.set_viewport_size({'width':320,'height':700});d.wait_for_timeout(300);ck('٣٢٠',wide(d)<=320,wide(d));end()
