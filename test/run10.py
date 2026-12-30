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
        g=x.new_page();g.on('pageerror',lambda e:er.append(n+str(e)));g.on('console',lambda m:er.append(n+m.text) if m.type=='error' and 'net::' not in m.text and '404' not in m.text else None);g.add_init_script('window.__n=0;const s0=OscillatorNode.prototype.start;OscillatorNode.prototype.start=function(t){window.__n++;return s0.call(this,t)}');g.goto('https://app.test/');g.wait_for_selector('#auth');g.screenshot(path='h1.png',full_page=True) if n=='c ' else 0;return g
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
    a.click('[data-ok]');w(d1,'تعليمات السايق');d1.click('[data-a=on]');w(d1,'متاح')
    DB="JSON.parse(localStorage.db)"
    c=page('c ');reg(c,'07705550103','نور');w(c,'إلى وين');c.click('#accb');w(c,'حسابي');print('invite hidden when 0:',c.locator('[data-a=invite]').count());c.click('[data-a=back]')
    a.fill('[data-rate=ref]','1000');a.press('[data-rate=ref]','Tab');a.wait_for_timeout(300);c.click('#accb');w(c,'ادعي أصدقاءك');c.screenshot(path='y1.png',full_page=True)
    c.click('[data-a=about]');w(c,'تعليمات الزبون');c.screenshot(path='y2.png',full_page=True);c.click('[data-a=back]');w(c,'حسابي');c.click('[data-a=back]');w(c,'إلى وين')
    f=page('f ');f.click('[data-a=about]');w(f,'تعليمات الزبون');w(f,'تعليمات السايق');f.click('[data-a=back]')
    f.goto('https://app.test/?r=u07705550103');f.wait_for_selector('#auth');f.click('[data-a=reg]');w(f,'وصلتك دعوة');f.screenshot(path='y3.png',full_page=True);f.click('[data-a=reg]');reg(f,'07705550105','سارة')
    print('ref saved',f.evaluate(DB+"['users/u07705550105']"))
    def ride(g,rate=1):
        g.select_option('[data-s=pay]','c');ORD(g);w(d1,'طلب جديد');txt=d1.inner_text('.box');d1.click('[data-a=accept]')
        for _ in range(3):d1.wait_for_selector('[data-step]');d1.click('[data-step]');d1.wait_for_timeout(250)
        w(g,'الحمد لله');t2=g.inner_text('.card');g.click('[data-a=close]');w(g,'إلى وين');return txt.replace(chr(10),' | ')[-160:],t2.replace(chr(10),' | ')
    print('before ride rewards:',a.locator('[data-refok]').count());print(ride(f));a.wait_for_selector('[data-refok]');a.screenshot(path='y4.png',full_page=True);a.click('[data-refok]');a.wait_for_timeout(300);print('toast',c.inner_text('#toast'));print(c.evaluate(DB+"['users/u07705550103']"),a.locator('[data-refok]').count())
    c.screenshot(path='y5.png',full_page=True)
    c.select_option('[data-s=to]','المناذرة');c.click('[data-a=pts]');c.select_option('[data-s=pay]','c');ORD(c);w(d1,'طلب جديد');print('bal while ordered',c.evaluate(DB+"['users/u07705550103'].bal"));d1.screenshot(path='y6.png',full_page=True);d1.evaluate('window.__w=[];const p=Storage.prototype.setItem');c.click('[data-a=cancel]');w(c,'إلى وين');print('right after',c.evaluate(DB+"['users/u07705550103'].bal"));c.wait_for_timeout(200);print('bal after cancel',c.evaluate(DB+"['users/u07705550103'].bal"))
    c.select_option('[data-s=to]','المناذرة');c.click('[data-a=pts]');print(ride(c));w(d1,'إلك عند الإدارة');w(a,'حساب السواق');a.on('dialog',lambda q:q.accept());a.click('[data-a=users]');w(a,'سارة');a.screenshot(path='y7.png',full_page=True)
    a.click('#uq');a.keyboard.type('٠٧٧٠٥٥٥٠١٠٥');print('search shows',a.evaluate("[...document.querySelectorAll('#ulist [data-u]')].filter(n=>!n.hidden).length"));a.keyboard.press('Tab')
    a.click('[data-comp]');a.wait_for_timeout(300);print('due left',a.locator('[data-comp]').count())
    a.click('[data-udel="u07705550105"]');w(f,'ما عندك حساب');print('after admin delete',f.evaluate("Object.keys("+DB+").filter(k=>k.includes('0105'))"));f.click('[data-a=again2]');f.wait_for_selector('#name')
    f.fill('#name','سارة ثانية');f.fill('#phone','07705550105');f.fill('#pass','another1');f.click('#auth .main');f.wait_for_timeout(300);print(f.inner_text('#toast'));f.fill('#pass','secret1');f.click('#auth .main');f.click('[data-a=hi]');w(f,'إلى وين');print('re-registered',f.evaluate(DB+"['users/u07705550105']"))
    X='<img src=x onerror="window.top.__pwn=1">'
    a.evaluate("""X=>{const d=JSON.parse(localStorage.db);
     d['trips/bad1']={cust:X,offer:'u07705550101',status:'acc',from:{n:X,at:[32,44]},to:null,fare:'free',msgs:'x',comp:false,created:5};
     d['trips/bad2']={cust:'z',offer:'u07705550101',status:'acc',comp:false};
     d['trips/bad3']={cust:'z',offer:'q',status:'done',comp:false,disc:'9e9',from:{n:{},at:[1,2]},to:{n:X},drv:{name:X},fare:-5};
     d['drivers/bad']={name:X,phone:7,car:{},plate:55,ok:0,claim:true,sub:{__t:0},payTo:'',photo:X,newPhoto:'javascript:1'};
     d['support/bad']={name:X,phone:X,role:'c',msgs:[null,{w:'u',t:X}],at:{__t:Date.now()},open:true,seen:false};
     localStorage.db=JSON.stringify(d);dispatchEvent(new Event('storage'))}""",X)
    a.reload();w(a,'لوحة الإدارة');a.wait_for_timeout(600);w(a,'السواق');w(a,'onerror');d1.reload();d1.wait_for_timeout(700)
    print('pwned',[g.evaluate('window.__pwn') for g in(a,d1,c)],'driver sees',d1.inner_text('#v')[:60].replace(chr(10),' '))
    a.screenshot(path='sec.png',full_page=True)
    c.click('#accb');w(c,'حسابي');c.click('[data-a=delask]');c.fill('#delp','wrong12');c.click('#delf button');c.wait_for_timeout(200);print(c.inner_text('#toast'));c.screenshot(path='y8.png',full_page=True);c.fill('#delp','secret1');c.click('#delf button');c.wait_for_selector('#auth');print('left',c.evaluate("Object.keys("+DB+").filter(k=>k.includes('0103'))"))
    print('widths',[g.evaluate('document.documentElement.scrollWidth') for g in(a,c,d1,f)])
    print('errors',er)
