from h import *
import base64
# الأرقام: كلها تنعرض عربي بالخط، والنص والنسخ والروابط والكتابة ما تتغير
NOT="""()=>{const o=[],w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){const e=n.parentElement;if(!e||!e.offsetParent||/^(SCRIPT|STYLE)$/.test(e.tagName)||!/\\d/.test(n.data))continue;const ar=getComputedStyle(e).fontFamily.startsWith('TKD'),mix=/[A-Za-z].*\\d|\\d.*[A-Za-z]/.test(n.data);if(!ar&&!(e.closest('.lt')))o.push(n.data.trim().slice(0,50));if(ar&&mix&&e.closest('bdi'))o.push('خليط '+n.data.slice(0,40))}
for(const i of document.querySelectorAll('input'))if(i.offsetParent&&!i.matches('.lt')&&i.type!=='password'&&!getComputedStyle(i).fontFamily.startsWith('TKD'))o.push('خانة '+(i.id||i.type));return o}"""
S='/tmp/p194_'
def look(g,n,shot=1):
    g.wait_for_timeout(120);x=g.evaluate(NOT);ck('أرقام عربية '+n,not x,x[:6]);ck('عرض '+n,wide(g)<=390,wide(g))
    if shot:g.screenshot(path=S+n+'.png')
with P() as p:
    I=lambda k:'u'+ph[k];n=now();db=seed(plan=85,tcOn=True,cards=True,wa='07800000000',pays=[{'n':'ماستر','a':'IQ98 1234 5678'},{'n':'زين كاش','a':'07800000000'}]);db['drivers/'+I('d')].update(cr=50000)
    db['users/'+I('c')].update(cb=20000,bal=12500)
    for i,(k,nm,w,v,f) in enumerate((('wd','مهند كريم','عمولة 500: زين كاش: 07800000000',-5000,'cb'),('wd','أبو علي','عمولة 1500: ماستر: 07800000000',-15000,'cr'),('top','نور حسين','بطريقة «زين كاش»',10000,'cb'),('top','أبو حسن','بالماستر',25000,'cr'))):db['ledger/L%d'%i]={'uid':I('c'),'name':nm,'k':k,'w':w,'n':v,'f':f,'by':'','at':TS(n-i*60000)}
    h=H(p,db);h.keep=True;a=h.page('a');a.wait_for_timeout(800);ck('الخط انفتح',a.evaluate("document.fonts.load('500 20px TKD','1').then(l=>l.length>0)"))
    # الشكل المرسوم: 1 يطلع نفس ١
    ck('١ مثل 1',a.evaluate("async()=>{await Promise.all(['500','700'].map(w=>document.fonts.load(w+' 40px TKD','1')));const d=t=>{const c=document.createElement('canvas');c.width=400;c.height=60;const x=c.getContext('2d');x.direction='ltr';x.font='500 40px TKD';x.fillText(t,5,45);return c.toDataURL()};return d('4,500')===d('٤٬٥٠٠')&&d('1')!==d('2')}"))
    hub=lambda:(a.evaluate("document.querySelector('[data-nav=hub]').click()"),a.wait_for_timeout(300));hub();look(a,'إدارة')
    a.locator('#v [data-sec=crq]').first.evaluate('x=>x.click()');a.wait_for_timeout(1200);t=a.inner_text('#tpw');ck('النص نفسه ما تغير','4,500' in t and '2026/' in t or '/' in t,t[:200]);look(a,'تعبئة_وسحب',0);a.screenshot(path=S+'تعبئة_وسحب.png',full_page=True)
    for k in ('tpw','tpa'):
        a.click(f'[data-pdf={k}]');a.wait_for_selector(f'[data-a=sh{k}]',timeout=20000);b=a.evaluate(f"fetch(document.querySelector('#{k} a[download]').href).then(r=>r.arrayBuffer()).then(b=>btoa(Array.from(new Uint8Array(b),c=>String.fromCharCode(c)).join('')))");b=base64.b64decode(b);i=b.index(b'\xff\xd8\xff');open(S+k+'.jpg','wb').write(b[i:b.index(b'\nendstream',i)]);ck('ملف '+k,len(b)>9000)
    for k in a.evaluate("[...document.querySelectorAll('[data-sec]')].length") and ['drv','reg','rep','bal','price','find','cards','balk','cost']:
        hub();q=a.locator(f'#v [data-sec="{k}"]')
        if q.count():q.first.evaluate('x=>x.click()');a.wait_for_timeout(600);look(a,'إدارة_'+k)
    # البحث بالنوعين
    hub();a.locator('#v [data-sec=find]').first.evaluate('x=>x.click()');a.wait_for_timeout(400);R=[]
    for q in('07705550103','٠٧٧٠٥٥٥٠١٠٣'):a.fill('#fdq',q);a.press('#fdq','Enter');a.wait_for_timeout(1500);R.append('نور حسين' in a.inner_text('#v'))
    ck('البحث بالنوعين',R==[True,True],R)
    c=h.page('c');look(c,'الرئيسية');c.evaluate("document.querySelector('[data-nav=acc]').click()");c.wait_for_timeout(400);look(c,'حسابي')
    for k in('wal','wd','snd','mov','stm','pts'):
        q=c.locator(f'#v [data-pg="{k}"]')
        if q.count():q.first.evaluate('x=>x.click()');c.wait_for_timeout(500);look(c,'صفحة_'+k)
        c.evaluate("document.querySelector('[data-nav=acc]').click()");c.wait_for_timeout(250)
    ck('رابط الاتصال ما تغير',all(all(ord(z)<128 for z in u) for u in c.evaluate("[...document.querySelectorAll('a[href^=\"tel:\"]')].map(x=>x.getAttribute('href'))")))
    # خانة العدد تقبل النوعين
    c.evaluate("()=>{const i=document.createElement('input');i.type='text';i.dataset.nu='';i.id='zz';document.body.append(i);i.focus()}");c.keyboard.insert_text('٥٠');c.keyboard.type('00');ck('خانة العدد',c.evaluate("document.getElementById('zz').value")=='5000',c.evaluate("document.getElementById('zz').value"))
    # نافذة التأكيد
    m=c.evaluate("()=>new Promise(r=>r(1))");ds=[];c.on('dialog',lambda d:ds.append(d.message));c.evaluate("confirm('إيقاف 25,000 يوم 2026/12/30 رقم M01-001؟')");c.wait_for_timeout(300);ck('نافذة التأكيد',ds and '٢٥٬٠٠٠' in ds[0] and '٢٠٢٦/١٢/٣٠' in ds[0] and 'M01-001' in ds[0],ds)
end()
