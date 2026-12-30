# حفظ الملفات: يفتح بدون نت، والتحديث ينزل، والملف الغلط ما ينحفظ
import os,re,shutil,http.server,threading,time,sys
from playwright.sync_api import sync_playwright
A='/home/claude/real/app/';S='/tmp/sws/';shutil.rmtree(S,ignore_errors=True);shutil.copytree(A,S)
shutil.copy('/home/claude/real/test/mockr.js',S+'mockr.js');shutil.copy('/tmp/leaflet.min.js',S+'leafl.js')
def ver(n,mark=None,name=None):
    for f in os.listdir(A):
        if not f.endswith('.js') or f=='sw.js':continue
        t=open(A+f).read().replace(".js?v=149'",f".js?v={n}'").replace('const VER=149;',f'const VER={n};')
        t=re.sub(r"https://www\.gstatic\.com/firebasejs/[\d.]+/[\w-]+\.js",'/mockr.js?v=1',t)
        if f=='config.js':t='export const firebaseConfig={apiKey:"x"}'
        if name:t=t.replace('للنساء والرجال',name)
        open(S+f,'w').write(f'/*v{mark or n}*/'+t)
    h=open(A+'index.html').read().replace('v=149"',f'v={n}"');h=re.sub(r'<link[^>]*(gstatic|googleapis|cdnjs)[^>]*>','',h);h=re.sub(r'<script src="https://cdnjs[^>]*>','<script src="leafl.js?v=1">',h)
    open(S+'index.html','w').write(h);open(S+'version.txt','w').write(str(n))
t=open(S+'mockr.js').read().replace('https://app.test/','/');shutil.copy('/home/claude/real/rules/rules.mjs',S+'rules.mjs');shutil.copy('/home/claude/real/app/firestore.rules',S+'rules.txt');open(S+'mockr.js','w').write('/*v1*/'+t);x=open(S+'leafl.js').read();open(S+'leafl.js','w').write('/*v1*/'+x)
ver(149);H=[]
s=open(S+'index.html').read()
class Q(http.server.SimpleHTTPRequestHandler):
    delay=0;dead=False
    def __init__(s,*a,**k):super().__init__(*a,directory=S,**k)
    def do_GET(s):
        H.append(s.path);R='rules' in s.path;time.sleep(0 if R else Q.delay)
        if Q.dead and not R:s.connection.close();return
        try:super().do_GET()
        except Exception:pass
    def log_message(s,*a):pass
v=http.server.ThreadingHTTPServer(('localhost',8991),Q);threading.Thread(target=v.serve_forever,daemon=True).start()
ok=bad=0
def T(n,c):
    global ok,bad
    ok+=bool(c);bad+=not c;print('✓' if c else '✗',n)
U='http://localhost:8991/'
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':390,'height':844},service_workers='allow');g=c.new_page();er=[];g.on('console',lambda m:print('   C',m.text[:300]) if m.type=='error' else None);g.on('pageerror',lambda e:er.append(str(e)))
    g.goto(U);g.wait_for_selector('#v input');g.wait_for_timeout(6000)
    k=g.evaluate("caches.open('files1').then(c=>c.keys()).then(l=>l.map(x=>x.url))");print(len(k));T('انحفظت الملفات',any('app.js?v=149' in x for x in k) and any(x.endswith('8991/') for x in k) and any('front.webp' in x for x in k))
    H.clear();g.goto(U);g.wait_for_selector('#v input');g.wait_for_timeout(500);T('ثاني فتحة ما تنزل الكود',not any('app.js' in x or 'front' in x or 'tcard' in x for x in H));print(H)
    Q.delay=9;t0=time.time();g.goto(U,wait_until='commit');g.wait_for_selector('#v input',timeout=9000);d=time.time()-t0;print(round(d,1));T('نت بطيء كلش: يفتح بأقل من ٥ ثواني',d<5)
    Q.delay=0;g.wait_for_timeout(9500)
    ver(148,name='هلا بيك');g.goto(U);g.wait_for_timeout(5000);T('التحديث الجديد ينزل','هلا بيك' in g.inner_text('#v'))
    g.wait_for_timeout(1500);ver(149,mark=148,name='قديم');g.goto(U);g.wait_for_timeout(5000);k=g.evaluate("caches.open('files1').then(c=>c.keys()).then(l=>l.map(x=>x.url))");T('ملف مو مطابق ما ينحفظ',not any('app.js?v=149' in x for x in k))
    ver(149,name='الصحيح');g.goto(U);g.wait_for_timeout(5000);T('يصلح نفسه','الصحيح' in g.inner_text('#v'))
    g.wait_for_timeout(1500);k=g.evaluate("caches.open('files1').then(c=>c.keys()).then(l=>l.map(x=>x.url))");T('يمسح القديم',not any('app.js?v=149' in x for x in k));T('ماكو أخطاء',not er);print(er[:3])
    Q.dead=True;g.goto(U,wait_until='commit');g.wait_for_selector('#v input',timeout=9000);T('بدون نت تفتح الشاشة',1)
print('ناجح',ok,'فاشل',bad)
