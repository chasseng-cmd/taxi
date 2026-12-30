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
        g=x.new_page();g.on('pageerror',lambda e:er.append(n+str(e)));g.on('console',lambda m:er.append(n+m.text) if m.type=='error' and 'net::' not in m.text and '404' not in m.text else None);g.add_init_script('window.__n=0;const s0=OscillatorNode.prototype.start;OscillatorNode.prototype.start=function(t){window.__n++;return s0.call(this,t)}');g.add_init_script("window.__pl=[];const p0=HTMLMediaElement.prototype.play;HTMLMediaElement.prototype.play=function(){const e={dur:0,loop:this.loop};window.__pl.push(e);const r=p0.call(this);r.then(()=>e.dur=this.duration,x=>e.err=x.name);return r}");g.goto('https://app.test/');g.wait_for_selector('#auth');g.screenshot(path='h1.png',full_page=True) if n=='c ' else 0;return g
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
    DB="JSON.parse(localStorage.db)";bal=lambda p:a.evaluate(DB+"['users/u"+p+"']")
    for i in range(2):a.locator('[data-ok]').first.click();a.wait_for_timeout(250)
    w(d1,'تعليمات السايق');d1.click('[data-a=bell]');d1.wait_for_timeout(500);print('bell:',d1.inner_text('#toast'),d1.evaluate('__pl.at(-1)'));d1.wait_for_timeout(2200)
    d1.click('[data-a=on]');w(d1,'متاح');print('keepalive',d1.evaluate('__pl.some(x=>x.loop&&x.dur===1)'))
    # chain: c <- d3 <- d4 ; admin turns network on
    a.click('[data-neton]');w(a,'الشبكة شغالة');a.fill('[data-lv="0"]','40');a.press('[data-lv="0"]','Tab');a.wait_for_timeout(200);print(a.inner_text('#toast'));a.evaluate('document.activeElement.blur()');a.wait_for_timeout(500)
    c=page('c ');reg(c,'07705550103','نور');c.click('#accb');w(c,'ادعي سواق');c.screenshot(path='k1.png',full_page=True);c.click('[data-a=back]')
    def rider(ph,name,ref):
        g=page(name);g.goto('https://app.test/?r='+ref);g.wait_for_selector('#auth');g.click('[data-a=reg]');w(g,'وصلتك دعوة');g.click('[data-a=reg]');reg(g,ph,name,('كيا','n'+ph[-3:],'1',''));w(g,'بانتظار الموافقة');a.wait_for_selector('[data-ok]');a.locator('[data-ok]').first.click();w(g,'باقي ٣٠');return g
    d3=rider('07705550106','هدى','07705550103');d4=rider('07705550107','منى','07705550106')
    print('refs',bal('07705550106'),bal('07705550107'))
    msgs=[];a.on('dialog',lambda q:(msgs.append(q.message),q.accept()))
    def paysub(g,ph):
        a.evaluate("k=>{const d=JSON.parse(localStorage.db);d[k].sub={__t:Date.now()-1e6};localStorage.db=JSON.stringify(d)}",'drivers/u'+ph);g.reload();a.reload();w(a,'لوحة الإدارة');w(g,'منتهي');g.screenshot(path='k_'+ph[-1]+'.png',full_page=True)
        if g.locator('[data-a=claim][disabled]').count():a.fill('[data-pay]','wallet-1');a.press('[data-pay]','Tab');g.wait_for_selector('[data-a=claim]:not([disabled])')
        g.click('[data-a=claim]');a.wait_for_selector('[data-subok]');a.wait_for_timeout(300);t=a.locator('.li',has=a.locator('[data-subok]')).inner_text();a.click('[data-subok]');w(g,'باقي ٣٠');return t.replace(chr(10),' | ')
    print(paysub(d4,'07705550107'));print('after d4:',[(bal(p).get('bal'),bal(p).get('earn')) for p in('07705550106','07705550103')])
    print(paysub(d3,'07705550106'));print('after d3:',[(bal(p).get('bal'),bal(p).get('earn')) for p in('07705550106','07705550103')]);print(msgs)
    a.screenshot(path='k2.png',full_page=True)
    c.locator('[data-s=pay]').select_option('c');ORD(c);w(d1,'طلب جديد');d1.wait_for_timeout(5000);p=d1.evaluate("__pl.filter(x=>x.dur===2&&x.loop).length");print('ringing loops',p,'paused?',d1.evaluate('bell' if False else '1'));d1.click('[data-a=accept]');w(c,'رمز الرحلة')
    print('widths',[g.evaluate('document.documentElement.scrollWidth') for g in(a,c,d1,d3)])
    print('errors',er)
