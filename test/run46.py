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
        n=u.split('/')[-1].split('?')[0] or 'index.html';return r.fulfill(path=APP+n) if n in('index.html','app.js','report.js','map.js','manifest.webmanifest') or 'icon' in n else r.fulfill(status=404)
    if 'tile.openstreetmap' in u:
        import subprocess,hashlib,os
        fn='/tmp/tiles/'+hashlib.md5(u.encode()).hexdigest();os.makedirs('/tmp/tiles',exist_ok=True)
        if not os.path.exists(fn):subprocess.run(['curl','-s','-m','15','-A','taxi-banat-dev-check','-o',fn,u])
        return r.fulfill(path=fn,content_type='image/png') if os.path.exists(fn) else r.abort()
    if 'nominatim' in u and 'reverse' in u:return r.fulfill(json={'name':'شارع الكوفة','address':{'suburb':'حي الأمير' if NOM['n']==0 else 'الغدير'}})
    if 'nominatim' in u and '/search' in u:return r.fulfill(json=[] if '%D9%84%D8%A7%D9%8A' in u else [{'name':'حي ميسان','display_name':'حي ميسان، الكوفة، النجف، العراق','lat':'32.03','lon':'44.39'}])
    if 'nominatim' in u:return r.fulfill(json=[{'display_name':'جامعة الكوفة، الكوفة، النجف، العراق','lat':'32.0205','lon':'44.3830'}])
    if 'router.project' in u:
        a,b=[tuple(map(float,q.split(','))) for q in u.split('/')[-1].split('?')[0].split(';')];pts=[[a[0]+(b[0]-a[0])*i/20,a[1]+(b[1]-a[1])*i/20] for i in range(21)]
        return r.fulfill(json={'routes':[{'distance':5000,'duration':600,'geometry':{'coordinates':pts}}]})
    if 'router.projectx' in u:return r.fulfill(json={'routes':[{'distance':5740,'duration':660,'geometry':{'coordinates':[[44.3655,32.0305],[44.3601,32.0278],[44.3480,32.0215],[44.3405,32.0177],[44.3376,32.0232],[44.3440,32.0262]]}}]})
    if 'router.projectX' in u:return r.fulfill(json={'routes':[{'distance':81000,'geometry':{'coordinates':[[44.33,32.0],[44.2,32.3],[44.025,32.616]]}}]})
    if 'fonts.g' in u:return r.continue_()
    r.abort()
def ORD(g):
    if g.locator('[data-a=order]').is_disabled():g.select_option('[data-s=to]','المناذرة')
    g.click('[data-a=order]')
er=[];NOM={'n':0}
with P() as p:
    b=p.chromium.launch();x=b.new_context(viewport={'width':390,'height':844},permissions=['geolocation'],geolocation={'latitude':32.0305,'longitude':44.3655});x.route('**/*',serve)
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
        if d:g.fill('#car',d[0]);g.fill('#plate',d[1]);g.select_option('#fem',d[2]);g.fill('#payto',d[3]);g.click('#auth .main');g.wait_for_timeout(100);print('addr required, toast:',g.inner_text('#toast')[:40] if g.is_visible('#toast') else 'native');g.fill('#addr','حي الأمير، يم مدرسة النور');g.click('#auth .main');g.wait_for_timeout(150);print('car photo needed:',g.inner_text('#toast'));g.set_input_files('#cpic',T+'ph.jpg');g.wait_for_selector('#cpic-v img')
        g.click('#auth .main');g.wait_for_selector('[data-a=hi]')
        if f'{name}{k}{bool(d)}' in SH:g.screenshot(path=SH[f'{name}{k}{bool(d)}'],full_page=True)
        g.click('[data-a=hi]')
    w=lambda g,t:g.wait_for_function('t=>document.querySelector("#v").innerText.includes(t)',arg=t,timeout=6000)
    d1=page('d1 ');reg(d1,'07705550101','حيدر كاظم',('كورولا صفراء','نجف ١١١٢٢','0',''));w(d1,'بانتظار الموافقة')
    a=page('a ');a.evaluate("()=>{const d=JSON.parse(localStorage.db);d['admins/u07705550100']={};localStorage.db=JSON.stringify(d)}");reg(a,'07705550100','المدير');w(a,'لوحة الإدارة')
    a.on('dialog',lambda d:d.accept());a.on('dialog',lambda d:print('ASK',d.message)) if 0 else 0;a.locator('[data-sec=wait]').last.click();a.wait_for_timeout(200);a.click('[data-ok]');w(d1,'تعليمات السائق');d1.click('[data-a=on]');w(d1,'متاح')
    a.click('[data-nav=hub]');a.click('.mg [data-sec=set]');a.fill('[data-ct=wa]','07801234567');a.press('[data-ct=wa]','Tab');a.wait_for_timeout(300);a.click('[data-nav=hub]');a.click('.mg [data-sec=reg]');a.wait_for_timeout(300);
    c=page('c ');c.click('[data-a=reg]');c.fill('#name','وهمي');c.fill('#phone','07701111111');c.fill('#pass','secret1');c.click('#auth .main');c.wait_for_timeout(150);print('fake:',c.inner_text('#toast'));c.click('[data-a=reg]');reg(c,'07705550103','نور حسين');w(c,'إلى وين');c.screenshot(path='/tmp/v3.png',full_page=True);c.select_option('[data-s=to]','المناذرة');c.wait_for_timeout(300);c.click('[data-a=order]');w(c,'توثيق رقم');print(c.inner_text('#toast'));print(c.get_attribute('[data-ver]','href')[:60]);code=c.inner_text('.box.need b')
    a.click('[data-nav=hub]');a.locator('[data-sec=wait]').last.click();c.evaluate("document.querySelector('[data-ver]').addEventListener('click',e=>e.preventDefault())");c.click('[data-ver]');w(a,'توثيق الأرقام');print('code same',code in a.inner_text('#v'),a.get_attribute('.box a.teal[href*="wa.me"]','href'));a.screenshot(path='/tmp/v1.png',full_page=True)
    a.click('[data-verok]');w(c,'رقمك موثق');DB="JSON.parse(localStorage.db)"
    a.evaluate("()=>{const d=JSON.parse(localStorage.db),U=(p,n,r,g,x)=>d['users/u'+p]={name:n,phone:p,role:r,g,ver:p,bal:0,...x};U('07705550111','سارة علي','c','f',{});U('07705550112','أحمد جاسم','c','m',{ref:'07705550111',refS:'ok'});U('07705550113','مهدي كريم','d','m',{});d['users/u07705550103'].ref='07705550112';d['users/u07705550103'].refS='wait';d['users/u07705550101'].ref='u07705550113';d['users/u07705550101'].refS='wait';d['config/main']={...d['config/main'],payTo:'wallet-admin'};localStorage.db=JSON.stringify(d);dispatchEvent(new Event('storage'))}")
    a.click('[data-nav=hub]');a.click('[data-a=cron]');a.wait_for_timeout(900);a.click('.mg [data-sec=net]');a.wait_for_timeout(300);print('cfg',a.evaluate(DB+"['config/main']")['rate'],a.evaluate(DB+"['drivers/u07705550101'].cr"));a.locator('#sec-net').screenshot(path='/tmp/q1.png')
    w(d1,'رصيدك');d1.screenshot(path='/tmp/q2.png',full_page=True)
    def ride(pay='c'):
        c.wait_for_timeout(300)
        if c.locator('[data-nav=home]').is_visible():c.click('[data-nav=home]')
        c.select_option('[data-s=to]','المناذرة');c.select_option('[data-s=pay]',pay);c.click('[data-a=order]')
        c.wait_for_timeout(600);print('ord',c.inner_text('#toast'),'/',c.inner_text('#v')[:90].replace(chr(10),' '),'/',d1.inner_text('#v')[:60].replace(chr(10),' '),er)
        if not d1.locator('[data-a=accept]').count():d1.wait_for_selector('[data-a=accept]',timeout=8000)
        d1.click('[data-a=accept]');d1.wait_for_selector('[data-step=here]');d1.click('[data-step=here]');w(c,'رمز بدء');pin=c.inner_text('.pinb b');d1.fill('#pinv',pin);d1.click('#pinf .main');d1.click('[data-step=done]');d1.wait_for_timeout(250);print('toast',d1.inner_text('#toast'));w(c,'الحمد لله');a.wait_for_timeout(700);c.click('[data-a=close]');a.wait_for_timeout(500);[(d1.click('[data-a=off]'),d1.wait_for_timeout(150),d1.click('[data-a=on]'),d1.wait_for_timeout(300)) for _ in (1,) if d1.locator('[data-a=off]').count()]
    if d1.locator('[data-a=on]').count():d1.click('[data-a=on]')
    H=lambda *G:[g.evaluate("document.querySelector('#toast').style.display='none'") for g in G]
    n=0
    def shot(g,name,full=True):
        H(g);g.wait_for_timeout(250);g.evaluate("document.querySelector('#nav').style.position='static'") if full else 0;g.screenshot(path='/tmp/n-'+name+'.png',full_page=full);g.evaluate("document.querySelector('#nav').style.position=''") if full else 0
    ride();c.wait_for_timeout(300)
    print('trip nav',c.evaluate("document.querySelector('#nav').hidden"))
    ev="dispatchEvent(new Event('storage'))"
    a.evaluate("()=>{const d=JSON.parse(localStorage.db);const x=d['drivers/u07705550101'];x.cr=8000;d['users/u07705550101'].bal=3000;d['drivers/u07705550113']={...x,name:'مهدي كريم',phone:'07705550113',cr:1000,ok:1};d['users/u07705550103'].bal=0;localStorage.db=JSON.stringify(d);"+ev+"}")
    D=lambda k,f:a.evaluate(f"JSON.parse(localStorage.db)['{k}'].{f}")
    ev="dispatchEvent(new Event('storage'))"
    h=page('h ');reg(h,'07705550120','زينب علي');h.wait_for_timeout(500)
    a.click('[data-nav=hub]');a.click('.mrow[data-sec=hlp]');a.wait_for_timeout(200);a.fill('#hlpn','07705559999');a.click('#hlpf .main');a.wait_for_timeout(300);print(a.inner_text('#toast'));a.fill('#hlpn','07705550120');a.click('#hlpf .main');a.wait_for_timeout(500);print(a.inner_text('#toast'));shot(a,'k1')
    a.evaluate("()=>{const d=JSON.parse(localStorage.db);const x={...d['drivers/u07705550101']};delete x.cr;d['drivers/u07705550130']={...x,name:'كرار سعد',phone:'07705550130',plate:'نجف 777',ok:0};d['users/u07705550130']={name:'كرار سعد',phone:'07705550130',role:'d',g:'m',ver:'07705550130'};d['drivers/u07705550101'].newPhoto=d['drivers/u07705550101'].photo;localStorage.db=JSON.stringify(d);"+ev+"}")
    h.on('dialog',lambda q:q.accept());h.reload();h.wait_for_timeout(1500);shot(h,'k2')
    for q in ['wait','msg','drv','car','idea']:
        h.click('[data-nav=hub]');h.locator(f'#v [data-sec={q}]').last.click();h.wait_for_timeout(300);t=h.inner_text('#v');print('h',q,len(t),t[:60].replace(chr(10),' '),h.evaluate('document.documentElement.scrollWidth'));shot(h,'k_'+q)
    h.click('[data-nav=hub]');h.locator('#v [data-sec=wait]').last.click();h.wait_for_timeout(200);h.click('[data-ok]');h.wait_for_timeout(600);print('accepted',h.evaluate("(({ok,okBy,cr})=>[ok,okBy,cr])(JSON.parse(localStorage.db)['drivers/u07705550130'])"));h.click('[data-picok]');h.wait_for_timeout(300)
    h.click('[data-nav=drv]');h.click('[data-drow=u07705550130]');h.wait_for_timeout(200);print('cls select',h.locator('[data-cls]').count(),'del',h.locator('[data-pdel],[data-cradd],[data-wipe],[data-rate]').count())
    h.locator('.ac [data-sup]').first.click();h.wait_for_timeout(200);h.fill('#stext','هلا بيك، شلون أساعدك؟');h.click('#sform button');h.wait_for_timeout(400);print(h.inner_text('#v')[:120].replace(chr(10),' '));h.click('[data-a=supback]')
    a.click('[data-nav=hub]');a.click('.mg [data-sec=drv]');a.wait_for_timeout(200);print('by', 'سواه المساعد زينب' in a.evaluate("document.querySelector('#v').textContent"));a.click('[data-nav=hub]');a.click('[data-sec=msg]');a.click('[data-fold=d]')
    h.click('[data-nav=hub]');h.click('.mrow[data-mode]');h.wait_for_timeout(900);shot(h,'k3',False);print('personal',h.inner_text('#v')[:60].replace(chr(10),' '),'adb',h.is_visible('#adb'),h.locator('.seg.s3 [data-mode]').count());h.click('#adb');h.wait_for_timeout(800);print(h.inner_text('#v h2'))
    a.click('[data-nav=hub]');a.click('.mrow[data-sec=hlp]');a.wait_for_timeout(200);a.click('[data-hdel]');a.wait_for_timeout(300);h.reload();h.wait_for_timeout(1300);print('after remove',h.inner_text('#v')[:50].replace(chr(10),' '),h.is_visible('#adb'),er)
    print([g.evaluate('document.documentElement.scrollWidth') for g in(a,c,d1)],er)
    x.unroute_all(behavior='ignoreErrors')