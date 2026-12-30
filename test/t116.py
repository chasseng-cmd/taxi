from h import *
N=lambda k:'u'+ph[k]
with P() as p:
    db=seed(plan=85,tcOn=True)
    for i,b in(('22223333',0),('44445555',0)):
        db['tc/'+i]={'ser':'M01-00'+i[0],'k':'g','st':'on','u':'','at':TS(now())};db['tcm/'+i]={'bal':b,'lx':''};db['tcp/'+i]={'c':'5555','nm':'','ph':'','n':0,'g':'','by':'','at':TS(0)}
    h=H(p,db);c=h.page('c');U=lambda k:h.db(c,'users/'+N(k))
    def go(g,i):
        g.click('[data-nav=home]');g.wait_for_timeout(150);g.click('[data-nav=acc]');g.locator('.mg [data-tz="br:go|pcr"]').click();g.wait_for_timeout(200);g.click('[data-tz="br:lk0|"]');g.fill('#brkn',i);g.click('#brk button');g.wait_for_timeout(500)
    def pn(g,a,b=None):g.fill('#brlp',a);g.fill('#brlq',b or a);g.click('#brl .main');g.wait_for_timeout(700)
    h.put(c,'users/'+N('c'),{'cb':20000});go(c,'2222 3333');c.screenshot(path='/tmp/k2.png');pn(c,'2468','2469');ck('ما يتطابقون','يتطابقون' in toast(c));pn(c,'1111');ck('سهل','سهل' in toast(c));pn(c,'2468');ck('صار باسمها',h.db(c,'tc/22223333')['u']==N('c') and h.db(c,'tcp/22223333')['c']=='2468',toast(c));c.wait_for_timeout(4500);c.screenshot(path='/tmp/k3.png',full_page=True)
    m=h.page('m');go(m,'22223333');ck('غيره ما يثبته','شخص ثاني' in toast(m) and m.locator('#brlp').count()==0,toast(m))
    # رحلة مهند، ويدفع بكارت نور
    T=lambda k:{'cust':N(k),'custName':'مهند علي','custG':'m','from':{'n':'حي الأمير','at':[32.03,44.36]},'to':{'n':'حي السعد','at':[32.02,44.35]},'note':'','fare':4000,'label':'','pay':'c','paid':'cash','want':'','kind':'s','status':'done','offer':N('d'),'tried':[],'code':'1234','msgs':[],'drv':{'name':'أبو علي','phone':ph['d'],'plate':'نجف ١١١٢٢','car':'ك','fem':False,'payTo':''},'dloc':None,'rate':0,'created':TS(now()),'com':15,'comp':False}
    h.put(c,'trips/T1',T('m'));d=h.page('d');d.wait_for_timeout(700);cr=lambda:h.db(d,'drivers/'+N('d'))['cr'];r0=cr()
    d.click('[data-tz="pay|T1"]');d.wait_for_selector('#tznn');d.screenshot(path='/tmp/k1.png');d.fill('#tznn','22223333');d.wait_for_selector('#brdp');d.wait_for_timeout(300);d.screenshot(path='/tmp/k4.png');d.fill('#brdp','1357');d.click('#brd .main');d.wait_for_timeout(500);ck('رقم غلط','غلط' in toast(d) and U('c')['cb']==20000,toast(d))
    d.fill('#brdp','2468');d.click('#brd .main');d.wait_for_timeout(800);ck('اندفعت من رصيد صاحبة الكارت',U('c')['cb']==16000 and cr()==r0+4000 and h.db(d,'trips/T1')['paid']=='ok',(U('c'),cr(),toast(d)));c.wait_for_timeout(300);ck('وصلها خبر','بكارتك' in c.inner_text('#brg'));c.screenshot(path='/tmp/k6.png');c.click('#brg button')
    h.put(c,'trips/T2',{**T('m'),'fare':8000});d.wait_for_timeout(500);d.click('[data-nav=home]');d.wait_for_timeout(300);d.click('[data-tz="pay|T2"]');d.fill('#tznn','22223333');d.wait_for_selector('#brdp');d.fill('#brdp','2468');d.click('#brd .main');d.wait_for_timeout(700);ck('حد اليوم','حد اليوم' in toast(d) and U('c')['cb']==16000,toast(d))
    h.put(c,'trips/T2',{'status':'closed','paid':'ok'})
    # توقفه وتشغله، والإدارة تحدد حده
    c.click('[data-nav=home]');c.wait_for_timeout(200);c.click('[data-nav=acc]');c.locator('.mg [data-tz="br:go|pcr"]').click();c.click('[data-tz="br:pau|22223333"]');c.wait_for_timeout(600);ck('وقفته',h.db(c,'tc/22223333')['st']=='own',toast(c));c.wait_for_timeout(4500);c.screenshot(path='/tmp/k7.png')
    h.put(c,'trips/T3',T('m'));d.wait_for_timeout(500);d.click('[data-nav=home]');d.wait_for_timeout(300);d.click('[data-tz="pay|T3"]');d.fill('#tznn','22223333');d.wait_for_timeout(700);ck('ما يدفع وهو موقف','موقوف' in toast(d) and d.locator('#brdp').count()==0,toast(d))
    c.click('[data-tz="br:pau|22223333"]');c.wait_for_timeout(500);ck('شغلته',h.db(c,'tc/22223333')['st']=='on',toast(c))
    a=h.page('a');a.wait_for_timeout(500);a.locator('[data-sec=tcd]').first.evaluate("e=>e.click()");a.wait_for_timeout(1200);a.locator('[data-tz="opn|22223333"]').click();a.wait_for_selector('#tclm');a.fill('#tclm','30000');a.click('[data-tz="slm|"]');a.wait_for_timeout(700);ck('حد الكارت',h.db(a,'tc/22223333')['lim']==30000,toast(a));a.wait_for_timeout(5500);a.locator('#tclm').evaluate("e=>scrollTo(0,e.getBoundingClientRect().top+scrollY-300)");a.wait_for_timeout(200);a.screenshot(path='/tmp/k8.png')
    h.put(c,'trips/T3',{'fare':12000});d.wait_for_timeout(300);d.click('[data-nav=home]');d.wait_for_timeout(300);d.click('[data-tz="pay|T3"]');d.fill('#tznn','22223333');d.wait_for_selector('#brdp');d.fill('#brdp','2468');d.click('#brd .main');d.wait_for_timeout(800);ck('بالحد الجديد',U('c')['cb']==4000,(U('c'),toast(d)));h.put(c,'users/'+N('c'),{'cb':16000});c.wait_for_timeout(300)
    if c.locator('#brg button').count():c.click('#brg button')
    # سايق يثبت كارت
    go(d,'44445555');pn(d,'8642');ck('سايق يثبت',h.db(d,'tc/44445555')['u']==N('d') and h.db(d,'tc/44445555')['d']==True,toast(d))
    # يغير الرقم، وينطيه لغيره
    c.click('[data-nav=home]');c.wait_for_timeout(200);c.click('[data-nav=acc]');c.locator('.mg [data-tz="br:go|pcr"]').click();c.click('[data-tz="br:lke|22223333"]');pn(c,'9753');ck('تغير',h.db(c,'tcp/22223333')['c']=='9753',toast(c))
    c.click('[data-tz="br:giv|22223333"]');c.wait_for_timeout(600);ck('تخلت عنه',h.db(c,'tc/22223333')['u']=='' and U('c')['cb']==16000,toast(c))
    go(m,'22223333');pn(m,'8642');ck('صار باسم الثاني',h.db(m,'tc/22223333')['u']==N('m') and h.db(m,'tcp/22223333')['c']=='8642',toast(m));end()
