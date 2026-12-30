from playwright.sync_api import sync_playwright as P
import json
APP='/tmp/eapp/';T='/home/claude/real/test/'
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
        a,b=[tuple(map(float,q.split(','))) for q in u.split('/')[-1].split('?')[0].split(';')];km=((a[0]-b[0])**2*.72+(a[1]-b[1])**2)**.5*111.2*1.2;pts=[[a[0]+(b[0]-a[0])*i/20,a[1]+(b[1]-a[1])*i/20] for i in range(21)]
        return r.fulfill(json={'routes':[{'distance':km*1000,'duration':km/SPD[0]*3600,'geometry':{'coordinates':pts}}]})
    if 'router.projectx' in u:return r.fulfill(json={'routes':[{'distance':5740,'duration':660,'geometry':{'coordinates':[[44.3655,32.0305],[44.3601,32.0278],[44.3480,32.0215],[44.3405,32.0177],[44.3376,32.0232],[44.3440,32.0262]]}}]})
    if 'router.projectX' in u:return r.fulfill(json={'routes':[{'distance':81000,'geometry':{'coordinates':[[44.33,32.0],[44.2,32.3],[44.025,32.616]]}}]})
    if 'fonts.g' in u:return r.continue_()
    r.abort()
def ORD(g):
    if g.locator('[data-a=order]').is_disabled():g.select_option('[data-s=to]','المناذرة')
    g.click('[data-a=order]')
er=[];SPD=[25];NOM={'n':0}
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
    d1=page('d1 ');d1.evaluate("()=>Object.defineProperty(navigator,'geolocation',{configurable:true,value:{getCurrentPosition:ok=>ok({coords:{latitude:32.0,longitude:44.33}}),watchPosition:ok=>{window.__cb=ok;return 1},clearWatch(){}}})");reg(d1,'07705550101','حيدر كاظم',('كورولا صفراء','نجف ١١١٢٢','0',''));w(d1,'بانتظار الموافقة')
    a=page('a ');a.evaluate("()=>{const d=JSON.parse(localStorage.db);d['admins/u07705550100']={};localStorage.db=JSON.stringify(d)}");reg(a,'07705550100','المدير');w(a,'لوحة الإدارة')
    a.on('dialog',lambda d:d.accept());a.click('[data-ok]');w(d1,'تعليمات السايق');d1.click('[data-a=on]');w(d1,'متاح')
    c=page('c ');c.clock.install() if 0 else None;reg(c,'07705550103','نور حسين');w(c,'إلى وين')
    mv=lambda p:d1.evaluate('p=>window.__cb({coords:{latitude:p[0],longitude:p[1]}})',p)
    A0=[32.0,44.33];B0=[32.0,44.42]
    def go(name,path,after=None):
        SPD[0]=25
        c.select_option('[data-s=pay]','c');c.select_option('[data-s=to]','المناذرة');c.wait_for_timeout(250);c.click('[data-a=order]');w(d1,'طلب جديد');d1.click('[data-a=accept]');w(c,'رمز الرحلة')
        S="p=>{const d=JSON.parse(localStorage.db);const k=Object.keys(d).find(k=>k.startsWith('trips/')&&['here','acc','ride'].includes(d[k].status));if(!k)return;d[k].dloc=p;d[k].to.at=[32.0,44.42];localStorage.db=JSON.stringify(d);dispatchEvent(new Event('storage'))}"
        (c.evaluate(S,A0),mv(A0));d1.click('[data-step=here]');d1.click('[data-step=ride]');w(c,'بالطريق للوجهة');c.wait_for_timeout(700);seen=[]
        for p in path:
            mv(p);c.wait_for_timeout(500);b=c.locator('.offb,.offy');seen.append(b.first.inner_text().split(chr(10))[0] if b.count() else '-')
        if after:after()
        c.wait_for_timeout(300);b=c.locator('.offb,.offy');print(name,'|',' > '.join(dict.fromkeys(seen)),'| final:',b.first.inner_text().replace(chr(10),' ')[:150] if b.count() else 'no alert')
        c.screenshot(path='z'+name+'.png',full_page=True);d1.click('[data-step=done]');w(c,'الحمد لله');c.click('[data-a=close]');w(c,'إلى وين')
    def adv():
        # let the 15 s reroute window pass
        c.wait_for_timeout(16000)
    MV="p=>{const d=JSON.parse(localStorage.db);const k=Object.keys(d).find(k=>k.startsWith('trips/')&&d[k].status==='ride');d[k].dloc=p;localStorage.db=JSON.stringify(d);dispatchEvent(new Event('storage'))}"
    on=[[32.0,44.33+.01*i] for i in range(1,8)]
    go('1on',on)
    go('2away',on[:2],lambda:(c.evaluate("0"),[ (mv(p),c.wait_for_timeout(q)) for p,q in(([32.012,44.34],700),([32.02,44.33],700),([32.03,44.32],16000),([32.034,44.316],1500))]))
    go('3short',on[:3],lambda:[(mv(p),c.wait_for_timeout(q)) for p,q in(([32.005,44.366],700),([32.006,44.37],16000),([32.0055,44.375],1500))])
    go('4back',on[:2],lambda:[(mv(p),c.wait_for_timeout(q)) for p,q in(([32.01,44.355],700),([32.011,44.36],1000),([32.0,44.37],900))])
    go('5gps',on[:2],lambda:[(mv(p),c.wait_for_timeout(q)) for p,q in(([32.02,44.36],600),([32.0,44.36],900))])
    go('6late',on[:2],lambda:(c.evaluate("()=>{const n=Date.now;Date.now=()=>n()+20*6e4}"),mv([32.0,44.351]),c.wait_for_timeout(16500),mv([32.0,44.352]),c.wait_for_timeout(1500)))
    print('errors',[e for e in er if 'vibrate' not in e])
