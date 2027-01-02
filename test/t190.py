from h import *
import h as Q
# مجموعات السائقات المتاحات: الطلب، الخارطة، الحجز، الإدارة. OLD=1 يعني القواعد قبل ١٦٨
OLD='OLD' in os.environ
with P() as p:
    I=lambda k:'u'+ph[k];db=seed(plan=85,crOn=True)
    db['users/'+I('d')].update(name='أم زهراء',g='f');db['drivers/'+I('d')].update(name='أم زهراء',fem=True,fw=True)
    db['users/'+I('d2')].update(name='أم علي',g='f');db['drivers/'+I('d2')].update(name='أم علي',fem=True,fw=False)
    db['users/'+I('g')].update(name='أبو حيدر',role='d');db['drivers/'+I('g')]={**db['drivers/'+I('d')],'name':'أبو حيدر','phone':ph['g'],'fem':False,'cr':20000};del db['drivers/'+I('g')]['fw']
    db['live/'+I('d')]={'name':'أم زهراء','fem':True,'fw':True,'card':True,'lat':32.03,'lng':44.36,'at':TS(now()-9*3600000)}
    db['dir/'+I('d')]={'name':'أم زهراء','car':'كورولا صفراء','fem':True,'photo':'','rat':5,'n':3,'at':TS(now())}
    h=H(p,db);K=lambda g,c,k:h.db(g,c+'/'+I(k))
    d=h.page('d');e=h.page('d2');d.wait_for_timeout(1500)
    ck('الدليل انتقل',(K(d,'dirf','d') is None and K(d,'dir','d') is not None) if OLD else (K(d,'dirf','d') is not None and K(d,'dir','d') is None),str(list(h.db(d))))
    d.click('[data-a=on]');w(d,'متاح');e.click('[data-a=on]');w(e,'متاح');d.wait_for_timeout(1500)
    if OLD:
        ck('قبل القواعد تشتغل',K(d,'live','d')['at']['__t']>now()-60000 and K(d,'live','d2') is not None);ck('بدون اسم','name' not in K(d,'live','d') and 'name' not in K(d,'live','d2'),K(d,'live','d'))
    else:
        ck('للنساء بمجموعتها',K(d,'lf','d') and not K(d,'la','d') and not K(d,'live','d'),str(K(d,'lf','d')));ck('للكل بمجموعتها',K(d,'la','d2') and not K(d,'lf','d2') and not K(d,'live','d2'))
        ck('بدون اسم وبمكان تقريبي',set(K(d,'lf','d'))=={'card','lat','lng','at'} and round(K(d,'la','d2')['lat'],2)==K(d,'la','d2')['lat'],str(K(d,'la','d2')))
    c=h.page('c');m=h.page('m');c.wait_for_timeout(6500);nb=lambda g:g.locator('.nbc').count();ck('خارطة الزبونة',nb(c)==2,nb(c));ck('خارطة الزبون',nb(m)==1,nb(m))
    def order(g,want,to='حي السعد'):
        if want is not None and g.locator(f'[data-want="{want}"]').count():g.locator(f'[data-want="{want}"]').first.click();g.wait_for_timeout(300)
        g.select_option('[data-s=to]',to);g.wait_for_timeout(500);g.click('[data-a=order]');g.wait_for_timeout(1800);l=[t for t in h.trips(g).values() if t['cust']==g.evaluate('sessionStorage.u') and t['status']=='search'];return l[-1]['offer'] if l else None
    def stop(g):
        g.click('[data-a=cancel]');g.wait_for_timeout(400)
        if g.locator('[data-can=oth]').count():g.locator('[data-can=oth]').click()
        g.wait_for_timeout(900)
    print('want',c.evaluate("[...document.querySelectorAll('[data-want]')].map(e=>e.dataset.want+':'+e.innerText)"))
    x=order(m,'f');ck('زبون يطلب سائقة',x==I('d2'),x or toast(m))
    if x:stop(m)
    x=order(c,'f');ck('زبونة تطلب سائقة',x in(I('d'),I('d2')),x or toast(c));D=d if x==I('d') else e
    D.wait_for_selector('[data-a=accept]');D.click('[data-a=accept]');D.wait_for_timeout(1500);ck('من تقبل يختفي مكانها',not any(K(D,k,'d' if D is d else 'd2') for k in('live','lf','la')));w(c,'أم ');ck('الزبونة تشوف السائقة','كورولا' in c.inner_text('#v'))
    t=[t for t in h.trips(c).values() if t['status']=='acc'][0];ck('رقم الزبونة ما وصل',not t.get('custPhone'),str(t.get('custPhone')))
    D.click('[data-step=here]');D.wait_for_timeout(800);c.evaluate("document.querySelector('#arv button')?.click()");c.wait_for_timeout(500);stop(c);D.wait_for_timeout(1500);D.evaluate("document.querySelector('[data-a=on]')?.click()");D.wait_for_timeout(1200);kk='d' if D is d else 'd2';ck('ترجع متاحة بعد الإلغاء',any(K(D,k,kk) for k in('live','lf','la')))
    g=h.page('g');g.click('[data-a=on]');w(g,'متاح');g.wait_for_timeout(900);ck('السائق بمجموعته',K(g,'live','g') and 'name' not in K(g,'live','g'),str(K(g,'live','g')));x=order(m,'m');ck('زبون يطلب سائق',x==I('g'),x or toast(m));stop(m) if x else None
    # صفحة السيارات
    a=h.page('a');a.wait_for_timeout(2500);a.click('[data-nav=car]');a.wait_for_timeout(1500);s=a.inner_text('#v');ck('السيارات عند الإدارة',a.locator('.c0').count()==3,(a.locator('.c0').count(),a.locator('.c2').count(),s[:400]))
    if not OLD:ck('القديم انمسح',K(a,'live','d') is None and K(a,'dir','d') is None)
    # تغيير الاختيار
    d.click('[data-a=fw0]');d.wait_for_timeout(1500);ck('الاختيار انحفظ',K(d,'drivers','d').get('fw') is False)
    if not OLD:
        ck('انتقلت للكل',K(d,'la','d') and not K(d,'lf','d'));d.click('[data-a=fw1]');d.wait_for_timeout(1500);ck('رجعت للنساء',K(d,'lf','d') and not K(d,'la','d'))
    d.evaluate("document.querySelector('[data-a=off]').click()");d.wait_for_timeout(900);ck('طلعت من المتاحين',not any(K(d,k,'d') for k in('live','lf','la')))
    # الحجز
    for z,n in((c,True),(m,False)):
        z.click('[data-svc=b]');z.wait_for_timeout(500);z.click('.bks');z.wait_for_timeout(1500);ck('دليل الحجز '+('للزبونة' if n else 'للزبون'),('أم زهراء' in z.inner_text('#v'))==n,z.inner_text('#v')[-300:])
    # بعدها ما موثقة
    h.put(c,'users/'+I('c'),{'ver':''});c.reload();c.wait_for_timeout(7000);ck('بدون توثيق بدون خطأ',nb(c)==(1 if OLD or '863' in RULES else 0),nb(c));c.click('[data-svc=b]');c.wait_for_timeout(500);c.click('.bks');c.wait_for_timeout(1500);ck('تعليمة التوثيق','وثّقي رقمج حتى' in c.inner_text('#v') or OLD);ck('العرض',wide(c)<=390)
    for z,n in((a,'a'),(c,'c'),(m,'m'),(d,'d'),(e,'e'),(g,'g')):
        q=z.evaluate('window.__deny||[]');print(n,q) if q else None
end()
