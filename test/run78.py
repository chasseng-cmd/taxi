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
        n=u.split('/')[-1].split('?')[0] or 'index.html';return r.fulfill(path=APP+n) if n in('index.html','app.js','cards.js','tcard.js','book.js','bar.js','gauth.js','jsqr.js','qrgen.js','qr.png','report.js','map.js','manifest.webmanifest') or 'icon' in n else r.fulfill(status=404)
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

    for g in(a,c,d1):
        g.on('console',lambda m:print('CON',m.text[:200]) if m.type=='error' else 0)
    MED="()=>{navigator.mediaDevices.getUserMedia=async()=>{const x=new AudioContext(),o=x.createOscillator(),d=x.createMediaStreamDestination();o.connect(d);o.start();return d.stream}}"

    for g in(a,c,d1):g.on('dialog',lambda q:None) if 0 else 0
    def LAST(g):return g.evaluate("document.querySelector('#toast').textContent")
    def W(g,n=700):g.wait_for_timeout(n)
    hub('tcd');W(a);print('adm',TT(a)[:60] if 0 else a.inner_text('#v')[:120].replace('\n',' '))
    a.select_option('#tzmk','p');a.fill('#tzmn','3');a.click('#tzm .main');a.wait_for_selector('#tzpdf',timeout=30000);W(a,900);shot(a,'t1')
    a.evaluate("""async()=>{const u=[...performance.getEntriesByType('resource')];}""")
    K=a.evaluate("Object.entries(JSON.parse(localStorage.db)).filter(([k])=>k.startsWith('tc/')).map(([k,v])=>[k.slice(3),v.ser])");print(K)
    K.sort(key=lambda z:z[1]);k1,k2=K[0][0],K[1][0];P1=D('tcp/'+k1,'c')
    a.click(f'[data-tz="opn|{k1}"]');W(a);a.fill('#tzav','20000');a.click('[data-tz="add|1"]');W(a,1200);print('charge',LAST(a),D('tcm/'+k1,'bal'))
    cp=D('users/'+c.evaluate('sessionStorage.u'),'phone');a.fill('#tzan','ام حسن');a.fill('#tzap',cp);a.click('#tzas button');W(a,1200);print('assign',LAST(a));shot(a,'t2')

    U1=d1.evaluate('sessionStorage.u')
    def home(g):
        g.click('[data-a=back]') if g.is_visible('[data-a=back]') else 0
        g.click('[data-nav=home]') if g.is_visible('[data-nav=home]') else 0
        W(g,400)
    def ride():
        home(c);home(d1)
        if d1.is_visible('[data-a=off]'):d1.click('[data-a=off]');W(d1,300);d1.click('[data-a=on]');W(d1,700)
        c.select_option('[data-s=to]','المناذرة');c.select_option('[data-s=pay]','c');c.click('[data-a=order]');d1.wait_for_selector('[data-a=accept]',timeout=9000);d1.click('[data-a=accept]');W(d1,900);d1.click('[data-step=here]');W(d1);d1.click('[data-a=nopin]');W(d1,900);d1.click('[data-step=done]');W(d1,1200)
    home(d1);d1.click('[data-tz="pay|"]');d1.fill('#tznn',k1);W(d1,900);print('street',LAST(d1))
    d1.click('[data-a=back]');W(d1);d1.click('[data-nav=home]');d1.click('[data-tz="pay|"]');a.evaluate("k=>{const o=JSON.parse(localStorage.db);o['tcm/'+k].bal=5000;localStorage.db=JSON.stringify(o);dispatchEvent(new Event('storage'))}",k2);d1.fill('#tznn',k2);W(d1,900);d1.fill('#tzvv','3000');d1.click('#tzv button');W(d1);print('unlinked',d1.locator('#tzpp').count());d1.click('[data-tz="drop|"]');W(d1)
    ride();b0=D('drivers/'+U1,'cr');c.wait_for_selector('[data-tz^="tp|"]');shot(c,'v1');c.click('[data-tz^="tp|"]');W(c,1500);shot(c,'v2');print('custpay',LAST(c),'|',LAST(d1),D('tcm/'+k1,'bal'),b0,D('drivers/'+U1,'cr'),'okk',c.locator('.okk').count());c.click('[data-a=close]');W(c)
    ride();home(d1);d1.click('[data-tz="pay|"]');d1.fill('#tznn',k1);W(d1,1200);c.wait_for_selector('#tca');c.click('[data-tz="yes|"]');W(c,1500);print('drvscan',LAST(d1),D('tcm/'+k1,'bal'));c.click('[data-a=close]');W(c)
    ride();home(d1);d1.click('[data-tz="pay|"]');d1.fill('#tznn',k1);W(d1,1200);d1.click('[data-tz="pin|"]');d1.fill('#tzpp',P1);d1.click('#tzp button');W(d1,1500);print('dead',LAST(d1),D('tcm/'+k1,'bal'))
    home(d1);d1.click('[data-tz="pay|"]');d1.fill('#tznn',k1);W(d1,900);print('after',LAST(d1))
    for g in(a,c,d1):print('DENY',g.evaluate("(window.__deny||[]).map(x=>x.slice(0,170))"))
    print([g.evaluate('document.documentElement.scrollWidth') for g in(a,c,d1)],er)
    x.unroute_all(behavior='ignoreErrors')