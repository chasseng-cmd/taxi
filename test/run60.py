from playwright.sync_api import sync_playwright as P
import json
APP='/home/claude/real/app/';T='/home/claude/real/test/'
def serve(r):
    u=r.request.url
    if 'config.js' in u:return r.fulfill(content_type='text/javascript',body='export const firebaseConfig={apiKey:"x"}')
    if 'firebasejs' in u:return r.fulfill(path=T+'mockr.js',headers={'access-control-allow-origin':'*','content-type':'text/javascript'})
    if 'app.test' in u and 'rules.mjs' in u:return r.fulfill(path='/home/claude/real/rules/rules.mjs',headers={'access-control-allow-origin':'*','content-type':'text/javascript'})
    if 'rules.txt' in u:return r.fulfill(headers={'access-control-allow-origin':'*','content-type':'text/plain'},path=APP+'firestore.rules')
    if 'leaflet.min.js' in u:return r.fulfill(path='/tmp/leaflet.min.js',headers={'access-control-allow-origin':'*','content-type':'text/javascript'})
    if 'leaflet.min.css' in u:return r.fulfill(path='/tmp/leaflet.min.css',headers={'access-control-allow-origin':'*','content-type':'text/css'})
    if 'app.test' in u:
        n=u.split('/')[-1].split('?')[0] or 'index.html';return r.fulfill(path=APP+n) if n in('index.html','app.js','cards.js','qr.png','report.js','map.js','manifest.webmanifest') or 'icon' in n else r.fulfill(status=404)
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
    D=lambda k,f:a.evaluate(f"JSON.parse(localStorage.db)['{k}'].{f}")
    TT=lambda g:g.inner_text('#toast')
    c.on('dialog',lambda q:q.accept());d1.on('dialog',lambda q:q.accept('5000') if q.type=='prompt' else q.accept())
    hub=lambda sec:(a.click('[data-nav=hub]'),a.wait_for_timeout(150),a.locator(f'#v [data-sec={sec}]').last.click(),a.wait_for_timeout(300))
    a.evaluate("()=>{const d=JSON.parse(localStorage.db);d['users/u07705550103'].bal=1000;d['users/u07705550103'].cb=9000;localStorage.db=JSON.stringify(d);"+ev+"}");c.wait_for_timeout(300)

    U='users/u07705550103';DR='drivers/u07705550101';asked=[];a.on('dialog',lambda q:(asked.append(q.message),q.accept()))if 0 else 0
    a.remove_listener if 0 else 0
    deny=lambda *G:[print('DENY',g.evaluate("(window.__deny||[]).splice(0).map(x=>x.slice(0,260))")) for g in G]
    deny(a,c,d1)
    a.evaluate("()=>{window.__asks=[];const o=window.confirm;window.confirm=m=>{__asks.push(m);return true}}")
    hub('secu');a.click('[data-a=audit]');a.wait_for_timeout(600);print('AU1',a.inner_text('#sec-secu')[:420].replace(chr(10),' '));shot(a,'s1')
    a.click('[data-a=audit]');a.wait_for_timeout(600);print('AU2',a.evaluate("document.querySelector('#sec-secu').innerText.includes('كل الأرصدة مطابقة')"))
    hub('cards');shot(a,'s2');a.fill('#cav','6000');a.fill('#can','12');a.fill('#cas','محل أبو علي');
    a.evaluate("()=>{window.__c=[];const o=CanvasRenderingContext2D.prototype.fillText;CanvasRenderingContext2D.prototype.fillText=function(t,...r){if(/^[\\d ]{17}$/.test(t))__c.push(t);return o.call(this,t,...r)};const u=URL.createObjectURL;URL.createObjectURL=b=>{window.__pdf=b;return u.call(URL,b)}}")
    a.click('#caf .main');a.wait_for_selector('[data-a=cpshare]',timeout=15000);codes=a.evaluate('__c');print('codes',len(codes),TT(a))
    import base64;open('/tmp/cards.pdf','wb').write(base64.b64decode(a.evaluate("__pdf.arrayBuffer().then(b=>{let s='';new Uint8Array(b).forEach(x=>s+=String.fromCharCode(x));return btoa(s)})")))
    a.click('[data-cbo]');a.wait_for_timeout(300);shot(a,'s3');deny(a)
    c.evaluate("location.reload()");c.wait_for_timeout(1500);d1.evaluate("location.reload()");d1.wait_for_timeout(1500)
    c.click('[data-nav=acc]');c.click('.tg [data-pg=wal]');c.wait_for_timeout(300);shot(c,'s4');c.locator('[data-pg=card]').first.click();c.fill('#cdn','1234 5678 9012 34');c.click('#cdf .main');c.wait_for_timeout(300);print('wrong:',TT(c));shot(c,'s5')
    c.fill('#cdn',codes[0]);c.click('#cdf .main');c.wait_for_timeout(500);print('ok:',TT(c),D(U,'cd'),D(U,'cb'));shot(c,'s6')
    c.locator('[data-pg=card]').first.click();c.fill('#cdn',codes[0]);c.click('#cdf .main');c.wait_for_timeout(400);print('again:',TT(c),D(U,'cd'))
    d1.click('[data-a=off]') if d1.locator('[data-a=off]').count() else 0
    cr=D(DR,'cr');d1.click('[data-nav=acc]');d1.click('.tg [data-pg=wal]');d1.locator('[data-pg=card]').first.click();d1.fill('#cdn',codes[1]);d1.click('#cdf .main');d1.wait_for_timeout(500);print('driver:',TT(d1),cr,D(DR,'cr'));deny(a,c,d1)
    d1.click('[data-nav=home]');d1.wait_for_timeout(200);d1.click('[data-a=on]') if d1.locator('[data-a=on]').count() else 0;d1.wait_for_timeout(500)
    # order: 6000 fare from card, cancel, again
    def od():
        c.click('[data-nav=home]');c.wait_for_timeout(300);c.select_option('[data-s=to]','المناذرة');c.select_option('[data-s=pay]','w');c.click('[data-a=order]');c.wait_for_timeout(800);print('order:',TT(c),D(U,'cb'),D(U,'cd'))
    od();c.click('[data-a=cancel]');c.wait_for_timeout(500);print('cancel',D(U,'cb'),D(U,'cd'));c.click('[data-a=close]') if c.locator('[data-a=close]').count() else 0;c.click('[data-a=okn]') if c.locator('[data-a=okn]').count() else 0
    od();d1.wait_for_selector('[data-a=accept]');d1.click('[data-a=accept]');d1.wait_for_timeout(500);d1.click('.main[data-step]');d1.wait_for_timeout(500);pin=c.inner_text('.pinb b');print('pin',pin,'nopin btn',d1.locator('[data-a=nopin]').count());shot(d1,'s7')
    d1.fill('#pinv','0000' if pin!='0000' else '1111');d1.click('#pinf .main');d1.wait_for_timeout(400);print('bad pin:',TT(d1));d1.fill('#pinv',pin);d1.click('#pinf .main');d1.wait_for_timeout(500);d1.click('.main[data-step]');d1.wait_for_timeout(600);print('done:',TT(d1),D(DR,'cr'));c.click('[data-a=close]');c.wait_for_timeout(300);d1.evaluate("window.__deny=[]");deny(a,c,d1)
    # withdraw
    c.click('[data-nav=acc]');c.click('.tg [data-pg=wal]');c.wait_for_timeout(200);c.click('[data-pg=wd]');c.fill('#wdn','5000');c.fill('#wda','0770 نقداً');c.click('#wdf .main');c.wait_for_timeout(400);print('wd:',TT(c))
    wd=lambda i:(hub('crq'),a.wait_for_timeout(300),a.evaluate('__asks=[]'),a.click('[data-wdok]'),a.wait_for_timeout(700),print('pay',i,a.evaluate('__asks'),TT(a),D(U,'cb'),D(DR,'cr')))
    wd(1)
    d1.click('[data-nav=acc]');d1.click('.tg [data-pg=wal]');d1.wait_for_timeout(200);print([x.inner_text() for x in d1.locator('#v button').all()][:12]);d1.locator('[data-pg=wd]').first.click();d1.fill('#wdn','14000') ;d1.fill('#wda','0771 زين');d1.click('#wdf .main');d1.wait_for_timeout(400);print(TT(d1));
    if a.evaluate("Object.values(JSON.parse(localStorage.db)).some(x=>x.role=='d'&&JSON.stringify(x).includes('💸'))"):wd(2)
    hub('secu');a.click('[data-a=audit]');a.wait_for_timeout(600);print('AU3',a.evaluate("document.querySelector('#sec-secu').innerText.includes('كل الأرصدة مطابقة')"));
    a.evaluate("()=>{const d=JSON.parse(localStorage.db);d['users/u07705550112'].cb=45000;localStorage.db=JSON.stringify(d);"+ev+"}");a.click('[data-a=audit]');a.wait_for_timeout(600);print('AU4',a.locator('#sec-secu table').inner_text());shot(a,'s8')
    a.click('[data-a=backup]');a.wait_for_selector('[data-a=bkshare]');print('bk',a.evaluate("__pdf.text().then(t=>{const j=JSON.parse(t);return Object.keys(j.data).join()+' '+t.length})"))
    a.click('[data-a=stopx]');a.wait_for_timeout(500);shot(a,'s9');deny(a,c,d1)
    c.click('[data-nav=acc]');c.click('.tg [data-pg=wal]');c.wait_for_timeout(200);c.locator('[data-pg=card]').first.click();c.wait_for_timeout(200);shot(c,'s10')
    if c.locator('#cdn').count():c.fill('#cdn',codes[2]);c.click('#cdf .main');c.wait_for_timeout(400);print('stop:',TT(c))
    a.click('[data-a=stopx]');a.wait_for_timeout(400);hub('cards');a.click('[data-cbo]') if not a.locator('[data-cof]').count() else 0;a.wait_for_timeout(300);a.locator('[data-cof]').first.click();a.wait_for_timeout(700);shot(a,'s11');print('off',TT(a),a.locator('[data-cof]').count())
    a.evaluate("()=>{const d=JSON.parse(localStorage.db);d['users/u07705550103'].cb=0;localStorage.db=JSON.stringify(d);"+ev+"}");c.wait_for_timeout(400);print('goneB',a.evaluate("Object.keys(JSON.parse(localStorage.db)).filter(k=>k.startsWith('gone'))"));c.click('[data-nav=acc]');c.click('.mecard');c.click('[data-a=delask]');c.wait_for_timeout(200);c.fill('#delp','secret1');c.click('#delf button:not([type=button]):not(.eye)');c.wait_for_timeout(900);print('del:',TT(c),D(U,'cb') if a.evaluate(f"'{U}' in JSON.parse(localStorage.db)") else 'gone');deny(a,c,d1)
    print([g.evaluate('document.documentElement.scrollWidth') for g in(a,c,d1)],er)
    x.unroute_all(behavior='ignoreErrors')