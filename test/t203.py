from h import *
import re
# زر رقم المدير: ينطفي ويختفي من كل مكان، ويرجع من يتشغل. وماكو شي يعلگ بدونه
S='/tmp/p203_';I=lambda k:'u'+ph[k];WN='07812345678';TL='07898765432'
LOC=lambda x:re.sub(r'\D','',x.translate(str.maketrans('٠١٢٣٤٥٦٧٨٩','0123456789')))
def leak(g):
    t=g.evaluate("document.body.outerHTML");t=t.translate(str.maketrans('٠١٢٣٤٥٦٧٨٩','0123456789'));t=re.sub(r'[\s\u200e\u200f\u2066-\u2069-]','',t);return [x for x in('7812345678','7898765432') if x in t]
s=(open(APP+'app.js',encoding='utf8').read()+open(APP+'admin.js',encoding='utf8').read());i=s.find(' wal:()=>walPg()');j=s.rfind('\nconst ',0,i);k=s.find('function goPg(',i)
PG=sorted(set(re.findall(r"[,{\n ]([a-zA-Z0-9]{2,6}):\(\)=>",s[j:k]))|{'bar','stm','acc','prof','top','wd','wal','pts','fpw','safe'})
def go(g,a):g.evaluate("a=>{document.querySelector('#zz')?.remove();const b=document.createElement('button');b.id='zz';Object.assign(b.dataset,a);document.querySelector('#v').append(b);b.click()}",a);g.wait_for_timeout(260)
def walk(g):
    r={}
    for a in [{'nav':'home'}]+[{'pg':p} for p in PG]+[{'a':'sos'},{'a':'support'}]:
        try:go(g,a)
        except Exception as e:continue
        m=leak(g)
        if m:r[str(a)]=m
        if a.get('a') in('sos','support'):go(g,{'a':'back' if a['a']=='sos' else 'supback'})
    return r
def mk(**x):
    db=seed(plan=85,wa=WN,tel=TL,pays=[{'n':'زين كاش','a':'07700000000'}],**x);db['config/pub']={'wa':WN};db['users/'+I('c')].update(cb=20000,bal=20000);db['users/'+I('m')]['ver']=''
    db['support/'+I('c')]={'name':'نور حسين','phone':ph['c'],'role':'c','open':True,'seen':True,'at':TS(now()),'msgs':[{'w':'u','t':'💸 سحب 5000 دينار. الحساب: زين كاش 07700000001','k':now()}]};return db
SW=lambda a,*o:([a.click(f'[data-snw={k}]') for k in o],SV(a))
def SV(a):a.click('#snf .main');a.wait_for_timeout(800)
PR=lambda h,a:{k:v for k,v in (h.db(a,'audit/sup') or {}).items()}
with P() as p:
    h=H(p,mk());g0=h.x.new_page();g0.goto('https://app.test/');g0.evaluate("localStorage.supwa='%s'"%WN);g0.wait_for_timeout(500);g0.click('[data-a=fpw]');g0.wait_for_timeout(700);ck('شغال: نسيت الكلمة واتساب','بالواتساب' in g0.inner_text('#gwa'))
    c=h.page('c');d=h.page('d');w=walk(c);ck('شغال: الرقم يطلع بالدعم والطوارئ',"{'a': 'support'}" in w and "{'a': 'sos'}" in w,w)
    m=h.page('m');ck('شغال: توثيق بالواتساب',m.locator('[data-ver]').count()>=1)
    a=h.page('a');a.wait_for_timeout(500);a.click('.mg [data-sec=set]');a.wait_for_timeout(500);a.evaluate("document.querySelector('#snf').scrollIntoView({block:'center'})");a.screenshot(path=S+'on.png');ck('أول فتح: الاتصال والواتساب شغالات واليوزر فارغ',[a.get_attribute(f'[data-snw={k}]','aria-checked') for k in('tOn','nOn','uOn')]==['true','true','false'] and a.input_value('[data-sn=usr]')=='');b4=h.db(a,'config/main')
    # الإطفاء
    SW(a,'tOn','nOn');y=h.db(a,'config/main');ck('انشال من الإعدادات العامة',y['wa']=='' and y['tel']=='' and y['supOff'] is True and WN not in json.dumps(y) and TL not in json.dumps(y),y.get('wa'));ck('باقي الإعدادات مثل ما هي',all(y[k]==v or k=='rate' and all(y[k][q]==w for q,w in v.items()) for k,v in b4.items() if k not in('wa','tel','fp')),[k for k in b4 if y.get(k)!=b4[k]])
    ck('انشال من الصفحات العامة',h.db(a,'config/pub')=={'wa':''},h.db(a,'config/pub'));ck('محفوظ للمدير',h.db(a,'audit/sup')=={'v':2,'num':WN,'tel':TL,'usr':'','tOn':False,'nOn':False,'uOn':False},h.db(a,'audit/sup'));ck('الزر مطفي والخانات باقية',a.get_attribute('[data-snw=nOn]','aria-checked')=='false' and a.input_value('[data-sn=num]')==WN,toast(a));a.evaluate("document.querySelector('#snf').scrollIntoView({block:'center'})");a.screenshot(path=S+'off.png')
    ck('غيره ما يقرا الرقم',m.evaluate("async()=>{const F=await import('https://www.gstatic.com/firebasejs/13.5.1/firebase-firestore.js');try{await F.getDoc(F.doc(F.getFirestore(),'audit','sup'));return 'READ'}catch(e){return e.code}}")=='permission-denied')
    for n,g in(('الزبونة',c),('السائق',d),('زبون بدون توثيق',m)):
        q=walk(g);ck('مطفي: ولا رقم عند '+n,not q,q)
    go(c,{'a':'support'});ck('الدعم يشتغل',c.locator('#v form').count()>=1 and 'فريق الدعم' not in c.inner_text('#v'));c.screenshot(path=S+'sup.png');go(c,{'a':'supback'});go(c,{'a':'sos'});ck('الطوارئ باقية','911' in c.inner_text('#v') and c.locator('[data-a=sosadm]').count()==1)
    ck('إعلان راسلنا يختفي',c.locator('[data-bn=o_job]').count()==0)
    # نسيت كلمة المرور: موبايل محفوظ بيه الرقم القديم
    g=h.x.new_page();g.goto('https://app.test/');g.wait_for_timeout(500);g.click('[data-a=fpw]');g.wait_for_timeout(700);t=g.inner_text('#v');ck('نسيت الكلمة: إيميل','بالإيميل' in t and 'واتساب' not in t and 'taxi.banat.najaf@gmail.com' in t and not g.evaluate('localStorage.supwa'),t);ck('كوكل موجود',g.locator('[data-a=gin]').count()==1);ck('ولا رقم',not leak(g));g.screenshot(path=S+'fpw.png');g.evaluate("document.querySelector('#gwa').scrollIntoView({block:'end'});scrollBy(0,90)");g.wait_for_timeout(200);g.screenshot(path=S+'fpw2.png')
    g.fill('#gwp','123');g.click('#gwa button');g.wait_for_timeout(200);ck('رقم غلط','07' in toast(g) or '٠٧' in toast(g),toast(g));src=g.evaluate("(async()=>await (await fetch('gauth.js')).text())()");ck('مفتاح الإيميل','mailto:${ML}' in src);g.close()
    go(c,{'pg':'pw'});c.wait_for_timeout(300)
    if c.locator('[data-a=fgt]').count():c.click('[data-a=fgt]');c.wait_for_timeout(800);ck('ناسيها وهو داخل: الدعم',c.locator('#v [data-a=support]').count()==1 and 'واتساب' not in c.inner_text('#v'),c.inner_text('#v')[:300])
    else:ck('زر نسيت وهو داخل',False,c.inner_text('#v')[:200])
    # توثيق بدون واتساب
    go(m,{'nav':'home'});m.wait_for_timeout(300);ck('التوثيق: طلب من التطبيق',m.locator('[data-a=verask]').count()>=1 and m.locator('[data-ver]').count()==0 and 'واتساب' not in m.locator('.box:has([data-a=verask])').first.inner_text());m.evaluate("document.querySelector('[data-a=verask]').scrollIntoView({block:'center'})");m.screenshot(path=S+'ver.png');m.locator('[data-a=verask]').first.click();m.wait_for_timeout(700);ck('وصل الطلب','وصل طلبك' in m.inner_text('#v'),toast(m))
    a.click('[data-nav=hub]') if a.locator('[data-nav=hub]').is_visible() else 0;a.wait_for_timeout(500);a.evaluate("document.querySelectorAll('details').forEach(e=>e.open=true)")
    if not a.locator('[data-verok]').count():go(a,{'sec':'wait'})
    if not a.locator('[data-verok]').count():
        for z in a.evaluate("[...new Set([...document.querySelectorAll('[data-nav]')].map(e=>e.dataset.nav))]"):
            go(a,{'nav':z});a.wait_for_timeout(300)
            if a.locator('[data-verok]').count():break
    ck('المدير يشوف الطلب',a.locator('[data-verok]').count()==1 and 'رقمك مطفي' in a.inner_text('#v'));a.evaluate("document.querySelector('[data-verok]')?.scrollIntoView({block:'center'})");a.screenshot(path=S+'adm.png');a.click('[data-verok]');a.wait_for_timeout(700);ck('توثق',h.db(a,'users/'+I('m'))['ver']==ph['m'],toast(a));m.wait_for_timeout(400);go(m,{'nav':'home'});ck('ما بقى طلب توثيق',m.locator('[data-a=verask]').count()==0)
    # رقم ثاني، والتشغيل
    go(a,{'sec':'set'});a.wait_for_timeout(500);a.fill('[data-sn=num]','07811112222');SV(a);ck('الرقم الجديد ينحفظ وما يطلع',PR(h,a)['num']=='07811112222' and PR(h,a)['tel']==TL and h.db(a,'config/main')['wa']=='',toast(a));a.fill('[data-sn=tel]','')
    SW(a,'nOn');y=h.db(a,'config/main');ck('رجع بالرقم الجديد',y['wa']=='07811112222' and y['tel']=='' and y['supOff'] is False and h.db(a,'config/pub')=={'wa':'07811112222'},(y['wa'],h.db(a,'config/pub'),toast(a)));go(c,{'a':'support'});ck('الزبونة تشوف الجديد','7811112222' in LOC(c.inner_text('#v')) and not leak(c))
    a.fill('[data-sn=num]','');SW(a,'nOn');a.click('[data-snw=nOn]');a.wait_for_timeout(300);ck('ما يتشغل بدون رقم','اكتب الرقم' in toast(a) and h.db(a,'config/main')['supOff'] is True,toast(a));ck('عرض',all(wide(x)<=390 for x in(a,c,m)));h.b.close()
    # الرقم نفسه بطرق الدفع: ينتبه المدير
    db=mk();db['config/main']['pays']=[{'n':'زين كاش','a':WN}];h=H(p,db);a=h.page('a');a.click('.mg [data-sec=set]');a.wait_for_timeout(300);SW(a,'nOn','tOn');ck('تنبيه طرق الدفع','بطرق الدفع' in a.inner_text('#v'));h.b.close()
    # اسم المستخدم بمكان الرقم
    db=mk();h=H(p,db);a=h.page('a');a.click('.mg [data-sec=set]');a.wait_for_timeout(300);a.fill('[data-sn=usr]','first_name');SW(a,'uOn','tOn');ck('اليوزر يغلب الرقم',h.db(a,'config/main')['wa']=='first_name' and WN not in json.dumps(h.db(a,'config/main')));W=lambda v:(a.fill('[data-sn=usr]',v),SV(a),h.db(a,'config/main')['wa'])[2]
    for v in('ab','12345','اسم','my name','www.taxi','taxi.com','a'*36,'taxi-najaf'):ck('ما ينقبل '+v[:12],W(v)=='first_name' and 'انحفظ' not in toast(a),(h.db(a,'config/main')['wa'],toast(a)))
    ck('الرقم مكانه مو هنا',W('٠٧٨١١١١٢٢٢٢')=='first_name' and 'خانة «رقم الواتساب»' in toast(a),toast(a));ck('رابط ينقبل',W('https://wa.me/Test.App_1?text=x')=='test.app_1');ck('مع @',W('@Taxi_Test٢')=='taxi_test2',h.db(a,'config/main')['wa']);ck('الخانة',a.input_value('[data-sn=usr]')=='@taxi_test2');ck('الصفحات العامة',h.db(a,'config/pub')=={'wa':'taxi_test2'},h.db(a,'config/pub'));a.evaluate("document.querySelector('#snf').scrollIntoView({block:'center'})");a.wait_for_timeout(2500);a.screenshot(path=S+'uadm.png')
    c=h.page('c');go(c,{'a':'support'});L=c.locator('#v a[href*="wa.me"]');ck('الدعم: @الاسم والرابط',L.count()==1 and '@taxi_test2' in L.inner_text() and L.get_attribute('href').startswith('https://wa.me/taxi_test2?text=%'),L.count() and L.get_attribute('href'));ck('ماكو رقم',not leak(c));c.screenshot(path=S+'usup.png')
    go(c,{'a':'supback'});ck('ولا رقم بكل الصفحات',not walk(c));m=h.page('m');v=m.locator('[data-ver]').first;ck('التوثيق بالاسم',v.get_attribute('href').startswith('https://wa.me/taxi_test2?text=%') and 'منسوخة' in m.inner_text('#v'))
    h.x.route('**://wa.me/**',lambda r:r.fulfill(body='WA'));v.evaluate("e=>e.click()");m.wait_for_timeout(700);ck('رسالة التوثيق منسوخة','الرمز' in m.evaluate('navigator.clipboard.readText()'),m.evaluate('navigator.clipboard.readText()'));ck('وصل طلب التوثيق','☎️' in json.dumps(h.db(a,'support/'+I('m')),ensure_ascii=False))
    g=h.x.new_page();g.goto('https://app.test/');g.wait_for_timeout(500);g.click('[data-a=fpw]');g.wait_for_timeout(700);ck('نسيت الكلمة: واتساب بالاسم','بالواتساب' in g.inner_text('#gwa'));g.fill('#gwp',ph['c']);g.click('#gwa button');g.wait_for_timeout(900);ck('يفتح الاسم',g.url.startswith('https://wa.me/taxi_test2?text=%'),g.url)
    # الخصوصية وحذف الحساب
    for w,x in(('taxi_test2','https://wa.me/taxi_test2?text='),(WN,'https://wa.me/964'+WN[1:]+'?text='),('',None),('bad name',None)):
        h.x.route('**/config/pub',lambda r,_q,w=w:r.fulfill(json={'fields':{'wa':{'stringValue':w}}},headers={'access-control-allow-origin':'*'}))
        for f in('privacy.html','delete.html'):
            g.goto('https://app.test/'+f);g.wait_for_timeout(500);q=g.locator('[data-wa]').first;ck(f+' '+(w or 'فارغ'),(q.is_visible() and q.get_attribute('href').startswith(x)) if x else not q.is_visible(),q.get_attribute('href'))
    # الكارت المطبوع
    r=a.evaluate("async()=>{await new Promise((y,n)=>{const s=document.createElement('script');s.src='qrgen.js';s.onload=y;s.onerror=n;document.head.append(s)});const T=[],o=CanvasRenderingContext2D.prototype.fillText;CanvasRenderingContext2D.prototype.fillText=function(t,x,y){T.push([t,this.measureText(t).width/this.canvas.width]);return o.apply(this,arguments)};const m=await import('./cards.js?z=1');await m.tcPdf([{id:'12345678',ser:'A-1',pin:'1'}],{url:'https://x/#tc=',tel:'@'+'a'.repeat(35),ig:'taxi.banat.najaf'});return T.find(t=>t[0][0]==='@')}");ck('الكارت: الاسم الطويل يكفي مكانه',r and r[1]*210<50,r)
    ck('عرض٢',wide(a)<=390 and wide(c)<=390);h.b.close()
    end()
