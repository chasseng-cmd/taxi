from h import *
import re,time
# المسح من الشاشة، أجور السائق القديمة، الرجعة وحدها، والقواعد القديمة، والنت الضعيف
S='/tmp/p210_';I=lambda k:'u'+ph[k];NOW=int(time.time()*1000)
def go(g,a):g.evaluate("a=>{document.querySelector('#zz')?.remove();const b=document.createElement('button');b.id='zz';Object.assign(b.dataset,a);document.querySelector('#v').append(b);b.click()}",a);g.wait_for_timeout(500)
def tx(g):return g.inner_text('#v')
def tr(n,mins,paid='cash',st='done',**x):
    return {'cust':I('m'),'custName':'مهند','custPhone':'','custG':'m','from':{'n':'حي الأمير','at':[32.03,44.36],'a':''},'to':{'n':n,'at':[32.05,44.37],'a':''},'note':'','fare':3000,'label':'','pay':'c','paid':paid,'want':'','kind':'s','status':st,'offer':I('d'),'tried':[],'code':'12'+str(mins%90+10),'msgs':[],'drv':{'name':'أبو علي','car':'كورولا','plate':'نجف 11122','fem':False,'phone':ph['d'],'payTo':''},'dloc':None,'rate':0,'created':{'__t':NOW-mins*60000},'com':15,'comp':False,**x}
with P() as p:
    db=seed(plan=85,crOn=True);db['drivers/'+I('d2')]['ok']=0;db['drivers/'+I('d')]['cr']=50000
    for i,(n,m) in enumerate([('حي السعد',5),('حي الزهراء',60),('حي النداء',120),('حي الغدير',200)]):db[f'trips/w{i}']=tr(n,m)
    for i in range(4):db[f'trips/o{i}']=tr('الكوفة',3000+i*60,'ok','closed')
    db['drivers/'+I('d')]['cr']=50000;db['users/'+I('d')]['log']=[{'n':500,'k':NOW-9e6,'t':'هدية'},{'n':-100,'k':NOW-8e6,'t':'استبدال'}]
    db['support/'+I('d')]={'name':'أبو علي','role':'d','open':False,'seen':True,'msgs':[{'w':'s','t':'💰 انضاف ٥٬٠٠٠ دينار لرصيدك من الإدارة.','k':NOW-7e6}]};db['support/'+I('m')]={'name':'مهند','role':'c','open':False,'seen':True,'msgs':[{'w':'s','t':'🔋 انضاف ٢٬٠٠٠ دينار لرصيدك.','k':NOW-7e6}]}
    h=H(p,db);d=h.page('d');d.wait_for_timeout(900)
    v=tx(d);ck('أجرة الأخيرة بس بالشاشة',d.locator('#feeb .sqg').count()==1 and d.locator('#feeo,.fxr').count()==0 and 'حي الزهراء' not in v,v[:700]);d.evaluate("document.querySelector('#feeb').scrollIntoView()");d.wait_for_timeout(300);d.set_viewport_size({'width':390,'height':1500});d.wait_for_timeout(300);d.screenshot(path=S+'fee.png');d.set_viewport_size({'width':390,'height':844})
    ck('شريط رحلاتي يذكرها',d.inner_text('#nav [data-nav=past] em')=='٣',d.inner_text('#nav'));go(d,{'pg':'past'});v=d.inner_text('#feeo');ck('القديمة بالسجل، كل وحدة بسطر وعليها علامة','أجور ما تأكدت: ٣' in v and d.locator('.fxr').count()==3 and v.count('ما تأكدت')==4 and 'حي السعد' not in v,v);ck('بالجدول هم مأشرات',d.locator('.twa').count()==4 and 'ما تأكدت أجرتها' in d.locator('.twa').first.inner_text(),d.locator('.twa').count());d.screenshot(path=S+'old.png',full_page=True)
    d.locator('.fxr').first.click();d.wait_for_timeout(300);ck('تنفتح الوحدة بمكانها',d.locator('#feeo .sqg').count()==1 and d.locator('.fxr').count()==2);d.screenshot(path=S+'old1.png')
    d.evaluate("()=>{const b=document.querySelector('#feeo [data-paid]');b.click();b.click()}");d.wait_for_timeout(900);ck('تتأكد من السطر نفسه',h.db(d,'trips/w1')['paid']=='ok' and d.locator('.fxr').count()==2 and 'أجور ما تأكدت: ٢' in tx(d),tx(d)[:400])
    d.click('[data-clz=past]');d.wait_for_timeout(400);ck('المسح ما يخفيها',d.locator('.fxr').count()==2);d.click('[data-clb=past]');d.wait_for_timeout(300)
    cr=h.db(d,'drivers/'+I('d'))['cr'];d.evaluate("()=>{const b=document.querySelector('[data-a=feall]');b.click();b.click()}");d.wait_for_timeout(1500);P_=[h.db(d,f'trips/w{i}')['paid'] for i in range(4)];ck('استلمتها كلها ما عدا الأخيرة',P_==['cash','ok','ok','ok'],P_);ck('الرصيد ما تغير',h.db(d,'drivers/'+I('d'))['cr']==cr)
    # المسح
    go(d,{'pg':'past'});n=d.locator('tr[data-tr]').count();ck('رحلاتي موجودة',n==8,n);b0=h.db(d);sm=re.search(r'أجور[^\n]*\n[\s\S]{0,80}',tx(d));d.click('[data-clz=past]');d.wait_for_timeout(500);ck('انمسحت، وغير المدفوعة باقية',d.locator('tr[data-tr]').count()==1,d.locator('tr[data-tr]').count());ck('السيرفر ما تغير',{k:v for k,v in h.db(d).items() if k.startswith('trips/')}=={k:v for k,v in b0.items() if k.startswith('trips/')});d.screenshot(path=S+'past.png',full_page=True)
    d.reload();d.wait_for_selector('#v h2,#v .main');d.wait_for_timeout(800);go(d,{'pg':'past'});ck('بعد فتح جديد يبقى ممسوح',d.locator('tr[data-tr]').count()==1);m=h.page('m');m.wait_for_timeout(600);go(m,{'pg':'past'});ck('شاشة الزبون ما تأثرت',m.locator('tr[data-tr]').count()==8,m.locator('tr[data-tr]').count());d.click('[data-clb=past]');d.wait_for_timeout(400);ck('ترجع',d.locator('tr[data-tr]').count()==8)
    go(m,{'pg':'past'});m.click('[data-clz=past]');m.wait_for_timeout(300);ck('الزبون يمسح',m.locator('tr[data-tr]').count()<=1,m.locator('tr[data-tr]').count())
    for g,pg,k in((d,'log','log'),(d,'mov','stm'),(m,'stm','stm'),(d,'notif','ntf')):
        go(g,{'pg':pg});c0=g.locator(f'[data-clz={k}]').count()
        if c0:g.locator(f'[data-clz={k}]').first.click();g.wait_for_timeout(300);ck('مسح '+pg,g.locator(f'[data-clb={k}]').count()==1);g.locator(f'[data-clb={k}]').first.click();g.wait_for_timeout(300);ck('رجوع '+pg,g.locator(f'[data-clz={k}]').count()==1)
        else:print('ماكو حركات:',pg,g.inner_text('#v')[:60].replace('\n',' '))
    a=h.page('a');a.wait_for_timeout(500);a.evaluate("document.querySelector('[data-sec=rep]')?.click()");a.wait_for_timeout(1500);r0=a.locator('#v table tbody tr').count();ck('تقرير الإدارة',r0>=4,(r0,tx(a)[:200]));f0=re.search(r'مجموع الأجور: [^\n]*',tx(a));a.click('[data-clz=rep]');a.wait_for_timeout(500);ck('انمسح من شاشة الإدارة والمجموع باقي',a.locator('[data-clb=rep]').count()==1 and a.locator('[data-rep=d]').count()==1 and a.locator('#v table tbody tr').count()<r0 and f0 and f0.group(0) in tx(a),tx(a)[:400]);a.screenshot(path=S+'rep.png',full_page=True);a.click('[data-clb=rep]');a.wait_for_timeout(400);ck('رجع التقرير',a.locator('#v table tbody tr').count()==r0)
    # الإدارة تغير الأرقام
    go(a,{'sec':'price'});a.wait_for_timeout(700)
    for k,v in(('rtF','٧٥٠'),('rtQ','٢٠'),('arD','٣٠٠')):
        e=a.locator(f'[data-rate={k}]')
        e.fill(v);e.dispatch_event('change');a.wait_for_timeout(500)
    R=h.db(a,'config/main')['rate'];ck('أرقام الإدارة انحفظت',(R['rtF'],R['rtQ'],R['arD'])==(750,20,300),{k:R.get(k) for k in('rtF','rtQ','arD')});a.locator('[data-rate=rtF]').scroll_into_view_if_needed();a.screenshot(path=S+'adm.png')
    end()
