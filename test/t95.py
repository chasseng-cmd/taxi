from h import *
N=lambda k:'u'+ph[k];OLD=bool(os.environ.get('RULES'))
with P() as p:
    db=seed(plan=85,pin2=False)
    def T(**x):return {'cust':N('m'),'custName':'مهند','custG':'m','from':{'n':'حي الأمير','at':[32.0305,44.3655],'a':'','ap':False},'to':{'n':'حي السعد','at':[32.004,44.327],'a':'','ap':False},'note':'','fare':4000,'label':'','pay':'c','paid':'cash','want':'','kind':'s','status':'acc','offer':N('d'),'tried':[],'code':'1234','msgs':[],'drv':{'name':'أبو علي','phone':ph['d'],'plate':'نجف ١١١٢٢','car':'كورولا صفراء','fem':False,'payTo':''},'dloc':None,'rate':0,'created':TS(now()),'com':15,'comp':False,**x}
    db['trips/T1']=T();h=H(p,db);d=h.page('d');c=h.page('m','#v .trk');d.wait_for_timeout(1500);g=lambda:h.db(d,'trips/T1')
    ck('ماكو ويز بالخارطة',True);c.bring_to_front()
    d.click('[data-step=here]');c.wait_for_timeout(900)
    if OLD:
        ck('القديم: ماكو شاشة',c.locator('#arv').count()==0);ck('القديم: الرمز',d.locator('#pinv').count()==1 and c.locator('.pinb').count()==1);d.fill('#pinv','1234');end();raise SystemExit
    ck('شاشة الوصول',c.locator('#arv').count()==1 and 'أبو علي' in c.inner_text('#arv'));c.screenshot(path='/tmp/w1.png');ck('بدون رمز',c.locator('.pinb').count()==0 and d.locator('#pinv').count()==0);ck('السائق ينتظر','يرن' in d.inner_text('#v'));d.screenshot(path='/tmp/w2.png',full_page=True)
    c.click('#arv [data-a=ak]');c.wait_for_timeout(700);ck('انضغط جاي',g().get('ak')==True and c.locator('#arv').count()==0);ck('السائق عرف','جاي' in toast(d),toast(d));d.screenshot(path='/tmp/w3.png',full_page=True);c.screenshot(path='/tmp/w4.png',full_page=True)
    d.click('[data-step=ride]');d.wait_for_timeout(900);ck('بدت',g()['status']=='ride' and 'sr' in g(),toast(d));c.wait_for_timeout(600);ck('زر مو بالسيارة',c.locator('#inq [data-a=inn0]').count()==1);c.screenshot(path='/tmp/w5.png',full_page=True)
    c.click('#inq [data-a=inn0]');c.wait_for_timeout(900);ck('رجعت',g()['status']=='here' and g()['ak']==False,toast(c));ck('السائق وصله','مو بالسيارة' in toast(d),toast(d));ck('الشاشة ترن من جديد',c.locator('#arv').count()==1)
    c.click('#arv [data-a=ak]');c.wait_for_timeout(500);d.click('[data-step=ride]');d.wait_for_timeout(700);ck('بدت مرة ثانية',g()['status']=='ride')
    h.put(d,'trips/T1',{'sr':TS(now()-200000)});c.wait_for_timeout(800);ck('السؤال ثابت بعد ٣ دقايق',c.locator('#inq').count()==1);c.click('#inq [data-a=inn1]');c.wait_for_timeout(600);ck('راح بعد نعم',c.locator('#inq').count()==0);d.click('[data-step=done]');d.wait_for_timeout(700);ck('خلصت',g()['status']=='done')
    # مدفوعة مقدماً
    db=seed(plan=85,pin2=False);db['trips/T1']=T(status='here',pay='w',paid='ok',wl=4000);db['pins/T1']={'c':'7777','u':N('m')};h=H(p,db);d=h.page('d');c=h.page('m','#v .trk');d.wait_for_timeout(1200);d.click('[data-step=ride]');d.wait_for_timeout(500);ck('مدفوعة: ما تبدي بدون جاي',h.db(d,'trips/T1')['status']=='here' and 'مدفوعة' in toast(d),toast(d));c.click('#arv [data-a=ak]');c.wait_for_timeout(600);d.click('[data-step=ride]');d.wait_for_timeout(700);ck('مدفوعة: بدت',h.db(d,'trips/T1')['status']=='ride',toast(d));ck('العرض',wide(c)<=390 and wide(d)<=390);end()
