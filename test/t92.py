from h import *
N=lambda k:'u'+ph[k];NEW=not os.environ.get('RULES')
with P() as p:
    db=seed(plan=85,tcOn=True)
    T=lambda i,**x:{'cust':N('m'),'custName':'مهند','custG':'m','from':{'n':'حي الأمير','at':[32.03,44.36],'a':'','ap':False},'to':{'n':'حي السعد','at':[32.02,44.35],'a':'','ap':False},'note':'','fare':4000,'label':'','pay':'c','paid':'cash','want':'','kind':'s','status':'closed','offer':N('d'),'tried':[],'code':'123'+str(i),'msgs':[],'drv':{'name':'أبو علي','phone':ph['d'],'plate':'نجف ١١١٢٢','car':'ك','fem':False,'payTo':'زين كاش: 07705550101'},'dloc':None,'rate':0,'created':TS(now()-i*60000),'com':15,'comp':False,**x}
    db['trips/T1']=T(1);db['trips/T2']=T(2,pay='m',paid='no',status='done');db['trips/T3']=T(3,**({'pv':'w'} if NEW else {}))
    h=H(p,db);d=h.page('d');c=h.page('m');c.wait_for_timeout(500)
    ck('تحويل: لازم يحوّل',c.locator('[data-a=close]').count()==0);c.click('[data-pv=c]');c.wait_for_timeout(500);ck('صار نقدي','نقدي' in c.inner_text('.card') and c.locator('[data-a=close]').count()==1,c.inner_text('#v')[:200]);c.screenshot(path='/tmp/o1.png',full_page=True)
    d.wait_for_timeout(300);d.click('[data-nc="T1|m"]');d.wait_for_timeout(200);d.screenshot(path='/tmp/o2.png',full_page=True);d.click('[data-paid=T1]');d.wait_for_timeout(500);ck('استلم تحويل',h.db(d,'trips/T1')['paid']=='ok' and h.db(d,'trips/T1').get('pv')==('m' if NEW else None),h.db(d,'trips/T1').get('pv'))
    d.click('[data-nc="T2|c"]');d.wait_for_timeout(200);d.click('[data-paid=T2]');d.wait_for_timeout(500);ck('استلم نقد بدل تحويل',h.db(d,'trips/T2')['paid']=='ok' and h.db(d,'trips/T2').get('pv')==('c' if NEW else None),h.db(d,'trips/T2').get('pv'))
    d.click('[data-paid=T3]:not([data-by])');d.wait_for_timeout(500);ck('استلم نقد',h.db(d,'trips/T3').get('pv')==('c' if NEW else None))
    hm=d.inner_text('#v');ck('راحت من الواجهة',d.locator('.sqg').count()==0 and '✓ استلمت' not in hm,hm[:300]);d.screenshot(path='/tmp/f1.png')
    d.click('[data-nav=past]');d.wait_for_timeout(900);v=d.inner_text('#v');ck('موجودة بالسجل','أجور اليوم المستلمة' in v and '١٢٬٠٠٠' in v and v.count('✓')>=3,v[:500]);d.screenshot(path='/tmp/f2.png')
    a=h.page('a');a.click('.mg [data-sec=rep]');a.wait_for_timeout(1200);x=a.inner_text('#v');print(x[:900]);a.screenshot(path='/tmp/o3.png',full_page=True);ck('العرض',wide(c)<=390 and wide(d)<=390);end()
