from h import *
N=lambda k:'u'+ph[k]
with P() as p:
    db=seed(plan=85,tcOn=True);A=[('المناذرة','حي الكرامة','cancel','no',6000,'c',0,0),('حي الأمير','حي السعد','closed','ok',4000,'c',1,0),('حي السعد','النجف القديمة','done','cash',3000,'c',2,1),('المناذرة','حي السعد','closed','ok',6000,'m',3,0),('الكوفة','حي السلام','closed','ok',5000,'m',400,0),('الكوفة','حي النصر','search','no',5000,'m',1,0)]
    for i,(f,t,s,pd,v,k,dd,pc) in enumerate(A):db['trips/T%d'%i]={'cust':N(k),'custName':'نور حسين' if k=='c' else 'مهند','custG':'f','from':{'n':f,'a':'قرب المدرسة' if i==1 else '','at':[32.03,44.36]},'to':{'n':t,'at':[32.02,44.35]},'note':'','fare':v,'label':'','pay':'c','paid':pd,'want':'','kind':'s','status':s,'offer':N('d'),'tried':[],'code':'12%02d'%i,'msgs':[],'drv':{'name':'أبو علي','phone':ph['d'],'plate':'نجف ١١١٢٢','car':'كورولا صفراء','fem':False,'payTo':''},'dloc':None,'rate':0,'created':TS(now()-dd*864e5),'com':15,'comp':False,**({'svc':'p','pi':{'w':'مسواك','sn':'','sp':'','rn':'أم علي','rp':'07701234567','by':'r'}} if pc else {})}
    h=H(p,db);h.fold=True;a=h.page('a');a.wait_for_timeout(400);a.screenshot(path='/tmp/f0.png');a.click('.fdb');a.wait_for_selector('#fdq')
    def s(q):
        a.fill('#fdq',q);a.click('#fdf .main');a.wait_for_timeout(700);return a.locator('.trt tr[data-tr]').count()
    for q,n in (('نور',3),('٠٧٧٠٥٥٥٠١٠٣',3),('0770 555 0103',3),('حي السعد',3),('السعد مهند',1),('ملغيه',1),('مسواك',1),('ام علي',1),('امير',1),('كوف',0),('0103',3),('07701234567',1),('11122',4),('١١١٢٢',4),('المدرسه',1),('زززز',0),('12-xx',0)):
        r=s(q);ck(q,r==n or (q in('11122','١١١٢٢') and r==5),r)
    r=s('مهند');ck('كل رحلات الشخص حتى القديمة',r==2,r)
    import datetime;d=datetime.datetime.utcfromtimestamp((now()-400*864e5)/1000+10800);r=s(d.strftime('%y%m%d')+'-1204');ck('رقم رحلة قديمة',r==1,r)
    r=s('نور');ck('الناس',a.locator('text=ناس بهذا البحث').count()==1);a.click('.trt tr[data-tr] >> nth=2');a.wait_for_timeout(200);ck('تفاصيل',a.locator('.tdx').count()==1 and 'أم علي' in a.inner_text('.tdx'));a.screenshot(path='/tmp/f1.png',full_page=True);a.click('[data-fv=p]');a.wait_for_timeout(200);ck('غراض',a.locator('.trt tr[data-tr]').count()==1);a.click('[data-fv=""]');ck('عرض',wide(a)<=390)
    a.click('[data-pdf=fnd]');a.wait_for_selector('a[download]',timeout=30000);ck('PDF','search' in a.get_attribute('a[download]','download'));a.click('[data-a=fdold]');a.wait_for_timeout(600);ck('أقدم','٢٧٠' in a.inner_text('[data-a=fdold]'));end()
