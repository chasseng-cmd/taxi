from h import *
import re
# نسخة المتجر: ولا صفحة بيها تحويل بين الناس أو سلفة أو دولاب. والموقع يبقى مثل ما هو
S='/tmp/p202_';I=lambda k:'u'+ph[k]
BAD=re.compile(r'لشخص ثاني|حوّله? لأي شخص|تحوّل لأي|أحوّل|يحوّل لمنو|تحويل رصيد|تحويل ودفع|تهدي|اهدي|إهداء|سلفة|السلفة|تستلف|استلف|دولاب|لفة ببلاش|لغيري')
s=(open(APP+'app.js',encoding='utf8').read()+open(APP+'admin.js',encoding='utf8').read());i=s.find(' wal:()=>walPg()');j=s.rfind('\nconst ',0,i);k=s.find('function goPg(',i)
PG=sorted(set(re.findall(r"[,{\n ]([a-zA-Z0-9]{2,6}):\(\)=>",s[j:k]))|{'pay2','bar','stm','upn','pcr','snd','treat','acc','loan','win','ad','past','log','notif'})
WD=re.compile(r'سحب أموال|سحب النقاط|تسحبها فلوس|السحب فلوس|اسحبه|استلام الأرباح|تسحبها')
def walk(g,R=BAD):
    r={}
    for p in ['home']+PG:
        if p=='home':g.evaluate("document.querySelector('[data-nav=home]')?.click()")
        else:g.evaluate("p=>{document.querySelector('#zz')?.remove();const b=document.createElement('button');b.id='zz';b.dataset.pg=p;document.querySelector('#v').append(b);b.click()}",p)
        g.wait_for_timeout(260);t=g.evaluate("[...document.querySelectorAll('body *')].filter(e=>!['SCRIPT','STYLE'].includes(e.tagName)).flatMap(e=>[...e.childNodes].filter(n=>n.nodeType===3).map(n=>n.data)).join('\\n')");m=R.findall(t)
        if m:r[p]=sorted(set(m))
    return r
def mk():
    db=seed(plan=85,tcOn=True,crOn=True,cbOn=True,cards=True,wa='07800000000',pays=[{'n':'زين كاش','a':'07800000000'}],mvo={'pp':False},whNV=7,rate={'whN':10,'lnM':5000,'lnN':10,'mvD':25000,'dsM':100,'ptF':20,'whK':40,'whP':100})
    db['users/'+I('c')].update(cb=20000,bal=8000);db['users/'+I('d')].update(bal=9000);db['drivers/'+I('d')].update(nt=12,cr=3000)
    for k,n in(('c','12345678'),('d','90817263'),('m','55512340')):db['dc/'+n]={'u':I(k),'nm':'نور' if k=='c' else 'أبو علي' if k=='d' else 'مهند','r':'d' if k=='d' else 'c'};db['upin/'+I(k)]={'c':'5678','n':0,'g':'','by':'','at':TS(1),'tr':''}
    return db
def cfg(h,g):return h.db(g,'config/main')
def scan(g,n):
    g.evaluate("()=>{document.querySelector('#zz')?.remove();const b=document.createElement('button');b.id='zz';b.dataset.tz='br:num|';document.querySelector('#v').append(b);b.click()}");g.wait_for_selector('#brcn');g.fill('#brcn',n);g.click('#brc .main');g.wait_for_timeout(600)
with P() as p:
    # الموقع: موجودات كلهن
    h=H(p,mk());c=h.page('c');w0=walk(c);d=h.page('d');w1=walk(d);A=' '.join(sum(w0.values(),[])+sum(w1.values(),[]));ck('الموقع: بعدهن موجودات',all(x in A for x in('تحويل رصيد','اهدي','دولاب','سلفة')),(w0,w1));ck('الموقع: مو نسخة متجر',c.evaluate("!sessionStorage.play&&!localStorage.play"));scan(c,'55512340');ck('الموقع: التحويل يشتغل',c.locator('#brsv').count()==1,toast(c));h.b.close()
    # المتجر
    h=H(p,mk());g=h.x.new_page();g.goto('https://app.test/?app=play');g.wait_for_timeout(800);ck('الرابط يفتح نسخة المتجر',g.evaluate("sessionStorage.play==='1'&&localStorage.play==='1'"));t=g.inner_text('body');ck('قبل الدخول',not BAD.search(t),BAD.findall(t));g.goto('https://app.test/');g.wait_for_timeout(600);ck('يبقى بعد التحديث',g.evaluate("sessionStorage.play==='1'"));g.close()
    x=h.page('c');ck('نافذة عادية بنفس الموبايل: موقع',x.evaluate("document.querySelector('[data-nav=acc]').click(),1") and (x.wait_for_timeout(400) or (x.click('.wlc'),x.wait_for_timeout(400),x.locator('#v [data-pg=snd]').count()==1)[2]));x.close()
    h.x.add_init_script("sessionStorage.play='1'")
    c=h.page('c');q=walk(c);ck('الزبونة: ولا كلمة بـ%d صفحة'%len(PG),not q,q);d=h.page('d');q=walk(d);ck('السائق: ولا كلمة',not q,q)
    for g,k in((c,'c'),(d,'d')):
        g.evaluate("document.querySelector('[data-nav=acc]').click()");g.wait_for_timeout(500);ck(k+' بطاقة المحفظة',g.locator('.wlc').count()==1);g.evaluate('scrollTo(0,0)');g.screenshot(path=S+k+'acc.png');g.locator('#v [data-pg=wal]').first.click();g.wait_for_timeout(900);g.screenshot(path=S+k+'wal.png',full_page=True);g.click('#v [data-pg=chg]');g.wait_for_timeout(400);ck(k+' محفظة: شحن وكيل باقي',g.locator('[data-pg=agp]').count()>0);ck(k+' عرض',wide(g)<=390)
    b=h.db(c,'users/'+I('c'))['cb'];scan(c,'55512340');ck('مسح باركود شخص: ما يحول',c.locator('#brsv').count()==0 and 'مو سائق رحلتك' in toast(c),toast(c));scan(d,'55512340');ck('السائق يمسح شخص: ما يحول',d.locator('#brsv').count()==0 and 'ماكو أجرة' in toast(d),toast(d));ck('الرصيد مثل ما هو',h.db(c,'users/'+I('c'))['cb']==b)
    c.evaluate("()=>{const b=document.createElement('button');b.dataset.tz='br:go|pay2p';document.querySelector('#v').append(b);b.click()}");c.wait_for_timeout(300);ck('اهدي نقاط: مسدود','اهدي نقاط' not in c.inner_text('#v'))
    # الأجرة تندفع بالباركود
    h.put(c,'trips/T2',{'cust':I('c'),'custName':'نور حسين','custG':'f','from':{'n':'حي الأمير','at':[32.03,44.36]},'to':{'n':'حي السعد','at':[32.02,44.35]},'note':'','fare':4000,'label':'','pay':'c','paid':'cash','want':'','kind':'s','status':'done','offer':I('d'),'tried':[],'code':'1234','msgs':[],'drv':{'name':'أبو علي','phone':ph['d'],'plate':'نجف ١١١٢٢','car':'ك','fem':False,'payTo':''},'dloc':None,'rate':0,'created':TS(now()),'com':15,'comp':False});c.wait_for_timeout(700);c.evaluate("document.querySelector('[data-nav=home]')?.click()");c.wait_for_timeout(300);t=c.inner_text('body');ck('شاشة الرحلة',not BAD.search(t),BAD.findall(t));cr=h.db(c,'drivers/'+I('d'))['cr'];scan(c,'90817263');c.fill('#brpp','5678');c.click('#brp .main');c.wait_for_timeout(900);ck('دفع أجرة السائق يشتغل',h.db(c,'trips/T2')['paid']=='ok' and h.db(c,'drivers/'+I('d'))['cr']==cr+4000,toast(c));ck('شاشة الدفع: كلمة الدفع','تم الدفع' in c.inner_text('#v') and not BAD.search(c.inner_text('#v')))
    # الزبونة ما تسحب، وطلب قديم من الموقع يبقى ظاهر. السائق يسحب
    q=walk(c,WD);q.pop('dtips',0);ck('الزبونة: ولا كلمة سحب',not q,q);ck('السائق: السحب موجود','سحب أموال' in str(walk(d,WD)))
    c.evaluate("document.querySelector('[data-nav=acc]').click()");c.wait_for_timeout(300);c.locator('[data-pg=prof]').first.click();c.wait_for_timeout(300);c.click('[data-a=delask]');c.wait_for_timeout(900);ck('حذف الحساب: يدلها على الدعم','راسلي الإدارة' in c.inner_text('#v'),c.inner_text('#v')[:300])
    h.put(c,'support/'+I('c'),{'name':'نور','phone':ph['c'],'open':True,'seen':True,'msgs':[{'w':'u','t':'💸 سحب 5000 دينار. الحساب: زين كاش 07800000000','k':now()}]});c.wait_for_timeout(500);c.evaluate("()=>{const b=document.createElement('button');b.dataset.pg='wd';document.querySelector('#v').append(b);b.click()}");c.wait_for_timeout(400);ck('طلب قديم يبقى ظاهر','طلب سحب' in c.inner_text('#v'));h.put(c,'support/'+I('c'),{'msgs':[]})
    # عليه سلفة من الموقع: يشوفها ويسددها
    h.put(c,'drivers/'+I('d'),{'ln':2000});d.wait_for_timeout(500);d.evaluate("document.querySelector('[data-nav=acc]').click()");d.wait_for_timeout(200);d.locator('#v [data-pg=wal]').first.click();d.wait_for_timeout(500);ck('سلفة قديمة من الموقع تبقى واضحة','عليك' in d.inner_text('#v'));h.put(c,'drivers/'+I('d'),{'ln':0})
    # الإدارة من نسخة المتجر ما تخرب إعدادات الموقع، والزرين يشتغلون كل واحد لوحده
    a=h.page('a');a.wait_for_timeout(600);ck('الإدارة: ماكو أقسام',a.locator('[data-sec=loan],[data-sec=prize]').count()==0)
    def same(y):return y['rate']['whN']==10 and y['rate']['lnM']==5000 and y['whNV']==7 and y['mvo']=={'pp':False}
    a.click('.mg [data-sec=net]');a.wait_for_timeout(700);e=a.locator('[data-rate=loyV]').first;e.fill('3500');e.evaluate("e=>e.dispatchEvent(new Event('change',{bubbles:true}))");a.wait_for_timeout(500);y=cfg(h,a);ck('انحفظ التغيير',y['rate']['loyV']==3500,toast(a));ck('إعدادات الموقع ما تغيرت',same(y),y)
    a.click('[data-nav=hub]');a.wait_for_timeout(300);t=a.inner_text('.mg [data-sec=gpl]');ck('سطر نسخة گوگل: مطفيات','السحب مطفي، التحويل مطفي' in t,t);a.evaluate('scrollTo(0,0)');a.click('.mg [data-sec=gpl]');a.wait_for_timeout(500);t=a.inner_text('#v');ck('زرين بس وبدون تذكير',a.locator('[data-gpl]').count()==2 and 'استمار' not in t and 'توقف' not in t,t);a.screenshot(path=S+'gpl.png')
    def sq(g):g.evaluate("document.querySelector('[data-nav=acc]').click()");g.wait_for_timeout(300);g.click('.wlc');g.wait_for_timeout(500);return [g.locator('#v [data-pg=%s]'%x).count() for x in('chg','wd','snd')]
    ck('من البداية',sq(c)==[1,0,0] and sq(d)==[1,1,0],(sq(c),sq(d)))
    a.click('[data-gpl=wd]');a.wait_for_timeout(600);y=cfg(h,a);ck('زر السحب',y['gpl']=={'wd':True} and same(y) and sq(c)==[1,1,0] and sq(d)==[1,1,0],(y.get('gpl'),sq(c),sq(d),toast(a)))
    a.click('[data-gpl=mv]');a.wait_for_timeout(600);y=cfg(h,a);ck('زر التحويل',y['gpl']=={'wd':True,'mv':True} and same(y) and sq(c)==[1,1,1] and sq(d)==[1,1,1],(y.get('gpl'),sq(c),y.get('mvo')));scan(c,'55512340');ck('التحويل اشتغل',c.locator('#brsv').count()==1,toast(c));sq(c);c.click('#v [data-pg=gft]');c.click('[data-tz="br:num|p"]');c.wait_for_timeout(300);c.fill('#brcn','55512340');c.click('#brc .main');c.wait_for_timeout(500);ck('إيقاف الموقع يبقى ماشي هنا',('متوقف من الإدارة' in toast(c) or 'مو سائق رحلتك' in toast(c)) and c.locator('#brsv').count()==0,toast(c));a.screenshot(path=S+'gpl2.png')
    q=walk(c);ck('السلفة والدولاب يبقن مطفيات',not re.search('دولاب|سلفة|تستلف',str(q)),q)
    a.click('[data-gpl=wd]');a.wait_for_timeout(600);ck('سحب مطفي وتحويل شغال',sq(c)==[1,0,1] and sq(d)==[1,1,1],(sq(c),sq(d)));a.click('[data-gpl=mv]');a.wait_for_timeout(600);y=cfg(h,a);ck('رجعن مطفيات',sq(c)==[1,0,0] and same(y),(sq(c),y.get('mvo')));ck('عرض',wide(a)<=390 and wide(c)<=390);h.b.close()
    # من إدارة الموقع: الزر يغير نسخة المتجر بس
    h=H(p,mk());a=h.page('a');a.wait_for_timeout(500);ck('إدارة الموقع: بعدهن الأقسام',a.locator('.mg [data-sec=loan]').count()==1 and a.locator('.mg [data-sec=prize]').count()==1);a.click('.mg [data-sec=gpl]');a.wait_for_timeout(400);a.click('[data-gpl=mv]');a.wait_for_timeout(500);y=cfg(h,a);ck('الموقع: الزر ينحفظ',y['gpl']=={'mv':True} and same(y));a.click('[data-gpl=mv]');a.wait_for_timeout(400);c=h.page('c');ck('الموقع ما يتأثر',sq(c)==[1,1,1],sq(c));h.b.close()
    # نفس الموبايل: تطبيق مثبت على أندرويد يبقى نسخة متجر حتى إذا انفتح من إشعار
    for ua,sm,w in(('Mozilla/5.0 (Linux; Android 14) Chrome/130 Mobile',True,0),('Mozilla/5.0 (Linux; Android 14) Chrome/130 Mobile',False,1),('Mozilla/5.0 (iPhone)',True,1)):
        h=H(p,mk());h.x.add_init_script("Object.defineProperty(navigator,'userAgent',{get:()=>%r});localStorage.play='1';%s"%(ua,"const m=matchMedia.bind(window);window.matchMedia=q=>q.includes('standalone')?{matches:true,addEventListener(){},addListener(){}}:m(q)" if sm else ''));c=h.page('c');c.evaluate("document.querySelector('[data-nav=acc]').click()");c.wait_for_timeout(300);c.click('.wlc');c.wait_for_timeout(400);ck(f'{ua[13:27]} مثبت={sm}',c.locator('#v [data-pg=snd]').count()==w);h.b.close()
    # آيفون: ماكو نسخة گوگل للآيفون، فالعلامة ما تبقى بعد الرجوع للرابط العادي
    h=H(p,mk());h.x.add_init_script("Object.defineProperty(navigator,'userAgent',{get:()=>'Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) Safari/604.1'});sessionStorage.u='%s'"%I('c'));g=h.x.new_page();g.goto('https://app.test/?app=play');g.wait_for_timeout(1500);g.goto('https://app.test/');g.wait_for_timeout(1500);ck('آيفون: الرابط العادي يرجع موقع',sq(g)==[1,1,1],sq(g));h.b.close()
    end()
