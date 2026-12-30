from h import *
import re
# حذف الحساب من التطبيق: السائق والزبون، الشغلات اللي لازم تخلص، والقواعد القديمة
S='/tmp/p195_';OLD='863' in RULES
I=lambda k:'u'+ph[k]
def base():
    db=seed(plan=85,cards=True,tcOn=True,wa='07800000000',pays=[{'n':'زين كاش','a':'07800000000'}]);d=db['drivers/'+I('d')];d.update(cr=5400,photo='data:image/jpeg;base64,AAAA');db['users/'+I('d')]['bal']=700
    db['docs/'+I('d')]={'lic':'x','reg':'y','at':TS(1)};db['upin/'+I('d')]={'c':'1234','n':0,'g':'','by':'','at':TS(1),'tr':''};db['team/'+I('d')]={'l':[],'p':{}}
    db['dir/'+I('d')]={'name':'أبو علي','car':'x','fem':False,'photo':'','rat':5,'n':1,'at':TS(1)};db['support/'+I('d')]={'name':'أبو علي','phone':ph['d'],'role':'d','msgs':[{'w':'u','t':'هلو','k':1}],'at':TS(1),'open':False,'seen':True};db['dc/4321']={'u':I('d'),'nm':'أبو علي','r':'d'}
    db['trips/old1']={'cust':I('m'),'custName':'مهند','custG':'m','from':{'n':'أ','at':[32,44.3]},'to':{'n':'ب','at':[32.01,44.35]},'fare':4000,'pay':'c','paid':'cash','status':'closed','offer':I('d'),'drv':{'name':'أبو علي','phone':ph['d'],'plate':'1','car':'x','fem':False,'payTo':'','photo':''},'created':TS(now()-864e5),'com':15,'comp':True,'rate':5,'msgs':[],'tried':[]}
    return db
def opn(g):
    g.evaluate("document.querySelector('[data-nav=acc]').click()");g.wait_for_timeout(300);g.locator('#v [data-pg=prof]').first.evaluate('x=>x.click()');g.wait_for_timeout(300);g.click('[data-a=delask]');g.wait_for_selector('#delb button',timeout=5000);g.wait_for_timeout(300);return g.inner_text('#delb')
def left(d,k):return sorted(x for x in d if x.endswith('/'+I(k)))
import h as HH
PO=[];HH.PUSH=lambda q:(PO.append(q.post_data_json) if q.method=='POST' else None) or ({'on':1,'k':'BAAA'} if q.method=='GET' else {'ok':1,'l':[]})
with P() as p:
    db=base();h=H(p,db);d=h.page('d');t=opn(d)
    if OLD:
        ck('القواعد القديمة: طلب حذف','أرسل طلب حذف' in t,t);d.click('[data-a=delreq]');d.wait_for_timeout(600);ck('وصل الطلب','وصل طلب الحذف' in d.inner_text('#delb'));m=h.db(d,'support/'+I('d'))['msgs'][-1]['t'];ck('بالدعم','حذف حسابي' in m,m)
        c=h.page('c');t=opn(c);c.fill('#delp','secret1');c.click('#delf button:not([type])');c.wait_for_timeout(1500);ck('الزبونة تنحذف بالقواعد القديمة',not[x for x in left(h.db(c),'c') if x.startswith('users')],left(h.db(c),'c'));end();raise SystemExit
    ck('شنو ينمسح','مستنداتك' in t and '٧٠٠' in t and '٥٬٤٠٠' in t and 'هدية التسجيل' in t,t);ck('شنو يبقى','سجل الرحلات' in t);ck('عرض',wide(d)<=390);d.locator('#delb').scroll_into_view_if_needed();d.screenshot(path=S+'1.png',full_page=True)
    d.fill('#delp','wrong12');d.click('#delf button:not([type])');d.wait_for_timeout(500);ck('كلمة مرور غلط','غير صحيحة' in toast(d) and 'users/'+I('d') in h.db(d),toast(d))
    d.fill('#delp','secret1');d.click('#delf button:not([type])');d.wait_for_timeout(2500);D=h.db(d);ck('انمسح كلشي',left(D,'d')==['gone/'+I('d')],left(D,'d'));ck('الباركود','dc/4321' not in D);ck('الرقم بسجل الحذف',D['gone/'+I('d')].get('p')==ph['d']);ck('سجل الرحلة باقي','trips/old1' in D);ck('طلع لتسجيل الدخول',d.locator('#auth').count()==1);ck('ما يكدر يدخل',ph['d']+'@phone.banat-taxi.app' not in json.loads(d.evaluate('localStorage.pw')));ck('الإشعارات',any(x.get('a')=='bye' for x in PO if x),PO[-3:])
    # يرجع يسجل: الإدارة تشوف، والهدية ما تتكرر
    e={**db['drivers/'+I('d')]};e.pop('cr');N='u07705550199';h.put(d,'users/'+N,{'name':'أبو علي','phone':ph['d'],'role':'d','g':'m','ver':ph['d'],'bal':0});h.put(d,'drivers/'+N,{**e,'ok':0});a=h.page('a');M=[];a.on('dialog',lambda x:M.append(x.message))
    a.evaluate("document.querySelector('[data-nav=hub]').click()");a.wait_for_timeout(400);a.evaluate("[...document.querySelectorAll('#v [data-sec]')].find(x=>x.dataset.sec==='req'||x.dataset.sec==='new'||x.dataset.sec==='drv').click()");a.wait_for_timeout(700)
    if not a.locator(f'[data-ok="{N}"]').count():print(a.evaluate("[...document.querySelectorAll('[data-sec]')].map(x=>x.dataset.sec)"),a.inner_text('#v')[:300])
    a.locator(f'[data-ok="{N}"]').first.evaluate('x=>x.click()');a.wait_for_timeout(1500);q=h.db(a,'drivers/'+N);ck('تنبيه للإدارة',any('وانحذف يوم' in m for m in M),M);ck('انقبل بدون هدية',q['ok']==1 and q.get('cr')==0,q.get('cr'));ck('ماكو سطر هدية بالسجل',not[v for k,v in h.db(a).items() if k.startswith('ledger/') and v.get('k')=='free'])
    d2=h.page('d2');h.b.close()
    # شغلات لازم تخلص أول
    def one(n,has,fix,k='d',shot=0):
        db=base();fix(db);h=H(p,db);g=h.page(k);t=opn(g);ck(n,has in t and g.locator('#delf').count()==0,t);ck(n+' عرض',wide(g)<=390)
        if shot:g.screenshot(path=S+shot,full_page=True)
        h.b.close()
    U=lambda k,**x:(lambda db:db[k].update(x))
    one('سلفة','عليك سلفة',U('drivers/'+I('d'),ln=3000));one('رصيد ينسحب','اسحبه أول',U('drivers/'+I('d'),cr=16000));one('رصيد ناقص','رصيدك ناقص',U('drivers/'+I('d'),cr=-800));one('موقوف','الحذف يصير من الإدارة',U('drivers/'+I('d'),ok=-1));one('وكيل','وكيل شحن',lambda db:db.update({'agents/'+I('d'):{'on':True,'bal':1000,'nm':'x'}}))
    one('حجز باسمه','عندك حجز باسمك',lambda db:db.update({'bk/b1':{'cust':I('m'),'custName':'مهند','custG':'m','from':{'n':'أ'},'to':{'n':'ب'},'fare':4000,'com':15,'kind':'s','want':'','when':TS(now()+5*36e5),'drv':'','dn':'','st':'ok','by':I('d'),'dv':None,'sure':False,'nx':0,'at':TS(now())}}))
    one('طلب سحب','طلب السحب',lambda db:db['support/'+I('d')]['msgs'].append({'w':'u','t':'💸 سحب 2000 دينار. الحساب: زين كاش 0770','k':now()}))
    def two(db):db['drivers/'+I('d')].update(ln=3000);db['support/'+I('d')]['msgs'].append({'w':'u','t':'💸 سحب 2000 دينار. الحساب: زين كاش 0770','k':now()})
    one('شغلتين','باقي شغلات',two,shot='2.png')
    one('زبونة برصيد','اسحبيه أول',U('users/'+I('c'),cb=9000),'c')
    one('زبونة بحجز','ألغيه أول',lambda db:db.update({'bk/b1':{'cust':I('c'),'custName':'نور','custG':'f','from':{'n':'أ'},'to':{'n':'ب'},'fare':4000,'com':15,'kind':'s','want':'','when':TS(now()+5*36e5),'drv':'','dn':'','st':'new','by':'','dv':None,'sure':False,'nx':0,'at':TS(now())}}),'c')
    # زبونة برصيد أقل من أقل سحب، وكارت بدون رصيد
    db=base();db['users/'+I('c')].update(cb=600,bal=90);db['tc/m1']={'u':I('c'),'st':'on','np':False,'d':False,'dn':'نور','ser':'1'};db['tcm/m1']={'bal':0,'lx':''};db['tcp/m1']={'c':'1','n':0,'g':'','by':'','at':TS(1)}
    h=H(p,db);c=h.page('c');t=opn(c);ck('الرصيد الصغير يروح','٦٠٠' in t and c.locator('#delf').count()==1,t);c.screenshot(path=S+'3.png',full_page=True);c.fill('#delp','secret1');c.click('#delf button:not([type])');c.wait_for_timeout(2500);D=h.db(c);ck('الزبونة انحذفت',left(D,'c')==['gone/'+I('c')],left(D,'c'));ck('الكارت صار حر',D['tc/m1']['u']=='' and D['tc/m1']['dn']=='',D['tc/m1']);ck('زبونة بدون رقم بسجل الحذف','p' not in D['gone/'+I('c')])
    a=h.page('a');a.evaluate("document.querySelector('[data-nav=hub]').click()");a.wait_for_timeout(300);a.evaluate("document.querySelector('#v [data-pg=prof]')?.click()");ck('الإدارة ما تنحذف',a.locator('[data-a=delask]').count()==0)
    h.b.close()
    # رابط صفحة الحذف، وصفحة الخصوصية
    db=base();db['config/pub']={'wa':'07800000000'};h=H(p,db)
    for k in('d','c'):
        g=h.x.new_page();g.on('dialog',lambda x:x.accept());g.add_init_script(f"sessionStorage.u='{I(k)}'");g.goto('https://app.test/#del');g.wait_for_selector('#delf',timeout=9000);ck('رابط الحذف '+k,g.locator('#delb').is_visible() and '#' not in g.url,g.url);g.close()
    g=h.x.new_page()
    for n in('privacy','delete'):
        g.goto(f'https://app.test/{n}.html');g.wait_for_timeout(500);t=g.inner_text('main');ck('صفحة '+n,len(t)>800 and wide(g)<=390,wide(g));ck('أرقامها عربي',not re.search('[0-9]',t),re.findall('.{9}[0-9].{5}',t));ck('ماكو سايق',not re.search('سايق|سواگ',t));g.screenshot(path=S+n+'.png',full_page=True)
    g.goto('https://app.test/');g.wait_for_selector('#auth');g.click('[data-a=reg]');g.locator('[data-reg=f]').first.click();ck('رابط الخصوصية بالتسجيل',g.locator('#auth a[href="privacy.html"]').count()==1);g.click('[data-a=about]');ck('وبصفحة عن التطبيق',g.locator('#v a[href="delete.html"]').count()==1)
end()
