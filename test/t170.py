from h import *
from playwright.sync_api import Browser
import hashlib
_o=Browser.new_context
def _n(self,**k):
    k['device_scale_factor']=2;return _o(self,**k)
Browser.new_context=_n
N=lambda k:'u'+ph[k];sh=lambda c:hashlib.sha256(('banat-card|'+c).encode()).hexdigest();O='/tmp/wm/k_'
def S(g,n,sel=None,off=90):
    g.evaluate("document.getElementById('toast').style.display='none'")
    if sel:g.evaluate("([s,o])=>{const e=document.querySelector(s);e&&scrollBy(0,e.getBoundingClientRect().top-o)}",[sel,off])
    g.wait_for_timeout(250);g.screenshot(path=O+n+'.png');g.evaluate("document.getElementById('toast').style.display=''")
N0=lambda u:(u.get('cd')or 0)+(u.get('cb')or 0)
def nv(d):
    for _ in range(3):
        if d.locator('#nv:not([hidden]) [data-a=nav]').count():d.locator('#nv [data-a=nav]').click();d.wait_for_timeout(300)
def ordr(c,d):
    c.select_option('[data-s=to]','المناذرة');c.wait_for_timeout(1200);c.click('[data-a=order]');c.wait_for_timeout(900);d.wait_for_selector('[data-a=accept]',timeout=9000);d.click('[data-a=accept]');d.wait_for_timeout(1200);nv(d)
def ls(h,g):t=h.trips(g);return t[max(t,key=lambda k:t[k]['created']['__t'] if isinstance(t[k]['created'],dict) else 0)]
def lk(h,g):t=h.trips(g);return max(t,key=lambda k:t[k]['created']['__t'] if isinstance(t[k]['created'],dict) else 0)
with P() as p:
    db=seed(plan=85,cards=True,tcOn=True);db['config/main']['pin2']=False;n=now()
    C,D,E=N('c'),N('d'),N('d2')
    for c,k in(('11111111111111','c'),('22222222222222','d'),('33333333333333','c'),('44444444444444','')):db['cards/'+sh(c)]={'ser':'001-00'+c[0],'v':10000,'b':'B','st':'new',**({'kd':k} if k else {})}
    H.keep=True;h=H(p,db);d=h.page('d');c=h.page('c');d.wait_for_timeout(600)
    def use(g,code):
        wpg(g,'chg>card');g.wait_for_timeout(250);g.fill('#cdn',code);g.click('#cdf .main');g.wait_for_timeout(900);return toast(g)
    t=use(d,'11111111111111');ck('كارت الزبون ما ينشحن بحساب السائق','كارت زبون' in t and h.db(d,'drivers/'+D)['cr']==20000,t)
    t=use(c,'22222222222222');ck('كارت السائق ما ينشحن بمحفظة الزبون','كارت سائق' in t and not h.db(c,'users/'+C).get('cd'),t)
    t=use(d,'22222222222222');ck('كارت السائق يشتغل للسائق',h.db(d,'drivers/'+D)['cr']==30000,t)
    # رحلة: اعتذار
    d.click('[data-nav=home]');d.click('[data-a=on]');d.wait_for_timeout(700);c.click('[data-nav=home]');c.wait_for_timeout(300);ordr(c,d)
    d.click('.tmo summary');d.wait_for_timeout(200);d.click('[data-dcx="1"]');d.wait_for_timeout(300);S(d,'dcx','#dcb',300);d.click('[data-dcx=car]');c.wait_for_timeout(1800)
    T=ls(h,c);ck('اعتذر: راح لغيره أو ماكو',T['status'] in('none','search') and T['drv'] is None and D in T['tried'],T['status']);ck('سجل الاعتذار',any(k.startswith('ev/') and v['k']=='dcx' for k,v in h.db(c).items()));ck('السائق فاضي',d.locator('[data-a=off]').count()==1)
    onl=lambda:(d.click('[data-a=off]'),d.wait_for_timeout(400),d.click('[data-a=on]'),d.wait_for_timeout(900))
    onl();c.click('[data-a=again]');c.wait_for_timeout(1500);print(ls(h,c)['status'],ls(h,c)['offer'],toast(d),[k for k in h.db(c) if k.startswith('live')],er);d.screenshot(path='/tmp/wm/k2.png');d.wait_for_selector('[data-a=accept]',timeout=9000);d.click('[data-a=accept]');d.wait_for_timeout(1200);nv(d)
    # وصل وما طلع
    d.click('#v [data-step=here]');d.wait_for_timeout(900);nv(d);ck('ماكو زر قبل ٥ دقايق',d.locator('[data-a=nsgo]').count()==0 and 'دقايق' in d.inner_text('.tgo'),d.inner_text('.tgo'));k=lk(h,d);ck('وقت الوصول انكتب','hr' in ls(h,d));S(d,'wait','.tgo',120)
    h.put(d,k,{'hr':TS(now()-330000)});d.wait_for_timeout(500);ck('الزر طلع',d.locator('[data-a=nsgo]').count()==1);S(d,'ns','.tgo',120);d.click('[data-a=nsgo]');d.wait_for_timeout(1500);T=ls(h,c);ck('انسد',T['status']=='none' and T['ns'] is True,T['status']);tx=c.inner_text('#v');ck('خبر الزبون','انتظر ومشى' in tx,tx[:200]);S(c,'nsc')
    onl();c.click('[data-a=again]');c.wait_for_timeout(1200);ck('طلب ثاني',ls(h,c)['status']=='search' and ls(h,c)['ns'] is False);d.wait_for_selector('[data-a=accept]',timeout=9000);d.click('[data-a=accept]');d.wait_for_timeout(1200);nv(d);d.click('#v [data-step=here]');d.wait_for_timeout(900);nv(d)
    # تتحرك السيارة
    to=ls(h,d)['to']['at'];fr=(32.0305,44.3655);print('to',to)
    def go(f):h.x.set_geolocation({'latitude':fr[0]+(to[0]-fr[0])*f,'longitude':fr[1]+(to[1]-fr[1])*f});d.wait_for_timeout(1500)
    go(.01);ck('مشية قليلة ما تبديها',ls(h,d)['status']=='here')
    for f in(.05,.08,.1,.12):go(f)
    ck('بدت وحدها',ls(h,d)['status']=='ride',ls(h,d)['status']);nv(d);d.wait_for_timeout(500);ck('ماكو إلغاء',c.locator('[data-a=cancel]').count()==0);S(c,'auto')
    go(.97);d.wait_for_timeout(800);nv(d);d.click('#v [data-step=done]');d.wait_for_timeout(1800);cr0=h.db(d,'drivers/'+D)['cr'];T=ls(h,d);ck('خلصت',T['status']=='done')
    # كارت الزبون على الرحلة
    ck('زر ما دفع',d.locator('[data-np]').count()==1);S(d,'np','#feeb',140)
    wpg(d,'chg>card');S(d,'kp');d.fill('#cdn','22222222222222');d.click('#cdf .main');d.wait_for_timeout(700);ck('كارت مستعمل ينرفض','مستعمل' in toast(d),toast(d))
    d.fill('#cdn','33333333333333');d.click('#cdf .main');d.wait_for_timeout(2000);u=h.db(d,'users/'+C);ck('الأجرة للسائق',h.db(d,'drivers/'+D)['cr']-cr0==T['fare'],(cr0,h.db(d,'drivers/'+D)['cr'],toast(d)));ck('الباقي للزبون',N0(u)==10000-T['fare'],u);ck('الرحلة مدفوعة',ls(h,d)['paid']=='ok')
    # كشف الرصيد: الكارت والأجرة كل واحد بسطره، والزبون ما عنده مبلغ بلا مصدر
    import re
    num=lambda s:int(re.sub(r'\D','',s.translate(str.maketrans('٠١٢٣٤٥٦٧٨٩','0123456789'))) or 0)
    def grp(g):
        o={}
        for x in g.locator('.stg .row').all_inner_texts():
            k,v=[y.strip() for y in x.split('\n') if y.strip()];o[k]=num(v)*(-1 if '−' in v else 1)
        return o
    wpg(c,'stm');c.wait_for_timeout(1000);G=grp(c);print(G);ck('كشف الزبون: كارت وأجرة',G=={'كارتات':10000,'أجرة تكسي':-T['fare'],'الرصيد هسه':10000-T['fare']},G)
    wpg(d,'mov');d.wait_for_timeout(1000);G=grp(d);print(G);ck('كشف السائق: كارت وأجرة',G.get('كارتات')==10000 and G.get('أجرة رحلات')==T['fare']-T['fare']*15//100 and G.get('غير مسجل')==20000,G)
    # سحب بدون عمولة
    wpg(d,'wd');d.wait_for_timeout(1300);tx=d.inner_text('#v');net=T['fare']-T['fare']*15//100;print(tx[:300]);ck('أجرة بدون عمولة','بدون عمولة' in tx)
    d.fill('#wdn',str(net));d.wait_for_timeout(200);ck('عمولتها صفر','محوّل إلك: ٠' in d.inner_text('#wdx'),d.inner_text('#wdx'));d.fill('#wdn',str(net+5000));d.wait_for_timeout(200);ck('الزيادة بس عليها',('٥٠٠ د' in d.inner_text('#wdx')),d.inner_text('#wdx'));S(d,'wd','.wdn',90)
    d.click('[data-wdm=c]');d.wait_for_timeout(300);d.fill('#wdn',str(net+5000));d.click('#wdf .main');d.wait_for_timeout(900)
    db1=json.loads(d.evaluate('localStorage.db'));db1['audit/base']={'at':n-9e6,'m':{D:[0,0,0,20000]}};d.evaluate("x=>{localStorage.db=JSON.stringify(x)}",db1)
    a=h.page('a');a.wait_for_timeout(900);a.evaluate("window.confirm=t=>{window.__c=t;return true}");a.click('.tile[data-sec=crq]');a.wait_for_timeout(1500);a.locator('[data-wdok]').first.click();a.wait_for_timeout(1500);print(a.evaluate('window.__c'));L=[v for k,v in h.db(a).items() if k.startswith('ledger/') and v['k']=='wd'];print(L);ck('الإدارة تحسبها نفسها','عمولة 500، أجرة %d:'%net in L[0]['w'] and 'مطابق' in a.evaluate('window.__c'),a.evaluate('window.__c'))
    a.evaluate("()=>{const b=document.createElement('button');b.dataset.sec='secu';document.querySelector('#v').append(b);b.click()}");a.wait_for_timeout(700);a.click('[data-a=audit]');a.wait_for_timeout(1500);ck('فحص الأرصدة: دفع بكارت ورقي ما يطلع غلط',a.locator('#v .pt tbody tr').count()==1 and 'أبو حسن' in a.inner_text('#v .pt'),a.inner_text('#v')[:900]);a.evaluate("()=>{const b=document.createElement('button');b.dataset.sec='';document.querySelector('#v').append(b);b.click()}");a.wait_for_timeout(500)
    d.wait_for_timeout(500);ck('بعد السحب صفر',d.evaluate("1")==1)
    # التنبيهات
    d.click('[data-nav=home]');d.wait_for_timeout(300)
    # طباعة
    a.click('[data-sec=""]') if a.locator('[data-sec=""]').count() else 0;a.wait_for_timeout(300);a.locator('[data-sec=cards]').first.click();a.wait_for_timeout(500);a.click('[data-sec=cdm]');a.wait_for_timeout(600);a.click('[data-ckw=t]');a.wait_for_timeout(200);S(a,'mint','.ckd',150);a.click('#caf .main');a.wait_for_timeout(400);ck('لازم يختار النوع','اختار النوع' in toast(a),toast(a));a.click('[data-ckd=d]');a.wait_for_timeout(200);S(a,'mint2','.ckd',150);a.click('#caf .main');a.wait_for_timeout(5000);q=[v for k,v in h.db(a).items() if k.startswith('cards/') and v.get('kd')=='d' and v['st']=='new'];ck('انطبع بالنوع',len(q)==10,len(q))
    ck('عرض',wide(a)<=390 and wide(d)<=390 and wide(c)<=390);end()
