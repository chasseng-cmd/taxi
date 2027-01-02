from h import *
import re
# مربع «استلام الأجرة» و«دفع الأجرة»: ضغطة ثانية تسده، وماكو «رجوع» بداخله. والسحب: أجرة الرحلات أول وبدون عمولة، والنافذة تگول منين العمولة
S='/tmp/p230_';I=lambda k:'u'+ph[k]
def go(g,a):g.evaluate("a=>{document.querySelector('#zz')?.remove();const b=document.createElement('button');b.id='zz';Object.assign(b.dataset,a);document.querySelector('#v').append(b);b.click()}",a);g.wait_for_timeout(450)
def shot(g,n,full=False):
    g.evaluate("document.querySelector('#brg button')?.click()");g.evaluate("document.querySelector('#toast').hidden=true");g.evaluate("f=>{for(const q of['#nav','#ord'])if(document.querySelector(q))document.querySelector(q).style.display=f?'none':''}",full);g.wait_for_timeout(500);g.screenshot(path=S+n+'.png',full_page=full);g.evaluate("for(const q of['#nav','#ord'])if(document.querySelector(q))document.querySelector(q).style.display=''")
def tx(g):
    # الجدول يبين تفاصيل صف واحد، فنفتحهم واحد واحد ونجمعهم
    o=g.inner_text('#v')
    for h1 in g.evaluate("[...document.querySelectorAll('[data-mvr]')].map(e=>e.dataset.mvr)"):
        g.evaluate("h=>document.querySelector(`[data-mvr='${h}']`).click()",h1);o+='\n'+''.join(g.locator('.tdx').all_inner_texts());g.evaluate("h=>document.querySelector(`[data-mvr='${h}']`).click()",h1)
    return o
num=lambda s:int(re.sub(r'\D','',s.translate(str.maketrans('٠١٢٣٤٥٦٧٨٩','0123456789'))) or 0)
AF=lambda n:f'{n:,}'.replace(',','٬').translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩'))
def ride(c,d,to='حي السعد'):
    c.select_option('[data-s=to]',to);c.wait_for_timeout(600);c.click('[data-a=order]');d.wait_for_selector('[data-a=accept]');d.click('[data-a=accept]');d.wait_for_timeout(900);k=[k for k,t in h.trips(c).items() if t['status']=='acc'][0]
    d.click('[data-step=here]');d.wait_for_timeout(600)
    if c.locator('#arv [data-a=ak]').count():c.click('#arv [data-a=ak]')
    if c.locator('.pinb b').count():d.fill('#pinv',re.sub(r'\D','',c.inner_text('.pinb b')))
    d.locator('[data-step=ride],#pinf button').first.click();d.wait_for_timeout(800);d.evaluate("document.querySelector('[data-step=done]')?.click()");d.wait_for_timeout(1100);return k
def close(c,d,k):
    if h.db(c,k)['paid']!='ok':h.put(c,k,{'paid':'ok'})
    h.put(c,k,{'status':'closed'});c.wait_for_timeout(600);d.evaluate("document.querySelector('#brg button')?.click()");go(c,{'nav':'home'});go(d,{'nav':'home'})
    if d.locator('[data-a=on]').count():d.click('[data-a=on]')
    d.wait_for_timeout(500)
spl=lambda g:[num(x) for x in g.locator('#v .spx .row>b').all_inner_texts()]
def snd(g,v):
    go(g,{'pg':'snd'});g.click('[data-tz="br:num|"]');g.wait_for_timeout(400);g.fill('#brcn','33333334');g.click('#brc .main');g.wait_for_selector('#brsv');g.fill('#brsv',str(v));g.click('#brs .main');g.wait_for_timeout(300);g.fill('#brpp','2468');g.evaluate("document.querySelector('#brpp').closest('form').querySelector('button.main').click()");g.wait_for_timeout(1300);g.evaluate("document.querySelector('#brg button')?.click()");go(g,{'nav':'home'})
def grp(g):
    o={}
    for x in g.locator('.stg .row').all_inner_texts():
        k,v=[y.strip() for y in x.split('\n') if y.strip()];o[k]=num(v)*(-1 if '−' in v else 1)
    return o
CF0="window.__c='';window.confirm=t=>{window.__c=t;return false}"
with P() as p:
    db=seed(plan=85,tcOn=True,cards=True,rate={'whN':0});db['drivers/'+I('d2')]['ok']=0;db['drivers/'+I('d')].update(cr=20000,ln=0)
    for k in[k for k in db if k.split('/')[0] in('trips','ledger','tcx','mv')]:del db[k]
    for k,b,cb in(('c',0,30000),('m',0,0),('d',0,0)):db['users/'+I(k)].update(bal=b,cb=cb)
    for k in'cmd':db['upin/'+I(k)]={'c':'2468','n':0,'g':'','by':'','at':TS(now()),'tr':''}
    for k,w8,nm,r in(('c','11111118','نور','c'),('d','33333334','أبو علي','d')):db['dc/'+w8]={'u':I(k),'nm':nm,'r':r}
    import base64,io
    from PIL import Image,ImageDraw
    def av(bg,c):
        i=Image.new('RGB',(120,120),bg);g=ImageDraw.Draw(i);g.ellipse((38,22,82,66),fill=c);g.ellipse((18,74,102,170),fill=c);b=io.BytesIO();i.save(b,'JPEG');return'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
    db['pp/'+I('c')]={'p':av('#f6d7e0','#760D37')};db['drivers/'+I('d')]['photo']=av('#ffe2a8','#1c4f91')
    h=H(p,db);h.keep=True;d=h.page('d');d.wait_for_timeout(600)
    # السائق: يفتح ويسد بنفس المربع
    F='.dt.fee';ex=lambda g:g.get_attribute(F,'aria-expanded')
    ck('مسدود بالبداية',ex(d)=='false' and d.locator('#feeb').count()==0);d.click(F);d.wait_for_timeout(700);ck('ينفتح',ex(d)=='true' and d.locator('#feeb').count()==1)
    ck('ما مختار شي',d.locator('#feeb [aria-pressed=true]').count()==0);shot(d,'feo1')
    W='#feeb [data-nc="0|w"]';C='#feeb [data-nc="0|c"]'
    d.click(W);d.wait_for_timeout(300);ck('المحفظة تنفتح','باركودي' in d.inner_text('#feeb'));shot(d,'feo2');d.click(W);d.wait_for_timeout(300);ck('ضغطة ثانية تسد المحفظة','باركودي' not in d.inner_text('#feeb') and d.locator(W).get_attribute('aria-pressed')=='false')
    d.click(C);d.wait_for_timeout(200);ck('النقد ينفتح','استلمت النقد' in d.inner_text('#feeb'));d.click(C);d.wait_for_timeout(200);ck('ضغطة ثانية تسد النقد','استلمت النقد' not in d.inner_text('#feeb'))
    d.click(W);d.click(F);d.wait_for_timeout(700);ck('نفس المربع يسده',d.locator('#feeb').count()==0 and ex(d)=='false');d.click(F);d.wait_for_timeout(500);ck('ينفتح نظيف',d.locator('#feeb [aria-pressed=true]').count()==0)
    ck('ماكو زر رجوع بداخله',d.locator('#feeb button:has-text("رجوع")').count()==0);d.click(F);d.wait_for_timeout(700);ck('ينسد',d.locator('#feeb').count()==0);ck('المربع باقي بالشاشة',d.evaluate("(()=>{const r=document.querySelector('.dt.fee').getBoundingClientRect();return r.top>=0&&r.bottom<=innerHeight})()"));ck('عرض',wide(d)<=390)
    d.click('[data-a=on]');w(d,'متاح')
    # الزبون
    c=h.page('c');c.wait_for_timeout(900);c.select_option('[data-s=to]','حي السعد');c.wait_for_timeout(600);c.click(F);c.wait_for_timeout(300);ck('دفع الأجرة ينفتح',c.locator('#payb').count()==1);c.click(F);c.wait_for_timeout(300);ck('نفس المربع يسده، زبون',c.locator('#payb').count()==0)
    c.click(F);c.wait_for_timeout(200);ck('ماكو رجوع، زبون',c.locator('#payb button:has-text("رجوع")').count()==0);c.click(F);c.wait_for_timeout(300)
    c.click(F);c.click('#payb [data-pay=w]');c.wait_for_timeout(300);ck('اختار المحفظة وباقي مفتوح','بعد ما تخلص الرحلة' in c.inner_text('#payb'));shot(c,'pyo');c.click('#payb [data-pay=w]');c.wait_for_timeout(300);ck('ضغطة ثانية على المختار تسده والاختيار يبقى',c.locator('#payb').count()==0 and 'محفظتي' in c.inner_text(F),c.inner_text(F))
    c.click(F);c.click('#payb [data-pay=c]');c.wait_for_timeout(200);ck('النقد يتبدل وباقي مفتوح',c.locator('#payb').count()==1);c.click('#payb [data-pay=c]');c.wait_for_timeout(200);ck('نقد ثاني مرة تسده',c.locator('#payb').count()==0 and 'نقد' in c.inner_text(F));ck('عرض زبون',wide(c)<=390)
    # السحب قبل أي رحلة: كله شحن
    cr=lambda:h.db(d,'drivers/'+I('d'))['cr']
    def wd(n,x):
        go(d,{'pg':'wd'});d.wait_for_timeout(700);d.evaluate(CF0);d.click('[data-wdm=c]');d.wait_for_timeout(200);d.fill('#wdn',str(n));d.wait_for_timeout(200);b=d.inner_text('#wdx');
        if x:shot(d,x,True)
        d.click('#wdf .main');d.wait_for_timeout(500);return d.evaluate('window.__c'),b
    t,b=wd(5000,'wd0');print(t);ck('شحن: العمولة وسببها',t=='سحب ٥٬٠٠٠ د.ع؟\nأجرة رحلاتك: ٠ د.ع، بدون عمولة\nمشحون أو محوّل إلك: ٥٬٠٠٠ د.ع، عمولته ١٠٪: ٥٠٠ د.ع\nتوصلك ٤٬٥٠٠ د.ع.',t);ck('تقسيم الرصيد بصفحة السحب',spl(d)==[0,15000,0,5000],spl(d));ck('نفس الكلام بالصفحة','مشحون' in b and '٤٬٥٠٠' in b,b);go(d,{'nav':'home'})
    # رحلة يدفعها الزبون من محفظته بالطلب
    c.click(F);c.click('#payb [data-pay=w]');c.wait_for_timeout(200);a=cr();k=ride(c,d);c.click('[data-tz="br:fare|"]');c.wait_for_selector('#brpp');c.fill('#brpp','2468');c.evaluate("document.querySelector('#brpp').closest('form').querySelector('button.main').click()");c.wait_for_timeout(1300);f1=cr()-a;ck('وصلت الأجرة للسائق',f1>0,f1);close(c,d,k)
    t,b=wd(f1 if f1>=1000 else 1000,None);print(f1,t);ck('أجرة رحلات: بدون عمولة','بدون عمولة' in t and '٪' not in t and 'توصلك '+AF(f1) in t,t);ck('الصفحة تگول المبلغ الحر',spl(d)==[f1,15000,0,5000],spl(d));go(d,{'pg':'wal'});d.wait_for_timeout(700);ck('وبالمحفظة',spl(d)==[f1,15000,0,5000],spl(d));shot(d,'wal',True);B0=cr();snd(c,3000);d.wait_for_timeout(900);ck('تحويل من زبون: سطر «محوّل إلك» يتحدث وحده',cr()==B0+3000 and spl(d)==[f1,15000,3000,5000],(cr()-B0,spl(d)));shot(d,'wal',True);go(d,{'pg':'mov'});d.wait_for_timeout(600);ck('حركات الرصيد بيها اسم المحوّل','نور' in tx(d),tx(d)[:300]);shot(d,'mov',True);go(d,{'nav':'home'})
    # رحلة ثانية: نقد بالطلب، وتندفع من المحفظة بالنهاية
    c.click(F);c.click('#payb [data-pay=c]');c.wait_for_timeout(200);a=cr();k=ride(c,d)
    ck('الأجرة المنتظرة تفتح الصندوق وحدها',d.locator('#feeb').count()==1 and ex(d)=='true');d.click(F);d.wait_for_timeout(500);ck('وينسد بضغطة',d.locator('#feeb').count()==0 and 'تنتظر' in d.inner_text(F),d.inner_text(F));d.click(F);d.wait_for_timeout(500);ck('ويرجع ينفتح',d.locator('#feeb').count()==1)
    c.click('.pvg [data-pv=w]');c.wait_for_timeout(500);ck('زر الدفع يبقى بنهاية الرحلة',c.locator('[data-tz="br:fare|"]').count()==1);c.click('.pvg [data-pv=w]');c.wait_for_timeout(300);ck('وما يختفي بضغطة ثانية',c.locator('[data-tz="br:fare|"]').count()==1);c.click('[data-tz="br:fare|"]');c.wait_for_selector('#brpp');c.fill('#brpp','2468');c.click('#brp button.main');c.wait_for_timeout(1300);f2=cr()-a;ck('وصلت الثانية',f2>0,f2);close(c,d,k)
    # رحلة نقد: ما تزيد المبلغ الحر ولا تنقصه
    a=cr();k=ride(c,d);d.click('#feeb .sqp1');d.wait_for_timeout(700);f3=cr()-a;ck('نقد: تنخصم نسبتها بس',f3<0,f3);close(c,d,k)
    free=f1+f2;n=free+5000;XF=cr()-free-8000-0;t,b=wd(n,'wd1');print(free,t);ck('المخلوط: الأجرة أول وبدون عمولة',AF(free) in t and 'بدون عمولة' in t and AF(5000) in t and AF(500) in t and AF(n-500) in t,t);ck('الصفحة نفسها',AF(n-500) in b and AF(free) in b,b)
    # بعد السحب: الإدارة تدفع، والمبلغ الحر ينقص أول
    d.evaluate("window.confirm=t=>{window.__c=t;return true}");d.click('[data-wdm=c]');d.fill('#wdn',str(n));d.click('#wdf .main');d.wait_for_timeout(900);a=h.page('a');a.wait_for_timeout(1500);a.evaluate("window.confirm=t=>{window.__c=t;return true}");db1=h.db(a);b0=db1['drivers/'+I('d')]['cr'];db1=None
    h.put(a,'audit/base',{'at':now()-9e6,'m':{I('d'):[0,0,0,20000],I('c'):[0,0,0,0]}})
    a.click('.tile[data-sec=crq]');a.wait_for_timeout(1500);ck('طلب السحب يبين الاثنين',spl(a)[:3]==[free,5000,0] or spl(a)[1]+spl(a)[2]==5000,spl(a));print('crq',spl(a));shot(a,'crq',True);a.locator(f'[data-wdok="{I("d")}"]').click();a.wait_for_timeout(1800);print(a.evaluate('window.__c'))
    L=[v for v in h.db(a).values() if isinstance(v,dict) and v.get('k')=='wd'];ck('السجل: عمولة ٥٠٠ وأجرة حرة',len(L)==1 and L[0]['w'].startswith(f'عمولة 500، أجرة {free}:') and h.db(a,'drivers/'+I('d'))['cr']==b0-n,L);go(a,{'sec':'bald'});a.wait_for_timeout(1200);a.click(f'[data-bmv="{I("d")}|d"]');a.wait_for_timeout(1500)
    X=tx(a);SP=[num(x) for x in a.locator('.spx .row>b').all_inner_texts()];ck('كشف السائق: التقسيم',SP[0]==0 and SP[2:]==[3000,5000] and sum(SP)==b0-n,(SP,b0-n));G=grp(a);print(G)
    ck('المجموع حسب المصدر',G.get('أجرة رحلات')==free and G.get('محوّل إله')==3000 and G.get('سحب')==-n and G.get('غير مسجل')==20000 and sum(v for k,v in G.items() if k!='الرصيد هسه')==b0-n==G['الرصيد هسه'],G)
    ck('سطر الأجرة بيه رمز الرحلة والزبون',re.search(r'أجرة رحلة \u2066?[٠-٩]{6}-[٠-٩]+\u2069?\nمن نور',X) is not None,X[:900]);ck('سطر التحويل: الاسم والوقت',re.search(r'تحويل من نور\nمن زبون[\s\S]{0,60}[٠-٩]{4}/[٠-٩]{2}/[٠-٩]{2} [٠-٩]+:[٠-٩]{2}',X) is not None);ck('عرض الإدارة',wide(a)<=390);shot(a,'bmv',True)
    go(a,{'sec':'balc'});a.wait_for_timeout(900);a.click(f'[data-bmv="{I("c")}|c"]');a.wait_for_timeout(1500);G=grp(a);B=h.db(a,'users/'+I('c'));print(G);ck('كشف الزبون',G.get('غير مسجل')==30000 and G.get('محوّل لغيره')==-3000 and sum(v for k,v in G.items() if k!='الرصيد هسه')==B['cb']+B.get('cd',0),G);ck('تحويل إلى السائق','تحويل إلى أبو علي' in tx(a) and 'إلى سائق' in tx(a));ck('صورة الزبون والسائق بالإدارة',a.locator('.stp img').count()==1 and a.locator('.mvw .stf img').count()>=3,(a.locator('.stp img').count(),a.locator('.mvw .stf img').count()));shot(a,'bmvc',True);a.close()
    # صاحب الرصيد: شحن من الإدارة وكارت ووكيل، كل واحد بمصدره
    Dd=h.db(d,'drivers/'+I('d'));T0=now()
    for k,v in{'ledger/L1':{'uid':I('d'),'name':'أبو علي','k':'top','f':'cr','n':4000,'by':I('a'),'at':TS(T0),'w':'زين كاش'},'ledger/L2':{'uid':I('d'),'name':'أبو علي','k':'adj','f':'cr','n':-500,'by':I('a'),'at':TS(T0)},'tcc/C1':{'k':'dr','drv':I('d'),'v':2000,'nm':'محل السلام','by':'zz','cm':0,'at':TS(T0)},'mv/m_rb':{'fr':I('c'),'to':I('d'),'frn':'نور','ton':'أبو علي','v':7000,'k':'cd','at':TS(T0),'rb':True}}.items():h.put(d,k,v)
    h.put(d,'drivers/'+I('d'),{'cr':Dd['cr']+5500});d.wait_for_timeout(500);go(d,{'pg':'mov'});d.wait_for_timeout(1000);G=grp(d);X=tx(d);print(G)
    ck('السائق: المصادر',G.get('شحن')==6000 and G.get('محوّل إلك')==3000 and G.get('تعديل من الإدارة')==-500 and G.get('غير مسجل')==20000 and G['الرصيد هسه']==Dd['cr']+5500,G);ck('طريقة الشحن واسم الوكيل','الطريقة: زين كاش' in X and 'شحن من الوكيل محل السلام' in X and 'السبب غير مسجل' in X);ck('المرجوع ما يطلع','٧٬٠٠٠' not in X)
    ck('السائق ما يشوف صورة الزبون',d.locator('.mvw img').count()==0);ck('عرض',wide(d)<=390);shot(d,'mov2',True);h.put(d,'drivers/'+I('d'),{'cr':Dd['cr']+6500});d.wait_for_timeout(900);ck('يتحدث ويا الرصيد',grp(d).get('غير مسجل')==21000,grp(d));h.put(d,'drivers/'+I('d'),{'cr':Dd['cr']})
    go(c,{'pg':'stm'});c.wait_for_timeout(1000);X=tx(c);G=grp(c);print(G);ck('الزبون: كشفه','محوّل لغيره' in G and 'أجرة رحلة' in X and 'للسائق أبو علي' in X and G['الرصيد هسه']==h.db(c,'users/'+I('c'))['cb'],X[:500]);ck('الزبون يشوف صورة السائق',c.locator('.mvw .stf img').count()>=1);shot(c,'stm',True);ck('عرض زبون',wide(c)<=390)
    go(d,{'nav':'home'});t,b=wd(5000,None);print(t);ck('بعد سحب الأجرة: الباقي شحن','٥٠٠' in t and spl(d)[0]==0,t)
end()
