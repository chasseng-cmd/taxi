from h import *
with P() as p:
    db=seed(plan=85,tcOn=True);db['tc/22223333']={'ser':'M01-001','k':'g','st':'on','u':'u'+ph['c'],'np':True,'d':False,'dn':'نور','at':TS(now())};db['tcm/22223333']={'bal':0,'lx':''};db['tcp/22223333']={'c':'5555','nm':'','ph':'','n':0,'g':'','by':'','at':TS(0)}
    h=H(p,db);d=h.page('d');d.wait_for_timeout(500);d.click('[data-a=feo]');d.wait_for_timeout(300)
    n=d.locator('#feeb .sq').count();ck('الخيارات تطلع بدون أجرة',n>=5,n)
    for k,w in(('p','رقمه السري'),('m','حساب'),('t','رقم التسلسل'),('c','استلمت النقد')):
        d.click(f'#feeb [data-nc="0|{k}"]');d.wait_for_timeout(150);ck(k,w in d.inner_text('#feeb .sqp'),d.inner_text('#feeb .sqp'))
    d.click('#feeb [data-nc="0|t"]');d.screenshot(path='/tmp/k5.png');ck('عرض',wide(d)<=390)
    d.click('#feeb [data-pg=bar]');d.wait_for_timeout(500);ck('باركودي','باركودي' in d.inner_text('#v'))
    a=h.page('a');a.wait_for_timeout(500);a.evaluate("document.querySelector('[data-nav=menu],[data-nav=more],[data-nav=all]')?.click()");a.wait_for_timeout(500);print(a.evaluate("[...document.querySelectorAll('nav [data-nav],[data-nav]')].map(e=>e.dataset.nav).join()"));print(a.evaluate("[...document.querySelectorAll('button')].filter(e=>/كارت مشوار دائم/.test(e.textContent)).map(e=>e.outerHTML.slice(0,120)).join('|')"))
    end()
