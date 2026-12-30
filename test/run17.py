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
    if 'nominatim' in u:return r.fulfill(json={'name':'شارع','address':{'suburb':'حي الأمير'} if '32.00000' in u else {}})
    if 'router.project' in u:return r.fulfill(json={'routes':[{'distance':81000,'geometry':{'coordinates':[[44.33,32.0],[44.2,32.3],[44.025,32.616]]}}]})
    if 'fonts.g' in u:return r.continue_()
    r.abort()
def ORD(g):
    if g.locator('[data-a=order]').is_disabled():g.select_option('[data-s=to]','المناذرة')
    g.click('[data-a=order]')
er=[]
with P() as p:
    b=p.chromium.launch(args=['--use-fake-device-for-media-stream','--use-fake-ui-for-media-stream']);x=b.new_context(viewport={'width':390,'height':844},permissions=['geolocation','microphone'],geolocation={'latitude':32.0,'longitude':44.33});x.route('**/*',serve)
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
    a.fill('[data-rate=com]','60');a.press('[data-rate=com]','Tab');a.wait_for_timeout(200);print(a.inner_text('#toast'))
    a.fill('[data-rate=com]','10');a.press('[data-rate=com]','Tab');a.wait_for_timeout(300)
    c.select_option('[data-s=to]','حي الغدير');c.click('#map',position={'x':90,'y':120});c.wait_for_timeout(300);c.select_option('[data-s=to]','حي الغدير');c.locator('#note').press_sequentially('يم جامع الحنانة');c.screenshot(path='n1.png',full_page=True)
    c.select_option('[data-s=pay]','c') if False else None
    c.locator('[data-s=pay]').select_option('c');ORD(c);w(d1,'نقطة دالة');d1.screenshot(path='n2.png',full_page=True);T1=c.evaluate("Object.entries("+DB+").find(([k])=>k.startsWith('trips/'))[1]");print({k:T1.get(k) for k in('to','note','fare','com','comp')})
    d1.click('[data-a=accept]');w(c,'سايق جديد');
    cw=lambda g,t:g.wait_for_function('t=>document.querySelector("#call").innerText.includes(t)',arg=t,timeout=15000)
    c.click('[data-a=call]');cw(c,'نتصل');cw(d1,'مكالمة داخل');d1.wait_for_timeout(300);d1.screenshot(path='c1.png');print('driver ringing',d1.evaluate('document.title'));d1.wait_for_timeout(10000);print('still ringing after updates',not d1.is_hidden('#call'))
    d1.click('[data-a=callyes]');cw(c,'٠:0' if False else '٠:');cw(d1,'٠:');c.wait_for_timeout(2500);c.screenshot(path='c2.png')
    print('audio flows',[g.evaluate("(async()=>{const a=document.querySelector('#voice');const s=a.srcObject;return [s&&s.getAudioTracks()[0].readyState,a.paused]})()") for g in(c,d1)],c.inner_text('#call p'))
    c.click('[data-a=callmute]');cw(c,'شغّل');d1.click('[data-a=callend]');c.wait_for_function("document.querySelector('#call').hidden");print('ended:',c.inner_text('#toast'),'| chat clean',c.inner_text('#mlist'))
    d1.click('[data-a=call]');cw(c,'مكالمة داخل');c.click('[data-a=callend]');d1.wait_for_function("document.querySelector('#call').hidden");print('declined:',d1.inner_text('#toast'))
    c.fill('#ttext','وين صرت');c.press('#ttext','Enter');w(d1,'وين صرت');c.click('[data-a=call]');cw(d1,'مكالمة داخل');c.click('[data-a=callend]');d1.wait_for_function("document.querySelector('#call').hidden");print('missed:',d1.inner_text('#toast'));w(d1,'وين صرت')
    for _ in range(3):d1.wait_for_selector('[data-step]');d1.click('[data-step]');d1.wait_for_timeout(250)
    w(c,'الحمد لله');c.click('[data-star="2"]');c.wait_for_timeout(200);c.click('[data-a=close]');w(c,'إلى وين');w(d1,'عليك للإدارة');d1.screenshot(path='n5.png',full_page=True);w(a,'إلك عنده');w(a,'تقييمات واطية');a.screenshot(path='n6.png',full_page=True)
    c.locator('[data-s=pay]').select_option('c');ORD(c);w(d1,'طلب جديد');d1.click('[data-a=accept]');w(c,'٢٫٠');c.click('[data-a=cancel]');w(c,'إلى وين')
    c.click('#accb');c.click('[data-a=past]');w(c,'ملغية');c.screenshot(path='n7.png',full_page=True);c.locator('[data-prob]').last.click();print('draft',c.input_value('#stext'));c.click('[data-a=supback]')
    a.on('dialog',lambda q:(print(q.message),q.accept()));a.click('[data-comp]');a.wait_for_timeout(300);print('due left',a.locator('[data-comp]').count());print(d1.inner_text('#v').count('عليك للإدارة'))
    print('widths',[g.evaluate('document.documentElement.scrollWidth') for g in(a,c,d1)])
    print('errors',er)
