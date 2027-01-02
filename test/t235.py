import os
os.environ['SV']='1'
from h import *
# حساب الرصيد بالسيرفر من الشاشات: رقم غلط، انقطاع النت، نفس العملية ما تنخصم مرتين، والسيرفر مطفي يرجع على الطريقة القديمة
I=lambda k:'u'+ph[k];tx=lambda g:g.inner_text('#v')
def go(g,a):g.evaluate("a=>{document.querySelector('#zz')?.remove();const b=document.createElement('button');b.id='zz';Object.assign(b.dataset,a);document.querySelector('#v').append(b);b.click()}",a);g.wait_for_timeout(700)
ops=lambda g:[o[0] for o in g.evaluate('window.__sv')]
def pay(g,p):g.fill('#brpp',p);g.locator('#brp button').first.click();g.wait_for_timeout(900)
with P() as p:
    db=seed(plan=85,tcOn=True,cards=True,rate={'whN':0});C,M,D=I('c'),I('m'),I('d')
    db['users/'+C].update(cb=20000,bal=2000);db['users/'+M].update(cb=0)
    for k in'cmd':db['upin/'+I(k)]={'c':'2468','n':0,'g':'','by':'','at':TS(now()),'tr':''}
    for k,w8,nm,r in(('c','11111118','نور','c'),('m','22222226','مهند','c'),('d','33333334','أبو علي','d')):db['dc/'+w8]={'u':I(k),'nm':nm,'r':r}
    db['trips/t1']={'status':'done','created':TS(now()-9e5),'fare':3000,'com':15,'comp':False,'cust':C,'custName':'نور حسين','custG':'f','offer':D,'drv':{'name':'أبو علي','car':'','plate':'','phone':'','fem':False,'photo':''},'from':{'n':'حي الأمير','a':'','at':[32.03,44.36]},'to':{'n':'حي السعد','a':'','at':[32.0,44.33]},'dloc':None,'code':'1111','pay':'c','paid':'cash','label':'','kind':'s','msgs':[],'tried':[],'rate':5,'cp':450}
    h=H(p,db);h.keep=True;c=h.page('c');c.wait_for_timeout(1200);u=lambda k:h.db(c,'users/'+I(k))
    # أجرة: رقم غلط ثم صحيح
    go(c,{'tz':'br:fare|'});c.wait_for_timeout(400);pay(c,'1111');ck('رقم غلط: كم محاولة باقية','باقيلك ٤ محاولات' in toast(c) and u('c')['cb']==20000 and h.db(c,'upin/'+C)['n']==1,toast(c));ck('الخانة تفرغ',c.input_value('#brpp')=='')
    c.evaluate('window.__svNet=1;window.__svLate=1');pay(c,'2468');ck('انقطع الرد بعد ما وصلت',u('c')['cb']==17000 and 'ما ينخصم مرتين' in toast(c),(u('c')['cb'],toast(c)))
    if c.locator('#brpp').count():pay(c,'2468')
    ck('الإعادة ما تخصم مرتين',u('c')['cb']==17000 and h.db(c,'tcx/t1')['st'] in('ok','paid'),u('c')['cb']);ck('مشت بالسيرفر',ops(c).count('fare')>=3,ops(c))
    d=h.page('d');d.wait_for_timeout(1500);ck('السائق يستلم وحده',h.db(d,'tcx/t1')['st']=='paid' and h.db(d,'drivers/'+D)['cr']==23000 and 'got' in ops(d),(h.db(d,'drivers/'+D)['cr'],ops(d)))
    # تك لدينار وهدية
    r=c.evaluate("async()=>{const m=await import(performance.getEntriesByType('resource').map(r=>r.name).find(n=>/\\/app\\.js/.test(n)));window.__svNet=1;window.__svLate=1;const a=await m.sv('gift',{p:'07705550104',v:500},{id:'giftaaaa1'}),b=await m.sv('gift',{p:'07705550104',v:500},{id:'giftaaaa2'}),d=await m.sv('gift',{p:'07705550104',v:500},{id:'giftaaaa3'});return[a,b&&b.id,d&&d.id]}")
    ck('ضاع الرد وعادها: نفس رقم العملية، وبعدها عملية جديدة',r==[False,'giftaaaa1','giftaaaa3'] and u('c')['bal']==1000,(r,u('c')['bal']))
    # الإدارة تطفيه: يرجع على القديم
    a=h.page('a');a.evaluate("window.confirm=()=>true");a.wait_for_timeout(1200);go(a,{'sec':'secu'});a.wait_for_timeout(900);X=tx(a);ck('شاشة الأمان','حساب الرصيد بالسيرفر' in X and 'كل دفع وشحن وتحويل ينحسب بالسيرفر' in X,X[:300]);a.locator('[data-a=svt]').scroll_into_view_if_needed();a.screenshot(path='/tmp/p235a.png')
    a.click('[data-a=svt]');a.wait_for_timeout(700);ck('انطفى',h.db(a,'config/main')['sv']==False);n=len(ops(c));r=c.evaluate("async()=>{const m=await import(performance.getEntriesByType('resource').map(r=>r.name).find(n=>/\\/app\\.js/.test(n)));return m.sv('merge')}");ck('والتطبيق يرجع للطريقة القديمة',r is None and len(ops(c))==n)
    a.fill('#ack','abc');a.click('[data-a=acs]');a.wait_for_timeout(300);ck('مفتاح غلط ما ينحفظ','مو مفتاح' in toast(a) and not h.db(a,'config/main').get('acK'));ck('العرض',wide(a)<=390)
end()
