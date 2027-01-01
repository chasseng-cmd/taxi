from h import *
import random
N=lambda k:'u'+ph[k]
with P() as p:
    db=seed(plan=85,tcOn=True,rate={'dsM':100,'ptF':20,'wd':10000,'mvD':25000,'whN':10,'whV':250,'whK':40,'whR':0,'whG':0,'whM':50000})
    db['users/'+N('c')].update(cb=10000,cd=1000,bal=2000);db['users/'+N('m')].update(cb=0);db['agents/'+N('g')]={'nm':'أبو الدكان','ph':ph['g'],'bal':100000,'on':True,'lx':'','shop':'م','pl':'ن'}
    db['tc/22223333']={'ser':'M01-001','k':'p','st':'on','u':'','at':TS(now())};db['tcm/22223333']={'bal':0,'lx':''};db['tcp/22223333']={'c':'5555','nm':'','ph':'','n':0,'g':'','by':'','at':TS(0)}
    h=H(p,db);a=h.page('a');a.click('.mg [data-sec=secu]');a.wait_for_timeout(300);a.click('[data-a=audit]');a.wait_for_timeout(800);a.close();c=h.page('c');c.wait_for_timeout(700);U=lambda k:h.db(c,'users/'+N(k))
    ck('اندمج الرصيد',U('c')['cb']==11000 and U('c')['cd']==0,U('c'))
    c.click('[data-nav=acc]');c.wait_for_timeout(400);c.screenshot(path='/tmp/b1.png',full_page=True);c.click('.wlc');c.click('#v [data-pg=snd]');c.click('#v [data-pg=bar]');c.wait_for_timeout(1500);ck('الباركود',c.locator('.dqr').count()==1,c.inner_text('#v')[:200]);c.screenshot(path='/tmp/b2.png',full_page=True)
    def pin(g,n='2580'):
        g.wait_for_selector('#brn');g.fill('#brn1',n);g.fill('#brn2',n);g.fill('#brnp','secret1');g.click('#brn .main');g.wait_for_timeout(500)
    c.click('[data-nav=home]');c.wait_for_timeout(300);c.click('[data-nav=acc]');c.click('[data-tz="br:go|upn"]');c.wait_for_selector('#brn');c.screenshot(path='/tmp/b3.png');c.fill('#brn1','2580');c.fill('#brn2','2580');c.fill('#brnp','bad');c.click('#brn .main');c.wait_for_timeout(300);ck('كلمة دخول غلط','مو صحيحة' in toast(c),toast(c));pin(c);ck('انحفظ الرقم',h.db(c,'upin/'+N('c'))['c']=='2580',toast(c))
    m=h.page('m');wpg(m,'snd>bar');m.wait_for_timeout(1500);code=lambda k:[a.split('/')[1] for a,b in h.db(c).items() if a.startswith('dc/') and b['u']==N(k)][0]
    def scan(g,i):
        if not g.locator('#brcn').count():wpg(g,'snd');g.click('[data-tz="br:num|"]')
        g.wait_for_selector('#brcn');g.fill('#brcn',i);g.click('#brc .main');g.wait_for_timeout(400)
    scan(c,code('m'));ck('طلع الاسم','مهند' in c.inner_text('#v'),c.inner_text('#v')[:200]);c.screenshot(path='/tmp/b4.png');c.fill('#brsv','3000');c.click('#brs .main');c.wait_for_selector('#brpp');c.screenshot(path='/tmp/b5.png');c.fill('#brpp','1111');c.click('#brp .main');c.wait_for_timeout(500);ck('رقم غلط','غلط' in toast(c),toast(c));ck('ما انخصم',U('c')['cb']==11000)
    c.fill('#brpp','2580');c.click('#brp .main');c.wait_for_timeout(600);ck('تحول',U('c')['cb']==8000 and U('m')['cb']==3000,(U('c')['cb'],U('m')['cb'],toast(c)));c.screenshot(path='/tmp/b6.png');m.wait_for_timeout(400);ck('وصله خبر',m.locator('#brg').count()==1 and 'وصلك' in m.inner_text('#brg'));m.screenshot(path='/tmp/b7.png');m.click('#brg button')
    wpg(c,'gft');c.click('[data-tz="br:num|p"]');c.wait_for_timeout(500);c.fill('#brcn',code('m'));c.click('#brc .main');c.wait_for_timeout(700);c.fill('#brsv','500');c.click('#brs .main');c.fill('#brpp','2580');c.click('#brp .main');c.wait_for_timeout(500);ck('نقاط',U('c')['bal']==1500 and U('m')['bal']==500,toast(c));m.click('#brg button')
    # حد اليوم
    h.put(c,'users/'+N('c'),{'cb':40000});c.wait_for_timeout(200);c.click('[data-a=back]');scan(c,code('m'));c.fill('#brsv','24000');c.click('#brs .main');c.fill('#brpp','2580');c.click('#brp .main');c.wait_for_timeout(400);ck('حد اليوم','حد اليوم' in toast(c),toast(c));c.click('[data-tz="br:x|"]')
    # ربط كارت ورقي
    scan(c,'22223333');c.wait_for_selector('#brlp');c.fill('#brlp','8642');c.fill('#brlq','8642');c.click('#brl .main');c.wait_for_timeout(700);ck('ارتبط الكارت',h.db(c,'tc/22223333')['u']==N('c'),toast(c))
    # السائق
    T=lambda i,**x:{'cust':N('c'),'custName':'نور حسين','custG':'f','from':{'n':'حي الأمير','at':[32.03,44.36]},'to':{'n':'حي السعد','at':[32.02,44.35]},'note':'','fare':4000,'label':'','pay':'c','paid':'cash','want':'','kind':'s','status':'done','offer':N('d'),'tried':[],'code':'1234','msgs':[],'drv':{'name':'أبو علي','phone':ph['d'],'plate':'نجف ١١١٢٢','car':'ك','fem':False,'payTo':''},'dloc':None,'rate':0,'created':TS(now()),'com':15,'comp':False,**x}
    h.put(c,'trips/T1',T(1));d=h.page('d');d.wait_for_timeout(500);d.screenshot(path='/tmp/b8.png',full_page=True);b0=U('c')['cb'];cr=h.db(c,'drivers/'+N('d'))['cr'];ck('مربعات الأجرة',d.locator('[data-nc="T1|c"]').count()==1);wpin(d,'T1');d.wait_for_selector('#brdp');d.screenshot(path='/tmp/b9.png');d.fill('#brdp','9999');d.click('#brd .main');d.wait_for_timeout(400);ck('غلط على موبايل السائق','غلط' in toast(d),toast(d));d.fill('#brdp','2580');d.click('#brd .main');d.wait_for_timeout(700)
    ck('اندفعت بالرقم السري',U('c')['cb']==b0-4000 and h.db(c,'drivers/'+N('d'))['cr']==cr+4000,(U('c')['cb'],toast(d)));ck('الرحلة مدفوعة',h.db(c,'trips/T1')['paid']=='ok');c.wait_for_timeout(300);ck('الزبونة وصلها خبر',c.locator('#brg').count()==1);c.click('#brg button')
    # الزبون يمسح السائق
    h.put(c,'trips/T1',{'status':'closed'});h.put(c,'trips/T2',T(2));c.wait_for_timeout(500);d.click('[data-a=back]');wpg(d,'snd>bar');d.wait_for_timeout(1500);c.click('[data-nav=home]') if c.locator('[data-nav=home]').is_visible() else 0;c.wait_for_timeout(300);c.screenshot(path='/tmp/b10.png',full_page=True);ck('زر الدفع من الرصيد',c.locator('[data-tz="br:fare|"]').count()==1);scan(c,code('d'));ck('المبلغ وحده','٤٬٠٠٠' in c.inner_text('#v') and c.locator('#brpp').count()==1,c.inner_text('#v')[:200]);c.fill('#brpp','2580');c.click('#brp .main');c.wait_for_timeout(900);ck('وصلت للسائق',h.db(c,'drivers/'+N('d'))['cr']==cr+8000 and h.db(c,'trips/T2')['paid']=='ok',toast(d))
    # الباقي، وسائق لسائق
    wpg(d,'snd');d.click('[data-tz="br:num|"]');pin(d,'7391');scan(d,code('m'));ck('تحويل لزبون','عمولة' in d.inner_text('#v'));d.fill('#brsv','1000');d.click('#brs .main');d.fill('#brpp','7391');d.click('#brp .main');d.wait_for_timeout(500);ck('وصل الباقي',U('m')['cb']==4000,toast(d));e=h.page('d2');wpg(e,'snd>bar');e.wait_for_timeout(1500);d.click('[data-a=back]');scan(d,code('d2'));d.fill('#brsv','2000');d.click('#brs .main');d.fill('#brpp','7391');d.click('#brp .main');d.wait_for_timeout(500);ck('سائق لسائق',h.db(c,'drivers/'+N('d2'))['cr']==22000,toast(d))
    d.click('[data-a=back]');wpg(d,'mov');d.wait_for_timeout(700);ck('كشف السائق','إلى مهند' in d.inner_text('#v'),d.inner_text('#v')[:400]);d.screenshot(path='/tmp/b11.png',full_page=True);d.locator('[data-tz^="br:prob"]').first.click();d.wait_for_timeout(400);ck('مشكلة بعملية','🧾' in json.dumps(h.db(d,'support/'+N('d')),ensure_ascii=False))
    # الوكيل
    g=h.page('g');g.click('[data-nav=tag]');g.wait_for_timeout(400);agn(g,code('m'));(g.wait_for_timeout(500),g.locator('#tzn button').count() and g.click('#tzn button'));g.wait_for_timeout(600);pin(g,'8642');g.wait_for_timeout(300)
    if not g.locator('#tzdv').count():agn(g,code('m'));(g.wait_for_timeout(500),g.locator('#tzn button').count() and g.click('#tzn button'));g.wait_for_timeout(600)
    ck('شحن زبون','الزبون مهند' in g.inner_text('#v'),g.inner_text('#v')[:200]);g.fill('#tzdv','5000');g.fill('#tzdp','8642');g.screenshot(path='/tmp/b12.png');g.click('#tzd .main');g.wait_for_timeout(600);ck('انشحن وربح ١٠٠',U('m')['cb']==9000 and h.db(c,'agents/'+N('g'))['bal']==95100,toast(g));agn(g,'22223333');g.wait_for_timeout(600);ck('الكارت الورقي نفس الحساب','نور' in g.inner_text('#v'));g.fill('#tzdv','5000');g.fill('#tzdp','8642');x=U('c')['cb'];g.click('#tzd .main');g.wait_for_timeout(600);ck('انشحنت من الورقي',U('c')['cb']==x+5000,toast(g))
    agn(g,code('d2'));(g.wait_for_timeout(500),g.locator('#tzn button').count() and g.click('#tzn button'));g.wait_for_timeout(500);g.fill('#tzdv','5000');g.fill('#tzdp','8642');g.click('#tzd .main');g.wait_for_timeout(600);ck('شحن سائق وربح ٢٥٠',h.db(c,'drivers/'+N('d2'))['cr']==27000,toast(g))
    # نفاذ المحاولات
    m.click('#brg button') if m.locator('#brg').count() else 0
    a=h.page('a');a.wait_for_timeout(500);adz(a,{'sec':'cdv'});a.wait_for_timeout(800);ck('التحويلات بالإدارة','آخر التحويلات' in a.inner_text('#v'));a.screenshot(path='/tmp/b13.png',full_page=True);n=U('m')['cb'];a.locator('[data-tz^="br:rb"]').last.click();a.wait_for_timeout(500);ck('إرجاع',U('m')['cb']==n-3000,toast(a));a.click('[data-tz="br:sw|cc"]');a.wait_for_timeout(300);ck('إطفاء نوع',h.db(a,'config/main')['mvo']['cc'] is False)
    a.click('[data-nav=hub]');a.click('.mg [data-sec=cost]');a.wait_for_timeout(900);a.screenshot(path='/tmp/b14.png',full_page=True);ck('كلفة النقاط','ربحك هذا الشهر' in a.inner_text('#v'),a.inner_text('#v')[:200])
    a.click('[data-nav=hub]');a.click('.mg [data-sec=secu]');a.wait_for_timeout(300);a.click('[data-a=audit]');a.wait_for_timeout(900);t=a.inner_text('#v');open('/tmp/aud.txt','w').write(t);a.screenshot(path='/tmp/b15.png',full_page=True)
    for z in(a,c,d,m,g):ck('العرض',wide(z)<=390,wide(z))
    end()
