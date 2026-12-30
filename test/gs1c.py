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
        n=u.split('/')[-1].split('?')[0] or 'index.html';return r.fulfill(path=APP+n) if n in('index.html','app.js','report.js','map.js','tcard.js','gauth.js','cards.js','book.js','bar.js','qrgen.js','jsqr.js','manifest.webmanifest') or 'icon' in n else r.fulfill(status=404)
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
    b=p.chromium.launch();x=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,permissions=['geolocation'],geolocation={'latitude':32.0305,'longitude':44.3655});x.route('**/*',serve)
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
    O='/home/claude/guide/86/';HT="()=>{const s=document.createElement('style');s.textContent='#toast{display:none!important}';document.head.append(s)}"
    def shot(g,n,h=844,sel=None,y=None):
        if sel:g.evaluate("([s,o])=>scrollTo(0,document.querySelector(s).getBoundingClientRect().top+scrollY-o)",[sel,y or 12])
        g.wait_for_timeout(250);g.screenshot(path=O+n+'.png')
    a=page('a ');a.evaluate("()=>{const d=JSON.parse(localStorage.db||'{}');d['admins/u07705550100']={};d['config/main']={rate:{near:3000,far:4000,man:6000,km:250,sub:25000,free:30,off:0,ref:500,com:15,crG:5000,refN:3,wd:5000,loyN:0,loyV:3000,whN:0,whV:100,whK:30,whR:2,whG:2,vipP:0},crOn:true,payTo:'',tel:'07700000000',wa:'07700000000',soc:{},net:{on:true,p:[5,4,3,2,1]},cls:{},kp:{e:-500,v:1000},places:[{n:'حي الأمير',z:'n',far:false,at:null},{n:'المناذرة',z:'m',far:false,at:null}]};localStorage.db=JSON.stringify(d)}")
    c=page('c ');c.evaluate(HT);c.evaluate('document.fonts.ready');c.wait_for_timeout(500);shot(c,'login');c.click('[data-a=reg]');shot(c,'regf',sel='h2');c.fill('#name','نور حسين');c.fill('#phone','07705550103');c.fill('#pass','secret1');shot(c,'regf2',sel='#auth',y=20);c.click('[data-reg=m]');shot(c,'regm',sel='h2');c.click('[data-reg=f]');c.fill('#name','نور حسين');c.fill('#phone','07705550103');c.fill('#pass','secret1');c.click('#auth .main');c.click('[data-a=hi]');w(c,'إلى وين');c.click('[data-nav=acc]');c.click('.mecard');w(c,'توثيق');shot(c,'ver')
    d=page('d ');d.evaluate(HT);d.click('[data-a=reg]');d.click('[data-reg=d]');d.set_input_files('#pic','/home/claude/guide/m.jpg');d.wait_for_selector('#pic-v img');d.fill('#name','حيدر كاظم');d.fill('#phone','07705550101');d.fill('#pass','secret1');d.fill('#car','كورولا صفراء');d.fill('#plate','نجف 11122');d.set_input_files('#cpic','/home/claude/guide/y.jpg');d.wait_for_selector('#cpic-v img');d.fill('#addr','حي السلام، قرب المدرسة');shot(d,'regd1',sel='h2');shot(d,'regd2',sel='#pic-v',y=30);d.click('#auth .main');d.click('[data-a=hi]');w(d,'مستنداتي')
    for k in('lic','reg'):d.set_input_files(f'[data-doc={k}]',f'/home/claude/guide/{k}.jpg');d.wait_for_timeout(500)
    shot(d,'docs',sel='#v h2');print(er)
