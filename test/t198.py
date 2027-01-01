from h import *
# زر الدولاب وزر السلفة: الإطفاء يصفر الرقم ويخفي كل أثر، والتشغيل يرجع نفس الرقم. ونسبة كل جائزة بصفحة الدولاب
S='/tmp/p198_';I=lambda k:'u'+ph[k]
def sec(a,k):
    a.click('[data-nav=home]') if a.locator('[data-nav=home]').count() else None
    a.wait_for_timeout(300)
    if a.locator('#v [data-sec=""]').count():a.locator('#v [data-sec=""]').first.click();a.wait_for_timeout(300)
    a.evaluate("k=>{const b=document.createElement('button');b.dataset.sec=k;document.querySelector('#v').append(b);b.click()}",k);a.wait_for_timeout(700)
def every(g):
    tx=g.evaluate("document.querySelector('#v').textContent");g.click('[data-nav=acc]');g.wait_for_timeout(300);tx+=g.evaluate("document.querySelector('#v').textContent")
    n=g.evaluate("[...new Set([...document.querySelectorAll('#v [data-pg]')].map(e=>e.dataset.pg))]")
    for q in n+['wal']:
        g.click('[data-nav=acc]');g.wait_for_timeout(150);g.evaluate("q=>document.querySelector(`#v [data-pg=\"${q}\"]`)?.click()",q);g.wait_for_timeout(300);tx+='\n#'+q+'\n'+g.evaluate("document.querySelector('#v').textContent")
    # صفحات المحفظة صارت بداخل بطاقة «محفظتي»
    g.click('[data-nav=acc]');g.wait_for_timeout(150);g.click('.wlc');g.wait_for_timeout(300);m=g.evaluate("[...new Set([...document.querySelectorAll('#v [data-pg]')].map(e=>e.dataset.pg))]")
    for q in m:
        g.click('[data-nav=acc]');g.wait_for_timeout(150);g.click('.wlc');g.wait_for_timeout(200);g.evaluate("q=>document.querySelector(`#v [data-pg=\"${q}\"]`)?.click()",q);g.wait_for_timeout(300);tx+='\n#'+q+'\n'+g.evaluate("document.querySelector('#v').textContent")
    g.click('[data-nav=acc]');g.wait_for_timeout(150);g.locator('nav button',has_text='ارب').click();g.wait_for_timeout(400);tx+='\n#win\n'+g.evaluate("document.querySelector('#v').textContent")
    return tx
with P() as p:
    db=seed(plan=85,crOn=True,cards=True);r=db['config/main'].setdefault('rate',{});r.update(whN=10,whP=100,whK=40,whR=0,whG=0,whM=50000,lnM=7000,lnN=10)
    db['drivers/'+I('d')].update(cr=100,nt=12);db['drivers/'+I('d2')].update(cr=100,ln=3000,lnn=5,nt=20)
    h=H(p,db)
    c=h.page('c');c.wait_for_timeout(1200);t=every(c);ck('قبل: الدولاب يطلع للزبونة','دولاب وليد' in t);c.locator('nav button').nth(2).click();c.wait_for_timeout(500);c.locator('[data-a=wheel]').first.click();c.wait_for_selector('.whod');s=c.inner_text('.whod')
    ck('نسبة كل جائزة',all(q in s.replace('\n',' ') for q in('١٠٠ تك ٢٥٪','٢٠٠ تك ١٢٪','٣٠٠ تك ٣٪','بدون جائزة ٦٠٪')),s);ck('الحد الشهري','٥٠٬٠٠٠' in s,s);ck('العرض',wide(c)<=390);c.locator('.whod').scroll_into_view_if_needed();c.screenshot(path=S+'odds.png');c.screenshot(path=S+'wheel.png',full_page=True);c.close()
    d=h.page('d');d.wait_for_timeout(1200);t=every(d);ck('قبل: السلفة والدولاب للسائق','سلفة' in t and 'دولاب وليد' in t);d.close()
    a=h.page('a');a.wait_for_timeout(2500)
    adz(a,{'sec':'bald'});ck('رصيد السواق بدون سلف','سلف' not in a.inner_text('#v'),a.inner_text('#v')[:300]);adz(a,{'sec':'bal'});ck('الشحن باقي',a.locator('#bsf').count()==1)
    sec(a,'loan');s=a.inner_text('#v');ck('تبويب السلفة','سلف السواق' in s and a.locator('[data-rate=lnM]').input_value()=='7000' and a.locator('[data-lnoff]').count()==1 and a.get_attribute('[data-zsw=lnM]','aria-checked')=='true',s);a.screenshot(path=S+'loan_on.png')
    a.click('[data-zsw=lnM]');a.wait_for_timeout(900);C=h.db(a,'config/main');ck('السلفة انطفت',C['rate']['lnM']==0 and C['lnMV']==7000 and a.get_attribute('[data-zsw=lnM]','aria-checked')=='false' and a.locator('[data-rate=lnM]').count()==0 and a.locator('[data-lnoff]').count()==1,(C['rate'],toast(a)));ck('الدولاب ما تأثر',C['rate']['whN']==10);a.screenshot(path=S+'loan_off.png')
    sec(a,'prize');ON=lambda:[i+1 for i in range(5) if a.locator(f'.pz{i+1} h3 i.on').count()];SW=lambda k:(a.click(f'[data-zsw={k}]'),a.wait_for_timeout(800));CF=lambda:h.db(a,'config/main')
    def put(k,v):a.fill(f'[data-rate={k}]',str(v));a.press(f'[data-rate={k}]','Tab');a.wait_for_timeout(700)
    ck('الصفحة',a.locator('.pz').count()==5 and ON()==[1,2] and 'نقاط' not in a.inner_text('#v') and a.locator('.pzw').count()==0,a.inner_text('#v'));s=a.inner_text('.pz2').replace('\n',' ');ck('جوائز التك محسوبة',all(q in s for q in('١٠٠ تك ٢٥٪','٢٠٠ تك ١٢٪','٣٠٠ تك ٣٪')),s)
    put('whP',50);ck('تتغير وية الرقم','١٥٠ تك' in a.inner_text('.pz2'),a.inner_text('.pz2'));put('whP',100);a.wait_for_timeout(5000);a.screenshot(path=S+'wh_on.png',full_page=True)
    # رقم ٢
    SW('whK');C=CF();ck('جوائز التك انطفت',C['rate']['whK']==0 and C['whKV']==40 and a.locator('[data-rate=whK],[data-rate=whP]').count()==0 and ON()==[1] and '٤٠٪' in a.inner_text('.pz2'),a.inner_text('.pz2'));ck('تنبيه بدون جوائز','ماكو ولا جائزة' in a.inner_text('.pz1'));a.screenshot(path=S+'wh_warn.png',full_page=True)
    g=h.page('c');g.wait_for_timeout(1200);g.locator('[data-a=wheel]').first.click();g.wait_for_selector('.whod');s=g.inner_text('#v').replace('\n',' ');ck('الزبونة: بدون تك',' تك' not in s and 'بدون جائزة ١٠٠٪' in s,s);g.close()
    # رقم ٣: ماكو رقم قديم
    SW('whRG');C=CF()['rate'];ck('الرحلات: ما اشتغلت بدون رقم',C['whR']==0 and C['whG']==0 and ON()==[1] and a.locator('[data-rate=whR]').count()==1 and 'اكتب الرقم' in toast(a) and a.get_attribute('[data-zsw=whRG]','aria-checked')=='false',toast(a));a.screenshot(path=S+'wh_ask.png',full_page=True)
    SW('whRG');ck('ضغطة ثانية تسد الخانات',a.locator('[data-rate=whR]').count()==0);SW('whRG')
    put('whR',101);ck('أكثر من ١٠٠ ما ينحفظ',CF()['rate']['whR']==0,toast(a));put('whR',70);ck('اشتغلت بعد الرقم',CF()['rate']['whR']==70 and ON()==[1,3] and a.locator('.pzw').count()==0)
    SW('whK');ck('المجموع فوق ١٠٠ ينرفض',CF()['rate']['whK']==0 and '١٠٠' in toast(a),toast(a));put('whR',2);put('whG',1);SW('whK');ck('رجعت نسبة التك',CF()['rate']['whK']==40 and ON()==[1,2,3])
    SW('whRG');C=CF();ck('الرحلات انطفت',C['rate']['whR']==0 and C['rate']['whG']==0 and C['whRV']==2 and C['whGV']==1);SW('whRG');C=CF()['rate'];ck('رجعن ثنينهن',C['whR']==2 and C['whG']==1);SW('whRG')
    # رقم ٤
    SW('vipP');ck('المطعم: يطلب الرقم',CF()['rate']['vipP']==0 and a.locator('[data-rate=vipP]').count()==1 and ON()==[1,2]);put('vipP',20000);ck('المطعم اشتغل',ON()==[1,2,4]);a.fill('[data-vipt]','عشاء تجربة');a.press('[data-vipt]','Tab');a.wait_for_timeout(700);ck('اسم الجائزة',CF()['vipT']=='عشاء تجربة');SW('vipP');C=CF();ck('المطعم انطفى',C['rate']['vipP']==0 and C['vipPV']==20000 and 'عشاء تجربة' not in a.inner_text('.pz4'))
    # رقم ١
    SW('whN');C=CF();ck('الدولاب انطفى',C['rate']['whN']==0 and C['whNV']==10 and a.locator('[data-rate=whN]').count()==0 and ON()==[2] and 'الدولاب مطفي' in a.inner_text('.pz2'),toast(a));a.screenshot(path=S+'wh_off.png',full_page=True)
    # كل زر مستقل: المطعم يشتغل والدولاب مطفي
    SW('vipP');C=CF()['rate'];ck('كل زر وحده',C['vipP']==20000 and C['whN']==0 and C['whK']==40 and ON()==[2,4],C)
    for k in('c','d'):
        g=h.page(k);g.wait_for_timeout(1200);t=every(g);ck(k+' المطعم يطلع والدولاب لا','عشاء تجربة' in t and 'دولاب' not in t);g.close()
    SW('vipP');SW('whK');C=CF();ck('والدولاب مطفي: زر ٢ وحده',C['rate']['whK']==0 and C['whNV']==10 and C['vipPV']==20000 and ON()==[]);SW('whK')
    ck('عرض الإدارة',wide(a)<=390)
    for k in('c','m','d'):
        g=h.page(k);g.wait_for_timeout(1200);t=every(g);g.click('[data-nav=acc]');g.wait_for_timeout(200);t+=g.inner_text('#v');ck(k+' ما بقى أثر',not any(w in t for w in('دولاب','🎡','سلفة','تستلف','لفة ','عشاء تجربة')),[t[max(0,t.index(w)-60):t.index(w)+60] for w in('دولاب','🎡','سلفة','تستلف','لفة ','عشاء تجربة') if w in t]);g.close()
    g=h.page('d2');g.wait_for_timeout(1200);t=every(g);ck('السلفة القديمة تبقى','عليك سلفة' in t and 'data-loan' not in g.content());g.close()
    # ترجع مثل ما كانت
    a.click('[data-zsw=whN]');a.wait_for_timeout(800);sec(a,'loan');a.click('[data-zsw=lnM]');a.wait_for_timeout(800);C=h.db(a,'config/main')['rate'];ck('رجعت نفس الأرقام',C['whN']==10 and C['lnM']==7000,C)
    # بدون رقم محفوظ
    a.fill('[data-rate=lnM]','0');a.press('[data-rate=lnM]','Tab');a.wait_for_timeout(700);ck('صفر باليد يطفي',h.db(a,'config/main')['rate']['lnM']==0)
    # جائزة تنتظر التأكيد: ما تنطفي قبلها
    db3=seed(plan=85,crOn=True);db3['config/main'].setdefault('rate',{}).update(whN=10,whP=100,whK=40);db3['support/'+I('c')]={'name':'نور','phone':ph['c'],'role':'c','msgs':[{'w':'u','t':'🎡 ربح الدولاب: ١٠٠ تك، سحب 1.','k':now()}],'open':True,'at':TS(now())}
    h3=H(p,db3);a=h3.page('a');a.wait_for_timeout(2500);sec(a,'prize');a.click('[data-zsw=whK]');a.wait_for_timeout(700);ck('جائزة تنتظر: ما تنطفي',h3.db(a,'config/main')['rate']['whK']==40 and 'تنتظر تأكيدك' in toast(a),toast(a));a.close()
    # النسب تتغير وية الإعدادات
    for q in(dict(whK=30,whR=2,whG=1),):
        db2=seed(plan=85,crOn=True);db2['config/main'].setdefault('rate',{}).update(whN=5,whP=100,whM=0,**q);h2=H(p,db2);c=h2.page('c');c.wait_for_timeout(1000);c.locator('[data-a=wheel]').first.click();c.wait_for_selector('.whod');s=c.inner_text('.whod').replace('\n',' ')
        ck('نسب ثانية',all(x in s for x in('١٠٠ تك ١٨٫٧٥٪','٢٠٠ تك ٩٪','٣٠٠ تك ٢٫٢٥٪','رحلة مجانية ٢٪','رحلة لصديق ١٪','بدون جائزة ٦٧٪')) and 'بالشهر' not in s,s)
    end()
