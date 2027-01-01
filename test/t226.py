from h import *
# «اريد اغير اسمي بالتطبيق»: تعديل الاسم لحساب المدير بس
S='/tmp/p226_';I=lambda k:'u'+ph[k]
tx=lambda g:g.inner_text('#v')
mode=lambda g,k:(g.evaluate("k=>{document.activeElement?.blur();const b=document.createElement('button');b.dataset.mode=k;document.querySelector('#v').append(b);b.click()}",k),g.wait_for_timeout(1800))
with P() as p:
    db=seed(plan=85,tcOn=True,crOn=True,cbOn=True);A=I('a');db['users/'+A].update(role='c',cb=4000);db['support/'+A]={'name':db['users/'+A]['name'],'phone':ph['a'],'role':'c','msgs':[{'w':'u','t':'قديمة','k':now()-9e5}],'at':TS(now()-9e5),'open':False,'seen':True}
    db['dc/33334444']={'u':A,'nm':db['users/'+A]['name'].split()[0],'r':'c'};db['agents/'+A]={'nm':'قديم','ph':ph['a'],'shop':'محل','on':True,'bal':0,'lx':''}
    db['trips/old']={'cust':A,'custName':'الاسم القديم','custPhone':ph['a'],'status':'done','created':TS(now()-9e7),'fare':3000,'from':{'n':'حي السعد','a':''},'to':{'n':'حي الأمير','a':''},'code':'1111','custG':'m','pay':'c'}
    h=H(p,db);a=h.page('a');a.wait_for_timeout(900);old=h.db(a,'users/'+A)
    a.locator('#v [data-sec=sets],#v [aria-label="الإعدادات"]').first.click() if a.locator('#v [data-sec=sets],#v [aria-label="الإعدادات"]').count() else a.evaluate("()=>{const b=document.createElement('button');b.dataset.pg='nme';document.querySelector('#v').append(b);b.click()}")
    a.wait_for_timeout(600);q=a.locator('#v [data-pg=nme]');ck('سطر بالإعدادات',q.count()==1,tx(a)[:500]);a.screenshot(path=S+'0.png')
    if q.count():q.first.click()
    a.wait_for_timeout(500);ck('الصفحة بيها اسمه',a.input_value('#nmei')==old['name'],tx(a)[:200]);a.screenshot(path=S+'1.png')
    a.fill('#nmei','   ');a.click('#nmef .main');a.wait_for_timeout(400);ck('الفارغ ينرفض',h.db(a,'users/'+A)['name']==old['name'])
    a.fill('#nmei','');a.click('#nmei')
    for i,c in enumerate('أبو  حسن الطيب'):
        a.keyboard.type(c);a.wait_for_timeout(60)
        if i%4==2:h.put(a,'config/main',{'zz':i})
    a.wait_for_timeout(5500);ck('الكتابة على مهل ما تنمسح',a.input_value('#nmei')=='أبو  حسن الطيب',a.input_value('#nmei'));a.evaluate("()=>{const b=document.querySelector('#nmef .main');b.click();b.click()}");a.wait_for_timeout(1500);n='أبو حسن الطيب'
    d=h.db(a);ck('انحفظ اسم الإدارة وحده',d['users/'+A].get('an')==n and d['users/'+A]['name']==old['name'],d['users/'+A]);ck('باقي الحساب نفسه',{k:v for k,v in d['users/'+A].items() if k!='an'}=={k:v for k,v in old.items() if k!='an'});ck('اسم الزبون بالدعم ما تغير',d['support/'+A]['name']!=n and d['support/'+A]['msgs'][0]['t']=='قديمة');ck('ورقم المحفظة باسم الزبون',d.get('dc/33334444')=={'u':A,'nm':old['name'].split()[0],'r':'c'},d.get('dc/33334444'));ck('الرحلة القديمة مثل ما هي',d['trips/old']['custName']=='الاسم القديم')
    a.evaluate("document.querySelector('[data-nav=hub]').click()");a.wait_for_timeout(500);ck('باللوحة',n in tx(a),tx(a)[:200]);a.screenshot(path=S+'2.png');mode(a,'c');a.evaluate("document.querySelector('[data-nav=acc]').click()");a.wait_for_timeout(500);ck('بحسابي كزبون اسم الزبون',old['name'] in tx(a) and n not in tx(a),tx(a)[:200]);a.evaluate("document.querySelector('#v [data-pg=prof]').click()");a.wait_for_timeout(500);ck('زر التعديل بمعلوماتي',a.locator('#v [data-pg=nme]').count()==1);a.locator('#v [data-pg=nme]').click();a.wait_for_timeout(400);a.screenshot(path=S+'3.png');ck('عرض',wide(a)<=390)
    a.reload();a.wait_for_timeout(1800);ck('يبقى بعد الفتح',n in tx(a),tx(a)[:200])
    for k in'cdm':
        g=h.page(k);g.wait_for_timeout(700);g.evaluate("document.querySelector('[data-nav=acc]').click()");g.wait_for_timeout(400);g.evaluate("()=>{const b=document.createElement('button');b.dataset.pg='prof';document.querySelector('#v').append(b);b.click()}");g.wait_for_timeout(500);ck(k+' ماكو تعديل اسم',g.locator('[data-pg=nme]').count()==0);g.evaluate("()=>{const b=document.createElement('button');b.dataset.pg='nme';document.querySelector('#v').append(b);b.click()}");g.wait_for_timeout(400);ck(k+' الصفحة ما تفتح',g.locator('#nmef').count()==0)
end()
