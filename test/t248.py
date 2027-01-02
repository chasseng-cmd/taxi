from h import *
# «حجوزاتي»: الحجز اللي انقبل يطلع للزبون وللسائق ولحساب المدير بدوريه، بالرئيسية وبرحلاتي ومن الإشعار
I=lambda k:'u'+ph[k];tx=lambda g:g.inner_text('#v');S='/tmp/p248_'
go=lambda g,**d:(g.evaluate("d=>{document.querySelector('#zz')?.remove();const b=document.createElement('button');b.id='zz';Object.assign(b.dataset,d);document.querySelector('#v').append(b);b.click()}",d),g.wait_for_timeout(700))
def book(g):
    g.click('[data-svc=b]');g.wait_for_timeout(500);g.select_option('[data-s=to]','المشخاب');g.wait_for_timeout(500)
    t=g.evaluate("()=>{const d=new Date(Date.now()+6*36e5),p=n=>String(n).padStart(2,'0');return `${d.getFullYear()}-${p(d.getMonth()+1)}-${p(d.getDate())}T${p(d.getHours())}:${p(d.getMinutes())}`}");g.fill('[data-px=at]',t);g.press('[data-px=at]','Tab');g.wait_for_timeout(300);g.click('[data-a=book]');g.wait_for_timeout(1200);return[k for k,v in h.db(g).items() if k.startswith('bk/')][-1]
def page(g,nm,who,n=1):
    ck(nm+': بطاقة بأول الرئيسية',g.locator('#v .bkn').count()==1 and who in g.inner_text('#v .bkn'),tx(g)[:200]);g.click('#v .bkn .bkh');g.wait_for_timeout(600);X=tx(g);ck(nm+': صفحة حجوزاتي','حجوزاتي' in X and who in X and g.locator('#v [data-bk]').count()>=1 and g.evaluate('document.documentElement.scrollWidth')<=390,X[:300])
    g.click('#v [data-a=back]');g.wait_for_timeout(600);ck(nm+': رجوع للرئيسية',g.locator('#v .bkn').count()==1);g.click('[data-nav=past]');g.wait_for_timeout(700);ck(nm+': وبرحلاتي',g.locator('#v [data-pg=bkm]').count()==1 and 'حجوزاتي' in tx(g),tx(g)[:150])
with P() as p:
    db=seed(plan=85,crOn=True)
    for k in('d','d2'):db['drivers/'+I(k)].update(cr=50000)
    db['drivers/'+I('a')]={**db['drivers/'+I('d')],'name':'غسان السائق','phone':ph['a'],'plate':'نجف 55566'}
    h=H(p,db);h.asel=True;m=h.page('m');d=h.page('d');m.wait_for_timeout(1500);d.wait_for_timeout(600)
    ck('بدون حجز ماكو بطاقة',m.locator('#v .bkn').count()==0);k=book(m);ck('قبل القبول: بالانتظار','بانتظار سائق يقبل' in m.inner_text('#v .bkn'),toast(m))
    d.wait_for_selector('[data-bk^="ok|"]');d.click('[data-bk^="ok|"]');d.wait_for_timeout(1000);ck('السائق يعرف وين يلگاه','رحلاتي' in toast(d),toast(d));m.wait_for_timeout(600);ck('الزبون: قبل الحجز','السائق قبل الحجز' in m.inner_text('#v .bkn'),m.inner_text('#v .bkn'));m.evaluate('scrollTo(0,0)');m.screenshot(path=S+'1.png')
    page(m,'الزبون','أبو علي');page(d,'السائق','مهند');go(m,nav='home');m.click('#v .bkn .bkh');m.wait_for_timeout(500);m.screenshot(path=S+'2.png');go(d,nav='home');d.evaluate("document.querySelector('.bkn').scrollIntoView({block:'center'})");d.wait_for_timeout(300);d.screenshot(path=S+'3.png');ck('بالصفحة: لوحة السيارة','١١١٢٢' in tx(m) or '11122' in tx(m),tx(m))
    # الإشعار يفتح الحجز
    go(m,nav='home');m.evaluate("()=>navigator.serviceWorker?.dispatchEvent?.(new MessageEvent('message',{data:{push:'bk'}}))");m.wait_for_timeout(700);ck('الإشعار يفتح حجوزاتي','حجوزاتي' in tx(m)[:60],tx(m)[:80])
    # المدير كزبون
    a=h.page('a');a.wait_for_timeout(1500);a.click('#adb [data-mode=c]');a.wait_for_timeout(1500);ck('المدير: ما يشوف حجز غيره',a.locator('#v .bkn').count()==0);k2=book(a);ck('المدير كزبون: حجزه يطلع',a.locator('#v .bkn').count()==1,tx(a)[:200]);go(d,nav='home');d.wait_for_selector('[data-bk^="ok|"]');d.click('[data-bk^="ok|"]');d.wait_for_timeout(1000);a.wait_for_timeout(600);page(a,'المدير كزبون','أبو علي');a.screenshot(path=S+'4.png')
    d.evaluate("scrollTo(0,0)");ck('السائق: اثنين',"كل حجوزاتي" in d.inner_text('#v .bkn'),d.inner_text('#v .bkn'))
    # المدير كسائق
    go(m,nav='home');
    k3=book(m);a.click('#adb [data-mode=d]');a.wait_for_timeout(2000);ck('المدير كسائق: حجزه كزبون ما يجيه',a.locator('#v .bkn').count()==0,tx(a)[:200]);a.wait_for_selector(f'[data-bk="ok|{k3[3:]}"]');a.click(f'[data-bk="ok|{k3[3:]}"]');a.wait_for_timeout(1000);page(a,'المدير كسائق','مهند');a.click('#adb [data-mode=c]');a.wait_for_timeout(1500);ck('ويرجع زبون: حجزه هو','أبو علي' in a.inner_text('#v .bkn'))
    # قريب الموعد: الأزرار بالرئيسية
    h.put(d,k,{'when':TS(now()+1800000)});d.wait_for_timeout(900);ck('قبل ساعة: آني جاي وطلعت بالرئيسية',d.locator('#v .bkn [data-bk^="sure|"]').count()==1 and d.locator('#v .bkn [data-bk^="go|"]').count()==1,d.inner_text('#v .bkn'));d.click('#v .bkn [data-bk^="sure|"]');d.wait_for_timeout(800);go(m,nav='home');ck('الزبون: أكد إنه جاي','أكد إنه جاي' in m.inner_text('#v .bkn'),m.inner_text('#v .bkn'))
    d.click('#v .bkn [data-bk^="go|"]');d.wait_for_timeout(1500);ck('الرحلة بدت بدون موافقة ثانية',h.db(d,'trips/'+k[3:])['status']=='acc' and m.locator('.cfb').count()==0,toast(d))
    # الملغي ينزل للسابقة
    a.click('#v .bkn .bkh');a.wait_for_timeout(500);a.on('dialog',lambda q:None);a.click('#v [data-bk^="cx|"]');a.wait_for_timeout(900);ck('الملغي بالسابقة','الحجوزات السابقة' in tx(a) and 'ملغي' in tx(a),tx(a)[:300]);end()
