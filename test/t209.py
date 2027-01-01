from h import *
import re,time
# الدفعة ٢: موافقة السائق على الوجهة، «وصلت» بالمسافة، الانتظار بالذهاب والإياب
S='/tmp/p209_';I=lambda k:'u'+ph[k]
def go(g,a):g.evaluate("a=>{document.querySelector('#zz')?.remove();const b=document.createElement('button');b.id='zz';Object.assign(b.dataset,a);document.querySelector('#v').append(b);b.click()}",a);g.wait_for_timeout(350)
def geo(la,lo,acc=10):h.x.set_geolocation({'latitude':la,'longitude':lo,'accuracy':acc})
def tx(g):return g.inner_text('#v')
def cur(g):return next(((k,t) for k,t in h.trips(g).items() if t['status'] in('search','acc','here','ride','done')),(None,None))
def order(to,rt=False):
    c.select_option('[data-s=to]',to);c.wait_for_timeout(600)
    if rt:c.evaluate("[...document.querySelectorAll('#v [data-a=rt],#v [data-rt]')][0]?.click()");c.wait_for_timeout(500)
    c.click('[data-a=order]');d.wait_for_selector('[data-a=accept]');d.click('[data-a=accept]');d.wait_for_timeout(900);return cur(c)
with P() as p:
    db=seed(plan=85,crOn=True);db['drivers/'+I('d2')]['ok']=0;db['drivers/'+I('d')]['cr']=50000
    h=H(p,db);d=h.page('d');d.wait_for_timeout(600);d.click('[data-a=on]');w(d,'متاح');c=h.page('m');c.wait_for_timeout(1200)
    k,t=order('حي السعد');ck('الرحلة انقبلت',t and t['status']=='acc',t and t['status']);f0=t['fare'];cr0=h.db(d,'drivers/'+I('d'))['cr']
    # وصلت: بعيد
    at=t['from']['at'];geo(at[0]+.02,at[1]);d.wait_for_timeout(1500);v=tx(d);ck('الزر يبين الباقي','بعدك' in v and 'كم' in v,v[:400]);d.screenshot(path=S+'far.png')
    d.click('[data-a=arfar]');d.wait_for_timeout(300);ck('ما يشتغل وهو بعيد',h.db(d,k)['status']=='acc' and 'أقرب من' in toast(d),toast(d));ck('ماكو زر وصلت عادي',d.locator('[data-step=here]').count()==0)
    d.evaluate("(()=>{const o=confirm;window.confirm=()=>false;setTimeout(()=>window.confirm=o,600)})()");go(d,{'a':'nvs'});ck('وصلت من شاشة الطريق هم تلتزم بالمسافة',h.db(d,k)['status']=='acc',h.db(d,k)['status']);d.wait_for_timeout(700)
    d.click('[data-a=arman]');d.wait_for_timeout(700);T=h.db(d,k);ck('بمكان ثاني: يوصل بدون موقع',T['status']=='here' and T.get('hm')==True,T['status']);ck('انسجل للإدارة',any(q.startswith('ev/') and '_hm_' in q for q in h.db(d)),'');c.wait_for_selector('#arv');v=c.inner_text('#arv');ck('الزبون ينسأل','وصل السائق؟' in v and 'إي، وصل' in v and 'لا، بعده' in v and 'طابق' in v and 'السيارة موجودة' not in v,v);c.screenshot(path=S+'arv.png')
    c.click('[data-a=arno]');c.wait_for_timeout(700);T=h.db(c,k);ck('ما شافه: يرجع بالطريق',T['status']=='acc' and T['hm']==False and c.locator('#arv').count()==0,T['status']);d.wait_for_timeout(400);ck('السائق يعرف','بعدك ما وصلت' in toast(d),toast(d))
    geo(at[0]+.0009,at[1],700);d.wait_for_timeout(1200);ck('موقع ضعيف: الزر موجود ويگول يأكد','موقع موبايلك ضعيف' in tx(d) and d.locator('[data-a=arman]').count()==1,tx(d)[:300])
    # تغيير الوجهة
    c.click('[data-a=dch]');dch(c,'المشخاب');c.wait_for_timeout(900);c.screenshot(path=S+'ask0.png',full_page=True);ck('الزر يرسل طلب','أرسل الطلب' in c.inner_text('#dchb'));c.click('[data-a=dchok]');c.wait_for_timeout(700);T=h.db(c,k);ck('ما تتغير قبل الموافقة',T['to']['n']=='حي السعد' and T['fare']==f0 and T['chq']['st']=='ask',T.get('chq'));ck('الزبون ينتظر','ننتظر موافقة' in tx(c) and c.locator('[data-a=dch]').count()==0);c.screenshot(path=S+'wait.png')
    d.wait_for_selector('#chv');v=d.inner_text('#chv');ck('السائق يشوف المكان والأجرة','المشخاب' in v and 'حي السعد' in v and 'زيادة' in v,v);d.screenshot(path=S+'drv.png')
    d.reload();d.wait_for_selector('#chv');ck('بعد فتح التطبيق من جديد يبقى السؤال',True)
    d.click('[data-a=chno]');d.wait_for_timeout(600);T=h.db(d,k);ck('الرفض يبقي القديم',T['to']['n']=='حي السعد' and T['fare']==f0 and T['chq']['st']=='no' and d.locator('#chv').count()==0);c.wait_for_timeout(300);ck('الزبون يعرف بالرفض','ما وافق على التغيير' in tx(c),tx(c)[:300]);c.screenshot(path=S+'no.png');c.click('[data-a=chnok]');ck('يخفي الخبر','ما وافق على التغيير' not in tx(c))
    def ask(n='المشخاب'):c.click('[data-a=dch]');dch(c,n);c.wait_for_timeout(900);c.click('[data-a=dchok]');c.wait_for_timeout(600)
    ask();d.wait_for_selector('#chv');c.click('[data-a=chcan]');c.wait_for_timeout(500);ck('الزبون يلغي: تختفي من السائق',d.locator('#chv').count()==0 and h.db(c,k)['chq']['st']=='x')
    ask();d.wait_for_selector('#chv');d.evaluate("()=>{const b=document.querySelector('[data-a=chyes]');b.click();b.click();b.click()}");d.wait_for_timeout(900);T=h.db(d,k);ck('الموافقة تغير المكان والأجرة مرة وحدة',T['to']['n']=='المشخاب' and T['fare']>f0 and T['xf']==T['fare']-f0 and T['chq']['st']=='ok',(T['fare'],T.get('xf')));f1=T['fare'];ck('الزبون يعرف','وافق السائق' in toast(c),toast(c));ck('السائق ما ينذر مرتين',d.locator('[data-a=chok]').count()==0)
    # تحديد البيت بالضبط ما يحتاج موافقة
    if c.locator('[data-a=apx]').count():
        NOM['sub']='المشخاب';n0=h.db(c,k)['to'];c.click('[data-a=apx]');c.wait_for_timeout(900)
        if c.locator('#pk:not([hidden]) #pkok').count():c.wait_for_timeout(900);c.evaluate("document.querySelector('#pkok').disabled=false;document.querySelector('#pkok').click()");c.wait_for_timeout(1200)
        T=h.db(c,k);ck('البيت بالضبط ينحفظ بدون موافقة',T['to'].get('ap')==False and T['to']['n']==n0['n'] and T['fare']==f1,(T['to'],toast(c)));NOM['sub']='حي الأمير'
    else:ck('زر تحديد البيت',False,h.db(c,k)['to'])
    # الوصول العادي والرحلة
    geo(at[0]+.0009,at[1]);d.wait_for_timeout(1500);ck('قريب: الزر يشتغل',d.locator('[data-step=here]').count()==1,tx(d)[:300]);d.screenshot(path=S+'near.png');d.click('[data-step=here]');d.wait_for_timeout(700);T=h.db(d,k);ck('وصل بالموقع',T['status']=='here' and not T.get('hm'),T.get('hm'))
    if c.locator('#arv').count():c.click('#arv [data-a=ak]')
    d.wait_for_timeout(600)
    if c.locator('.pinb b').count():d.fill('#pinv',re.sub(r'\D','',c.inner_text('.pinb b')))
    d.locator('[data-step=ride],#pinf button').first.click();d.wait_for_timeout(900);T=h.db(d,k);ck('بدت',T['status']=='ride',(T['status'],toast(d)))
    d.evaluate("document.querySelector('[data-step=done],[data-a=end]')?.click()");d.wait_for_timeout(1200);T=h.db(d,k);cr1=h.db(d,'drivers/'+I('d'))['cr'];ck('خلصت والنسبة من الأجرة الجديدة',T['status']=='done' and cr0-cr1==int(f1*T['com']/100),(T['status'],cr0,cr1,T['com'],f1,toast(d)))
    # ذهاب وإياب
    d.evaluate("document.querySelector('[data-paid]')?.click()");d.wait_for_timeout(600);h.put(c,k,{'status':'closed','paid':'ok'});c.wait_for_timeout(900);go(c,{'nav':'home'});go(d,{'nav':'home'});geo(at[0],at[1]);d.wait_for_timeout(600)
    if d.locator('[data-a=on]').count():d.click('[data-a=on]')
    c.wait_for_timeout(800);c.select_option('[data-s=to]','حي السعد');c.wait_for_timeout(500);c.click('[data-a=rt1]');c.wait_for_timeout(500);ck('شرح الانتظار قبل الطلب','١٥ دقيقة انتظار مجاناً' in tx(c) and '٥٠٠' in tx(c),tx(c)[:600]);c.screenshot(path=S+'rt0.png',full_page=True);c.click('[data-a=order]');d.wait_for_selector('[data-a=accept]');d.screenshot(path=S+'rtnew.png');d.click('[data-a=accept]');d.wait_for_timeout(900)
    k=[q for q,t in h.trips(c).items() if t['status']=='acc'][0];T=h.db(c,k);f=T['fare'];ck('ضعف الأجرة',f==2*f0,f);cr0=h.db(d,'drivers/'+I('d'))['cr'];d.wait_for_timeout(500);d.click('[data-step=here]');d.wait_for_timeout(900)
    if c.locator('.pinb b').count():d.fill('#pinv',re.sub(r'\D','',c.inner_text('.pinb b')))
    d.locator('[data-step=ride],#pinf button').first.click();d.wait_for_timeout(900);ck('زر أبدأ الانتظار',d.locator('[data-a=wsgo]').count()==1 and h.db(d,k)['status']=='ride',h.db(d,k)['status'])
    to=h.db(d,k)['to']['at'];geo(to[0],to[1]);till=0
    while till<20 and not h.db(d,k).get('ws'):d.wait_for_timeout(400);till+=1
    T=h.db(d,k);ck('الانتظار يبدي وحده بالوجهة',bool(T.get('ws')),T.get('ws'));v=tx(d);ck('الوقت يطلع','الانتظار هسه' in v and 'مجاناً' in v,v[:500]);g=d;g.evaluate("document.querySelector('#toast').hidden=true;[...document.querySelectorAll('#v h3')].find(x=>x.textContent.includes('ذهاب وإياب'))?.scrollIntoView({block:'start'});scrollBy(0,-90)");g.wait_for_timeout(250);g.screenshot(path=S+'ws.png');ck('الزبون يشوف الوقت','الانتظار هسه' in tx(c),tx(c)[:400])
    # ٤٦ دقيقة
    ws=T['ws'];ws2=({**ws,'ms':ws['ms']-46*6e4} if isinstance(ws,dict) and 'ms' in ws else {**ws,'__t':ws['__t']-46*60000} if isinstance(ws,dict) and '__t' in ws else ws-46*60000 if not isinstance(ws,dict) else ws);h.put(d,k,{'ws':ws2});d.wait_for_timeout(700);v=tx(d);ck('زايد ١٥٠٠','١٬٥٠٠' in v,(ws,v[:500]));g=d;g.evaluate("document.querySelector('#toast').hidden=true;[...document.querySelectorAll('#v h3')].find(x=>x.textContent.includes('ذهاب وإياب'))?.scrollIntoView({block:'start'});scrollBy(0,-90)");g.wait_for_timeout(250);g.screenshot(path=S+'wx.png')
    d.evaluate("()=>{const b=document.querySelector('[data-a=wego]');b.click();b.click()}");ck('الزبون ما عنده زر الرجعة',c.locator('[data-a=wego]').count()==0);d.wait_for_timeout(900);T=h.db(d,k);ck('انضاف مرة وحدة',T['fare']==f+1500 and T['wx']==1500 and T['xf']==1500 and T.get('we'),(T['fare'],T.get('wx'),T.get('xf')));ck('الزبون يشوف الزيادة','انتظار زايد' in tx(c),tx(c)[:400]);g=c;g.evaluate("document.querySelector('#toast').hidden=true;[...document.querySelectorAll('#v h3')].find(x=>x.textContent.includes('ذهاب وإياب'))?.scrollIntoView({block:'start'});scrollBy(0,-90)");g.wait_for_timeout(250);g.screenshot(path=S+'back.png')
    geo(at[0],at[1]);d.wait_for_timeout(600);d.evaluate("document.querySelector('[data-step=done]')?.click()");d.wait_for_timeout(1300);T=h.db(d,k);cr1=h.db(d,'drivers/'+I('d'))['cr'];ck('خلصت، والنسبة من المجموع',T['status']=='done' and cr0-cr1==int((f+1500)*T['com']/100),(T['status'],cr0-cr1,T['fare'],T['com'],toast(d)))
    end()
