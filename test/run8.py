from playwright.sync_api import sync_playwright as P
import json
APP='/home/claude/real/app/';T='/home/claude/real/test/'
def serve(r):
    u=r.request.url
    if 'config.js' in u:return r.fulfill(content_type='text/javascript',body='export const firebaseConfig={apiKey:"x"}')
    if 'firebasejs' in u:return r.fulfill(content_type='text/javascript',path=T+'mock.js')
    if 'leaflet.min.js' in u:return r.fulfill(path='/tmp/leaflet.min.js',headers={'access-control-allow-origin':'*','content-type':'text/javascript'})
    if 'leaflet.min.css' in u:return r.fulfill(path='/tmp/leaflet.min.css',headers={'access-control-allow-origin':'*','content-type':'text/css'})
    if 'app.test' in u:
        n=u.split('/')[-1].split('?')[0] or 'index.html';return r.fulfill(path=APP+n) if n in('index.html','app.js','manifest.webmanifest') or 'icon' in n else r.fulfill(status=404)
    if 'nominatim' in u:return r.fulfill(json={'name':'شارع','address':{'suburb':'حي الأمير'}})
    if 'router.project' in u:return r.fulfill(json={'routes':[{'distance':81000,'geometry':{'coordinates':[[44.33,32.0],[44.2,32.3],[44.025,32.616]]}}]})
    if 'fonts.g' in u:return r.continue_()
    r.abort()
def ORD(g):
    if g.locator('[data-a=order]').is_disabled():g.select_option('[data-s=to]','المناذرة')
    g.click('[data-a=order]')
er=[]
with P() as p:
    b=p.chromium.launch();x=b.new_context(viewport={'width':390,'height':844},permissions=['geolocation'],geolocation={'latitude':32.0,'longitude':44.33});x.route('**/*',serve)
    SH={'نورfFalse':'h2.png','عليmFalse':'h3.png','حيدر <b>fTrue':'h4.png'}
    def page(n):
        g=x.new_page();g.on('pageerror',lambda e:er.append(n+str(e)));g.on('console',lambda m:er.append(n+m.text) if m.type=='error' and 'net::' not in m.text and '404' not in m.text else None);g.add_init_script('window.__n=0;const s0=HTMLMediaElement.prototype.play;HTMLMediaElement.prototype.play=function(){window.__n++;return s0.call(this)}');g.goto('https://app.test/');g.wait_for_selector('#auth');g.screenshot(path='h1.png',full_page=True) if n=='c ' else 0;return g
    def reg(g,phone,name,d=None,k='f'):
        g.click('[data-a=reg]')
        if d:g.click('[data-reg=d]')
        elif k=='m':g.click('[data-reg=m]')
        g.fill('#name',name);g.fill('#phone',phone);g.fill('#pass','secret1')
        if d and d[2]=='0':
            g.click('#auth .main');g.wait_for_timeout(100);print('needs photo:',g.inner_text('#toast')) if g.is_visible('#toast') else None
            g.set_input_files('#pic',T+'ph.jpg');g.wait_for_selector('#pic-v img')
        if d:g.fill('#car',d[0]);g.fill('#plate',d[1]);g.select_option('#fem',d[2]);g.fill('#payto',d[3])
        g.click('#auth .main');g.wait_for_selector('[data-a=hi]')
        if f'{name}{k}{bool(d)}' in SH:g.screenshot(path=SH[f'{name}{k}{bool(d)}'],full_page=True)
        g.click('[data-a=hi]')
    w=lambda g,t:g.wait_for_function('t=>document.querySelector("#v").innerText.includes(t)',arg=t,timeout=6000)
    d1=page('d1 ');d1.screenshot(path='s0.png');reg(d1,'٠٧٧٠٥٥٥٠١٠١','حيدر <b>',('كورولا صفراء','نجف 111','0',''));w(d1,'بانتظار الموافقة')
    d2=page('d2 ');reg(d2,'07705550102','زينب',('سيراتو','نجف 222','1','wallet-0102'));w(d2,'بانتظار الموافقة')
    a=page('a ');a.evaluate("()=>{const d=JSON.parse(localStorage.db);d['admins/u07705550100']={};localStorage.db=JSON.stringify(d)}");reg(a,'07705550100','المدير');w(a,'لوحة الإدارة')
    for i in range(2):a.click('[data-ok]');a.wait_for_timeout(200)
    a.fill('[data-pay]','4111 1111 1111 1111');a.press('[data-pay]','Tab');a.wait_for_timeout(200);print('card blocked:',a.inner_text('#toast'))
    a.fill('[data-pay]','https://pay.example/najaf');a.press('[data-pay]','Tab');a.wait_for_timeout(400)
    w(d1,'باقي ٣٠');print('free trial ok')
    a.fill('[data-rate=off]','20');a.press('[data-rate=off]','Tab');a.wait_for_timeout(500);print(d1.inner_text('.card'))
    a.evaluate("()=>{const d=JSON.parse(localStorage.db);d['drivers/u07705550102'].sub={__t:Date.now()-1e6};localStorage.db=JSON.stringify(d)}");d2.reload();w(d2,'منتهي');d2.click('[data-a=claim]');w(a,'يگول دفع');a.reload();w(a,'يگول دفع');a.once('dialog',lambda q:q.accept());a.click('[data-subok]');w(d2,'باقي ٣٠')
    d1.reload();w(d1,'باقي');d1.click('[data-a=on]');w(d1,'متاح')
    x.set_geolocation({'latitude':32.05,'longitude':44.35});d2.reload();w(d2,'باقي');d2.click('[data-a=on]');w(d2,'متاح')
    x.set_geolocation({'latitude':32.001,'longitude':44.331})
    c=page('c ');reg(c,'07705550103','نور');w(c,'إلى وين');c.wait_for_timeout(300);print(c.inner_text('.pr'))
    c.select_option('[data-s=to]','كربلاء');c.wait_for_timeout(500);print(c.inner_text('.pr'));c.screenshot(path='s1.png',full_page=True)
    c.select_option('[data-s=to]','حي النصر');sh=lambda g:'طلب جديد' in g.inner_text('#v')
    def ask(g,want,pay):
        if want is not None:g.click(f'[data-want="{want}"]')
        g.select_option('[data-s=pay]',pay);ORD(g);g.wait_for_timeout(500);r=(sh(d1),sh(d2),g.inner_text('#toast')[:20] if g.is_visible('#toast') else '');return r
    def cancel(g):g.click('[data-a=cancel]');w(g,'إلى وين')
    print('man/cash',ask(c,'m','c'));cancel(c);print('woman/cash',ask(c,'f','c'));cancel(c);print('any/cash->near d1',ask(c,'','c'));cancel(c)
    print('any/master->d2 has account',ask(c,'','m'));cancel(c)
    print('man/master none',ask(c,'m','m'))
    d1.fill('[data-mypay]','4111111111111111');d1.press('[data-mypay]','Tab');d1.wait_for_timeout(200);print(d1.inner_text('#toast')[:25])
    d1.fill('[data-mypay]','wallet-0101');d1.press('[data-mypay]','Tab');d1.wait_for_timeout(500);print('after account',ask(c,'m','m'));cancel(c)
    c.click('[data-want="f"]');c.wait_for_timeout(100);c.screenshot(path='s1.png',full_page=True)
    print(ask(c,'f','m'));d2.click('[data-a=accept]');w(c,'رمز الرحلة');c.screenshot(path='s2.png',full_page=True)
    for i in range(3):d2.click('[data-step]');d2.wait_for_timeout(300)
    w(c,'wallet-0102');c.click('[data-a=paid]');w(c,'بانتظار تأكيد السائق');w(d2,'تحويلات بانتظار');c.screenshot(path='s3.png',full_page=True);d2.screenshot(path='s4.png',full_page=True);d2.click('[data-paid]');w(c,'تم تأكيد');c.click('[data-a=close]');w(c,'إلى وين')
    e=page('e ');reg(e,'07705550104','علي',k='m');w(e,'إلى وين');print('man sees choice:',e.locator('[data-want]').count())
    a.click('[data-mode=c]');w(a,'إلى وين');a.wait_for_timeout(300);a.screenshot(path='s1.png',full_page=True)
    a.select_option('[data-s=pay]','c');ORD(a);w(a,'ندور');a.click('[data-a=cancel]');w(a,'إلى وين')
    a.click('[data-mode=d]');w(a,'سجل سيارتك');a.set_input_files('#pic',T+'ph.jpg');a.wait_for_selector('#pic-v img');a.fill('#car','كيا');a.fill('#plate','9');a.screenshot(path='s2.png',full_page=True);a.click('#mycar .main');w(a,'بانتظار الموافقة');a.click('[data-mode=a]');w(a,'لوحة الإدارة');a.click('[data-ok]');a.wait_for_timeout(300);a.click('[data-mode=d]');w(a,'باقي ٣٠');a.click('[data-a=on]');w(a,'متاح');a.screenshot(path='s3.png',full_page=True);a.click('[data-mode=a]');w(a,'لوحة الإدارة');a.wait_for_timeout(300);a.screenshot(path='s4.png');print('live left:',a.evaluate("Object.keys(JSON.parse(localStorage.db)).filter(k=>k.startsWith('live/')).length"), e.locator('[data-mode]').count())
    d2.reload();w(d2,'إضافة صورة');d2.set_input_files('#mypic',T+'ph.jpg');w(d2,'بانتظار موافقة');w(a,'رفع صورة جديدة');a.screenshot(path='s2.png',full_page=True);a.click('[data-picok]');w(d2,'تغيير الصورة');d2.screenshot(path='s3.png',full_page=True)
    d2.click('[data-a=on]');w(d2,'متاح');d2.wait_for_timeout(300);c.click('[data-want="f"]');c.select_option('[data-s=pay]','c');ORD(c);w(d2,'طلب جديد');d2.wait_for_timeout(5200);n1=d2.evaluate('window.__n');d2.click('[data-a=accept]');w(c,'رمز الرحلة');n2=d2.evaluate('window.__n');d2.wait_for_timeout(4500);d1.click('[data-a=tips]');d1.screenshot(path='z2.png',full_page=True);d1.click('[data-a=tips]');print('beeps while waiting',n1,'after accept',d2.evaluate('window.__n')-n2,d2.title());print('photo to customer',c.locator('.trk img.face').count(), 'KB', d2.evaluate("Object.entries(JSON.parse(localStorage.db)).filter(([k])=>k.startsWith('drivers/')).map(([k,v])=>(v.photo||'').length/1024|0)"));c.wait_for_timeout(200);c.screenshot(path='s1.png',full_page=True)
    c.fill('#ttext','وين صرت؟');c.click('#tform button');w(d2,'وين صرت؟');d2.fill('#ttext','دقيقة');c.fill('#ttext','اوك <b>');c.press('#ttext','Enter');w(d2,'اوك <b>');print('driver draft kept:',d2.input_value('#ttext'));d2.press('#ttext','Enter');w(c,'دقيقة')
    c.screenshot(path='s1.png',full_page=True)
    c.click('#supb');w(c,'محادثة مباشرة');print('empty contact',c.locator('#v a').count());c.click('[data-a=supback]')
    a.fill('[data-ct=tel]','123');a.press('[data-ct=tel]','Tab');a.wait_for_timeout(200);print(a.inner_text('#toast'))
    a.fill('[data-ct=tel]','٠٧٧٠٥٥٥٠٩٠٠');a.press('[data-ct=tel]','Tab');a.wait_for_timeout(300);a.fill('[data-ct=wa]','+964 770 555 0901');a.press('[data-ct=wa]','Tab');a.wait_for_timeout(300)
    c.click('#supb');w(c,'اكتب مشكلتك');c.fill('#stext','نسيت غرض بالسيارة');c.click('#sform button');w(a,'ينتظر الرد');a.wait_for_timeout(200);a.screenshot(path='s2.png');a.click('.box [data-sup].gold');w(a,'مراسلة نور');a.fill('#stext','أكيد، نتصل بالسائق');a.click('#sform button');w(c,'نتصل بالسائق');c.wait_for_timeout(500);c.screenshot(path='s3.png');print(c.evaluate("[...document.querySelectorAll('#v a')].map(x=>x.getAttribute('href'))"));c.click('[data-a=supback]');w(c,'رمز الرحلة')
    a.wait_for_timeout(500);a.screenshot(path='s4.png');a.fill('#stext','وصلت؟');a.press('#stext','Enter');c.wait_for_timeout(400);print('dot',c.locator('#supb.new').count(),c.inner_text('#toast'));a.click('[data-a=supback]');w(a,'لوحة الإدارة')
    e.click('#supb');e.fill('#stext','سؤال');e.press('#stext','Enter');w(a,'سؤال');a.locator('[data-sup]').last.click();w(a,'مراسلة');a.click('[data-a=supback]')
    d1.click('#supb');w(d1,'الدعم');d1.fill('#stext','ماكو طلبات');d1.press('#stext','Enter');w(d1,'ماكو طلبات')
    print('width',[g.evaluate('document.documentElement.scrollWidth') for g in(a,c,d1)],c.evaluate("document.querySelector('#bar').scrollWidth"))
    dl=[];a.on('dialog',lambda q:(dl.append(q.message),q.accept()))
    a.wait_for_timeout(5000);print(a.inner_text('.n3').split());a.screenshot(path='z1.png',full_page=True)
    a.click('[data-del="u07705550102"]');a.wait_for_timeout(200);print('active trip:',a.inner_text('#toast'),dl)
    a.click('[data-del="u07705550101"]');w(d1,'سجل سيارتك') if d1.locator('[data-a=supback]').count()==0 else (d1.click('[data-a=supback]'),w(d1,'سجل سيارتك'));print(dl,a.locator('[data-del="u07705550101"]').count(),d1.inner_text('#v')[:90].replace('\n',' '))
    print('font',[g.evaluate("Math.min(...[...document.querySelectorAll('#v input,#v select')].map(x=>parseFloat(getComputedStyle(x).fontSize)))") for g in(a,c,d1)])
    print('errors',er)
