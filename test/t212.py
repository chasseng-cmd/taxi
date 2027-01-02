from h import *
import re
# الدفعة ٤: المحفظة والتك، دفع الأجرة زرين، الكارت الدائم يحوّل لأي شخص
S='/tmp/p212_';I=lambda k:'u'+ph[k];day=lambda:int(now()//864e5)
def go(g,a):g.evaluate("a=>{document.querySelector('#zz')?.remove();const b=document.createElement('button');b.id='zz';Object.assign(b.dataset,a);document.querySelector('#v').append(b);b.click()}",a);g.wait_for_timeout(450)
tx=lambda g:g.inner_text('#v');h2=lambda g:g.inner_text('#v h2') if g.locator('#v h2').count() else ''
def shot(g,n,full=True):g.evaluate("document.querySelector('#toast').hidden=true");g.wait_for_timeout(150);g.screenshot(path=S+n+'.png',full_page=full)
def bal(g,k):
    u=h.db(g,'users/'+I(k));d=h.db(g,'drivers/'+I(k)) or {};return (u.get('bal',0),u.get('cb',0)+u.get('cd',0),d.get('cr'))
def pick(c,to):c.select_option('[data-s=to]',to);c.wait_for_timeout(600)
def ride(c,d,to='حي السعد'):
    pick(c,to);c.click('[data-a=order]');d.wait_for_selector('[data-a=accept]');d.click('[data-a=accept]');d.wait_for_timeout(900);return [k for k,t in h.trips(c).items() if t['status']=='acc'][0]
def run(c,d):
    d.click('[data-step=here]');d.wait_for_timeout(600)
    if c.locator('#arv [data-a=ak]').count():c.click('#arv [data-a=ak]')
    if c.locator('.pinb b').count():d.fill('#pinv',re.sub(r'\D','',c.inner_text('.pinb b')))
    d.locator('[data-step=ride],#pinf button').first.click();d.wait_for_timeout(800)
    for k,t in h.trips(c).items():
        if t['status']=='ride':h.put(d,k,{'sr':TS(now()-600000)})
    d.wait_for_timeout(300);d.evaluate("document.querySelector('[data-step=done]')?.click()");d.wait_for_timeout(1100)
AF=lambda n:f'{n:,}'.replace(',','٬').translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩'))
def txm(g):
    o=g.inner_text('#v')
    for h1 in g.evaluate("[...document.querySelectorAll('[data-mvr]')].map(e=>e.dataset.mvr)"):
        g.evaluate("h=>document.querySelector(`[data-mvr='${h}']`).click()",h1);o+='\n'+''.join(g.locator('.tdx').all_inner_texts());g.evaluate("h=>document.querySelector(`[data-mvr='${h}']`).click()",h1)
    return o
with P() as p:
    db=seed(plan=85,tcOn=True,cards=True,pays=[{'n':'زين كاش','a':'07705550100'},{'n':'نقداً للإدارة','a':''}],rate={'whN':0});db['drivers/'+I('d2')]['ok']=0;db['drivers/'+I('d')]['cr']=50000
    for k,b,cb in(('c',3000,9000),('m',0,0),('d',0,0)):db['users/'+I(k)].update(bal=b,cb=cb)
    for k in'cmd':db['upin/'+I(k)]={'c':'2468','n':0,'g':'','by':'','at':TS(now()),'tr':''}
    for k,w8,nm,r in(('c','11111118','نور','c'),('m','22222226','مهند','c'),('d','33333334','أبو علي','d')):db['dc/'+w8]={'u':I(k),'nm':nm,'r':r}
    K='44444442';db['tc/'+K]={'ser':'M01-001','k':'g','st':'on','u':I('c'),'np':False,'d':False,'dn':'نور','at':TS(now())};db['tcm/'+K]={'bal':0,'lx':''};db['tcp/'+K]={'c':'1357','nm':'','ph':'','n':0,'g':'','by':'','at':TS(now())}
    h=H(p,db);h.keep=True;d=h.page('d');d.wait_for_timeout(600);d.click('[data-a=on]');w(d,'متاح');c=h.page('c');m=h.page('m');c.wait_for_timeout(1000)
    PIN=lambda g,v='2468',i='#brpp':(g.fill(i,v),g.evaluate("i=>{const b=document.querySelector(i).closest('form').querySelector('button.main');b.click();b.click();b.click()}",i),g.wait_for_timeout(1100))
    def home(g):go(g,{'nav':'home'})
    def close(c,d,k):
        if h.db(c,k)['paid']!='ok':h.put(c,k,{'paid':'ok'})
        h.put(c,k,{'status':'closed'});c.wait_for_timeout(600);d.evaluate("document.querySelector('#brg button')?.click()");home(c);home(d)
        if d.locator('[data-a=on]').count():d.click('[data-a=on]')
        d.wait_for_timeout(500)
    # قبل الطلب
    shot(c,'home');c.click('[data-a=pyo]');c.wait_for_timeout(400);ck('زرين بس قبل الطلب',c.locator('#payb .sq').count()==2 and 'تحويل' not in c.inner_text('#payb'),c.inner_text('#payb'));c.click('#payb [data-pay=w]');c.wait_for_timeout(300);X=c.inner_text('#payb');ck('اختيار بس، والدفع بعد الرحلة',c.locator('[data-wt]').count()==0 and 'بعد ما تخلص الرحلة' in X and 'من تطلب' not in X,X)
    ck('ماكو إهداء بالرئيسية',c.locator('#v [data-a=treat]').count()==0)
    pick(m,'حي السعد');m.click('[data-a=pyo]');m.click('#payb [data-pay=w]');m.wait_for_timeout(300);shot(m,'low');ck('رصيد ما يكفي: يگوله قبل الطلب وزر اشحن','ما تكفي' in m.inner_text('#payb') and 'نقد' in m.inner_text('#payb') and m.locator('#payb [data-pg=chg]').count()==1,m.inner_text('#payb'));m.click('#payb [data-pay=c]');home(m)
    # من محفظتي: ما ينخصم شي لحد ما يخلص السائق الرحلة، وبعدها يدفع بالتك
    A0=bal(c,'c');D0=bal(c,'d');k=ride(c,d);d.wait_for_timeout(600);T=h.db(c,k);F=T['fare'];ck('ما انخصم شي مع الطلب',not T.get('disc') and not T.get('wl') and T['pay']=='c' and T['paid']=='cash' and bal(c,'c')==A0 and not any(q.startswith('pins/') for q in h.db(c)),(T.get('pay'),bal(c,'c'),A0));ck('السائق يعرف من يقبل: من محفظته بعد الرحلة',T.get('pv')=='w' and 'من محفظتها بعد ما تخلص' in d.evaluate("document.querySelector('#v').textContent"),(T.get('pv'),tx(d)[:600]));shot(d,'w_acc');shot(c,'w_acc_c')
    NOB=lambda n:ck('ماكو دفع ولا استلام: '+n,c.locator('[data-tz="br:fare|"],[data-a=cgv],[data-cg]').count()==0 and d.locator('[data-paid]').count()==0,n);NOB('قبلت');d.click('[data-step=here]');d.wait_for_timeout(600);NOB('وصلت')
    if c.locator('#arv [data-a=ak]').count():c.click('#arv [data-a=ak]')
    if c.locator('.pinb b').count():d.fill('#pinv',re.sub(r'\D','',c.inner_text('.pinb b')))
    d.locator('[data-step=ride],#pinf button').first.click();d.wait_for_timeout(900);NOB('بالطريق');ck('بالطريق هم ما انخصم',bal(c,'c')==A0);d.evaluate("document.querySelector('[data-step=done]')?.click()");d.wait_for_timeout(1100);D1=bal(c,'d');shot(c,'done_w');c.click('[data-tz="br:fare|"]');c.wait_for_selector('#brpp')
    if c.locator('[data-tz="br:src|p"]').count():c.click('[data-tz="br:src|p"]')
    PIN(c);ck('بعد النهاية: التك تنخصم مرة وحدة والسائق يستلم',bal(c,'c')==(A0[0]-F,A0[1],None) and bal(c,'d')[2]==D1[2]+F==D0[2]+F-int(F*.15),(bal(c,'c'),A0,bal(c,'d'),D0));close(c,d,k);c.click('[data-a=pyo]');c.wait_for_timeout(200);c.click('#payb [data-pay=c]');c.wait_for_timeout(200)
    # نقد بالطلب، وبعدها من الرصيد بالنهاية
    ck('اختار نقد','نقد' in c.inner_text('.fee'),c.inner_text('.fee'));A0=bal(c,'c');D0=bal(c,'d');k=ride(c,d);run(c,d);F=h.db(c,k)['fare'];D1=bal(c,'d');ck('زرين بنهاية الرحلة',c.locator('.pvg .sq').count()==2,tx(c)[:400]);shot(c,'end_c');shot(d,'fee');ck('السائق زرين',d.locator('#feeb .pvg .sq').count()==2,d.inner_text('#feeb'));d.click('#feeb .pvg .sq:nth-child(2)');d.wait_for_timeout(300);shot(d,'fee_w');ck('ثلاث طرق بالمحفظة',d.locator('#feeb .wpk .sq').count()==3,d.inner_text('#feeb'))
    c.click('.pvg [data-pv=w]');c.wait_for_timeout(500);shot(c,'end_w');c.click('[data-tz="br:fare|"]');c.wait_for_selector('#brpp');shot(c,'pin');ck('صفحة الدفع',h2(c)=='دفع الأجرة' and c.locator('.srs button').count()==2 and c.locator('.srs button:nth-child(2)').is_disabled(),tx(c)[:300]);PIN(c,'9999');ck('رمز غلط ما يدفع',bal(c,'c')==A0 and 'غلط' in toast(c),toast(c));PIN(c);ck('انخصمت مرة وحدة',bal(c,'c')==(A0[0],A0[1]-F,None),(bal(c,'c'),A0,F));shot(c,'rcp');ck('إيصال الزبون',h2(c)=='الإيصال' and AF(F) in tx(c) and 'من الرصيد' in tx(c),tx(c));d.wait_for_selector('#brg');ck('وصلت للسائق كاملة بعد النسبة',bal(c,'d')[2]==D1[2]+F==D0[2]+F-int(F*.15),(bal(c,'d'),D1,D0));ck('الرحلة مدفوعة',h.db(c,k)['paid']=='ok' and h.db(c,k).get('pv')=='w',h.db(c,k));home(c);ck('ماكو زر دفع ثاني',c.locator('[data-tz="br:fare|"]').count()==0);close(c,d,k)
    # تك بنهاية الرحلة، والنت ينقطع بنص الدفع
    h.put(c,'users/'+I('c'),{'bal':5000});c.wait_for_timeout(300);k=ride(c,d);run(c,d);A0=bal(c,'c');D0=bal(c,'d');c.click('.pvg [data-pv=w]');c.wait_for_timeout(400);c.click('[data-tz="br:fare|"]');c.wait_for_selector('#brpp');c.click('[data-tz="br:src|p"]');c.wait_for_timeout(300);ck('زر الدفع يگول من التك','ادفع من التك' in tx(c));shot(c,'pin_p')
    c.evaluate("window.OFF=1;Object.defineProperty(navigator,'onLine',{get:()=>!window.OFF,configurable:true})");PIN(c);ck('بدون نت ما يندفع شي',bal(c,'c')==A0 and 'اتصال' in toast(c),(bal(c,'c'),toast(c)));c.evaluate('window.OFF=0');PIN(c);ck('رجع النت: التك تنخصم مرة وحدة',bal(c,'c')==(A0[0]-F,A0[1],None),(bal(c,'c'),A0));ck('السائق يستلم دينار كامل',bal(c,'d')[2]==D0[2]+F,(bal(c,'d'),D0));ck('إيصال بالتك','تك عندك هسه' in tx(c),tx(c));close(c,d,k)
    # موبايل الزبون طافي: رقمه السري على موبايل السائق، من التك
    h.put(c,'users/'+I('c'),{'bal':4000});k=ride(c,d);run(c,d);A0=bal(c,'c');D0=bal(c,'d');d.click('#feeb .pvg .sq:nth-child(2)');d.wait_for_timeout(300);d.click(f'#feeb [data-tz="br:dead|{k[6:]}"]');d.wait_for_selector('#brdp');shot(d,'dead');ck('ما يطلع رصيد الزبون للسائق','٩٬٠٠٠' not in tx(d) and AF(A0[1]) not in tx(d) and h2(d)=='رقمه السري',tx(d)[:300]);d.click('[data-tz="br:src|p"]');PIN(d,'2468','#brdp');ck('التك تنخصم والسائق يستلم',bal(c,'c')==(A0[0]-F,A0[1],None) and bal(c,'d')[2]==D0[2]+F,(bal(c,'c'),A0,bal(c,'d'),D0,toast(d)));shot(d,'dead_ok');close(c,d,k)
    # الأجرة بكارته الدائم
    k=ride(c,d);run(c,d);A0=bal(c,'c');D0=bal(c,'d');d.click('#feeb .pvg .sq:nth-child(2)');d.wait_for_timeout(300);d.click(f'#feeb [data-tz="br:crd|{k[6:]}"]');d.wait_for_timeout(1500);ck('الكاميرا ما فتحت: صفحة بنفس الاسم وزر الرقم',h2(d)=='كارت مشوار دائم' and d.locator('[data-tz="br:num0|"]').count()==1,(h2(d),tx(d)[:200]));d.click('[data-tz="br:num0|"]');d.fill('#brcn',K);d.click('#brc .main');d.wait_for_selector('#brdp');PIN(d,'1357','#brdp');ck('الأجرة من كارت الزبون',bal(c,'c')[1]==A0[1]-F and bal(c,'d')[2]==D0[2]+F,(bal(c,'c'),A0,toast(d)));close(c,d,k)
    # نقد
    k=ride(c,d);run(c,d);A0=bal(c,'c');d.click('#feeb .sqp1');d.wait_for_timeout(700);ck('استلمت النقد',h.db(d,k)['paid']=='ok' and h.db(d,k).get('pv')=='c' and bal(c,'c')==A0,h.db(d,k));close(c,d,k)
    # الكارت الدائم: شخص ثاني يستلم منه
    A0=bal(c,'c');m.wait_for_timeout(300)
    def crd(g,v,pin,ask=True):
        go(g,{'pg':'snd'});g.click('[data-tz="br:crd|"]');g.wait_for_timeout(1300);ck('عنوان من كارت مشوار',h2(g)=='من كارت مشوار',h2(g)) if ask else None;g.click('[data-tz="br:num0|"]');g.fill('#brcn',K);g.click('#brc .main');g.wait_for_timeout(700)
        if g.locator('#brtv').count()==0:return
        if ask:shot(g,'take')
        g.fill('#brtv',str(v));g.click('#brt .main');g.wait_for_timeout(400)
        if g.locator('#brqp').count()==0:return
        if ask:shot(g,'tpin')
        PIN(g,pin,'#brqp')
    crd(m,2000,'1111');ck('رمز الكارت غلط',bal(c,'c')==A0 and bal(c,'m')[1]==0 and 'غلط' in toast(m),toast(m));m.fill('#brqp','1357');PIN(m,'1357','#brqp');ck('التحويل: المضاف = المخصوم، مرة وحدة',bal(c,'c')[1]==A0[1]-2000 and bal(c,'m')[1]==2000 and bal(c,'c')[0]==A0[0],(bal(c,'c'),bal(c,'m'),toast(m)));shot(m,'take_ok');c.wait_for_timeout(500);ck('صاحب الكارت يوصله خبر','تحول مبلغ من كارتك' in (c.inner_text('#brg') if c.locator('#brg').count() else ''),'');shot(c,'own_msg',False);c.evaluate("document.querySelector('#brg button')?.click()")
    crd(m,9000,'1357',False);ck('حد اليوم للكارت',bal(c,'m')[1]==2000,(bal(c,'m'),toast(m)))
    go(c,{'pg':'stm'});c.wait_for_timeout(500);ck('حركات الرصيد بيها التحويل','من كارتك' in txm(c) and h2(c)=='حركات الرصيد',tx(c)[:500]);shot(c,'stm');go(c,{'pg':'log'});c.wait_for_timeout(500);ck('سجل التك بيه الأجور','أجرة' in txm(c) and h2(c)=='سجل التك',tx(c)[:500])
    # تك لسائق، ورصيد لزبون
    A0=bal(c,'c');D0=bal(c,'d');go(c,{'pg':'gft'});c.click('[data-tz="br:num|p"]');c.wait_for_timeout(400);ck('رقم محفظته: خانة الرقم بس',h2(c)=='رقم محفظته' and c.locator('#v video,[data-tz^="br:scan"]').count()==0,tx(c)[:200]);shot(c,'num')
    for ch in '33333334':c.locator('#brcn').press_sequentially(ch);h.put(d,'users/'+I('d'),{'zz':ch});c.wait_for_timeout(120)
    ck('ما ينمسح وهو يكتب',c.input_value('#brcn').replace(' ','')=='33333334',c.input_value('#brcn'));c.click('#brc .main');c.wait_for_selector('#brsv');shot(c,'sum');ck('الاسم يطلع قبل',"أبو علي" in tx(c) and h2(c)=='اهدي تك',tx(c)[:200]);c.fill('#brsv','500');c.click('#brs .main');c.wait_for_timeout(300);PIN(c);ck('التك وصلت',bal(c,'c')[0]==A0[0]-500 and bal(c,'d')[0]==D0[0]+500,(bal(c,'c'),bal(c,'d'),toast(c)))
    # فحص الأرصدة بالإدارة
    print('كلشي',bal(c,'c'),bal(c,'m'),bal(c,'d'))
    end()
