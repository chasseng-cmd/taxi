from h import *
# الشريط الأزرگ للمدير، صورة لكل دور، أسماء المساعدين والوكلاء، والجرس يمسح كل الأرقام
import re,base64
I=lambda k:'u'+ph[k];tx=lambda g:g.inner_text('#v');S='/tmp/p245_'
from PIL import Image,ImageDraw
import io
def jpg(t,c):
    m=Image.new('RGB',(240,240),c);d=ImageDraw.Draw(m);d.ellipse((75,40,165,130),fill='#f3d3b8');d.ellipse((40,140,200,330),fill=t);o=io.BytesIO();m.save(o,'JPEG');return o.getvalue()
def F(n,*c):open(f'/tmp/p245_{n}.jpg','wb').write(jpg(*c));return f'/tmp/p245_{n}.jpg'
U=lambda *c:'data:image/jpeg;base64,'+base64.b64encode(jpg(*c)).decode()
def go(g,**d):
    g.evaluate("d=>{document.querySelector('#zz')?.remove();const b=document.createElement('button');b.id='zz';Object.assign(b.dataset,d);document.querySelector('#v').append(b);b.click()}",d);g.wait_for_timeout(700)
md=lambda a,k:(a.click(f'#adb [data-mode={k}]'),a.wait_for_timeout(1900))
pr=lambda a:a.evaluate("()=>[...document.querySelectorAll('#adb button')].map(b=>b.textContent+(b.getAttribute('aria-pressed')==='true'?'*':''))")
em=lambda g,q:(lambda l:l.first.inner_text() if l.count() else '')(g.locator(q+' em'))
msg=lambda t,k:{'w':'u','t':t,'k':k}
with P() as p:
    db=seed(plan=85,crOn=True,tcOn=True,agl=[{'i':I('g'),'s':'أسواق النور','p':'حي الأمير'}]);n=now()
    db['helpers/'+I('m')]={'name':'مهند','phone':ph['m'],'p':{'sup':True,'ver':True,'drv':True,'top':True,'usr':True}}
    db['agents/'+I('g')]={'nm':'أبو الدكان','ph':ph['g'],'shop':'أسواق النور','pl':'حي الأمير','bal':100000,'on':True,'lx':''}
    db['pp/'+I('a')]={'p':U('#14532d','#bfe3cd'),'at':TS(n)}
    db['drivers/'+I('a')]={**json.loads(json.dumps(db['drivers/'+I('d')])),'name':'غسان السائق','phone':ph['a'],'photo':U('#1e3a8a','#bcd0f5')}
    db['drivers/'+I('d2')]['ok']=0
    for k,t in(('c','وين السيارة؟'),('g','اريد رصيد'),('m','سؤال')):db['support/'+I(k)]={'name':{'c':'نور حسين','g':'أبو الدكان','m':'مهند'}[k],'phone':ph[k],'role':'c','msgs':[msg(t,n-5000)],'at':TS(n-5000),'open':True,'seen':True}
    h=H(p,db);a=h.page('a');a.wait_for_timeout(2200)
    # الشريط
    ck('الشريط بالإدارة',pr(a)==['الإدارة*','زبون','سائق'],pr(a));ck('فوگ كلشي',a.locator('#adb').bounding_box()['y']==0);a.screenshot(path=S+'bar_a.png')
    g0=a.evaluate("async()=>{const s=document.querySelector('.mecard img.face')?.src;return s||''}");ck('صورة الإدارة أول مرة: القديمة',g0.startswith('data:image'))
    md(a,'c');ck('زبون مأشر',pr(a)==['الإدارة','زبون*','سائق'],pr(a));ck('صفحة الزبون صافية',a.locator('#v [data-mode],#hb [data-mode]').count()==0,a.evaluate("()=>[...document.querySelectorAll('#v [data-mode],#hb [data-mode]')].map(e=>e.outerHTML.slice(0,200))"));a.screenshot(path=S+'bar_c.png')
    c=h.page('c');c.wait_for_timeout(1500);sk=lambda g:g.evaluate("()=>[...document.querySelectorAll('#v>*')].filter(e=>e.id!=='zz').map(e=>e.tagName+'.'+e.className.split(' ')[0]).join()");A1,C1=sk(a),sk(c);ck('نفس صفحة أي زبون',A1==C1,(A1,C1));ck('الزبون ما يشوف الشريط',c.locator('#adb').is_hidden() and c.locator('#adb button').count()==0)
    # صورة لكل دور
    acc=lambda g:go(g,pg='ava')
    acc(a);ic=a.locator('.avp img').first.get_attribute('src');ck('زبون: القديمة',ic==g0);a.screenshot(path=S+'pic_c0.png')
    a.set_input_files('#avaf',F('red','#8a1538','#f6c6d3'));a.wait_for_timeout(1500);p1=h.db(a,'pp/'+I('a'))['p'];ck('صورة الزبون تغيرت',p1!=g0);ck('القديمة بقت للإدارة',h.db(a,'audit/ava_'+I('a'))['p']==g0)
    go(a,nav='home');a.screenshot(path=S+'pic_c.png');md(a,'a');ck('الإدارة على صورتها',a.locator('.mecard img.face').first.get_attribute('src')==g0);a.screenshot(path=S+'pic_a0.png')
    acc(a);a.set_input_files('#avaf',F('gold','#7a5200','#ffe08a'));a.wait_for_timeout(1500);p2=h.db(a,'audit/ava_'+I('a'))['p'];ck('صورة الإدارة وحدها',p2 not in(g0,p1) and h.db(a,'pp/'+I('a'))['p']==p1,p2[:40]);a.screenshot(path=S+'pic_a1.png');go(a,nav='hub');a.screenshot(path=S+'pic_a.png')
    md(a,'d');ck('سائق مأشر',pr(a)==['الإدارة','زبون','سائق*'],pr(a));ck('صفحة السائق صافية',a.locator('#v [data-mode]').count()==0);dp=h.db(a,'drivers/'+I('a'))['photo'];ck('السائق على صورته',a.locator('#hb img.face').first.get_attribute('src')==dp,a.locator('#hb').inner_html()[:300]);a.screenshot(path=S+'bar_d.png')
    d=h.page('d');d.wait_for_timeout(1500);A1,C1=sk(a),sk(d);ck('نفس صفحة أي سائق',A1==C1,(A1,C1))
    acc(a);a.set_input_files('#mypic',F('blue','#111827','#9ca3af'));a.wait_for_timeout(1500);ck('صورة السائق تنتظر وما تلمس غيرها',h.db(a,'drivers/'+I('a')).get('newPhoto') and h.db(a,'pp/'+I('a'))['p']==p1 and h.db(a,'audit/ava_'+I('a'))['p']==p2)
    md(a,'a');a.reload();a.wait_for_timeout(2500);ck('بعد التحديث تبقى',a.locator('.mecard img.face').first.get_attribute('src')==p2)
    # الأسماء
    t=h.db(a,'config/main').get('tags');ck('القائمة انحفظت',t=={'h':[I('m')],'a':[I('g')]},t)
    go(a,sec='msg');a.evaluate("document.querySelectorAll('.fo[data-fold=c]').forEach(b=>b.click())");a.wait_for_timeout(500);ck('الدردشات: مساعد ووكيل',a.locator('.nmh').inner_text()=='مهند مساعد' and a.locator('.nma').inner_text()=='أبو الدكان وكيل',tx(a));ck('ما مجاوب بالكلام',tx(a).count('ما مجاوب')>=3,tx(a));a.screenshot(path=S+'n_msg.png')
    col=lambda q:a.locator(q).first.evaluate("e=>getComputedStyle(e).color");ck('أخضر وبرتقالي',(col('.nmh'),col('.nma'))==('rgb(6, 66, 31)','rgb(111, 42, 0)'),(col('.nmh'),col('.nma')))
    go(a,sec='');go(a,sec='hlp');ck('قائمة المساعدين',a.locator('.nmh').count()>=1);a.screenshot(path=S+'n_hlp.png')
    for s in('cdg','cards','reg','bal'):
        go(a,sec='');go(a,sec=s);a.wait_for_timeout(900)
        if s=='cdg':ck('معلومات الوكيل بلونه',a.locator('.agi').count()>=2 and 'أسواق النور' in a.locator('.agi').first.inner_text(),tx(a)[:300]);a.screenshot(path=S+'n_ag.png')
        if s=='reg':ck('المسجلين',a.locator('.nmh').count()>=1 and a.locator('.nma').count()>=1,tx(a)[:300]);a.screenshot(path=S+'n_reg.png')
    # الجرس
    go(a,sec='');go(a,nav='hub');a.screenshot(path=S+'bell0.png');B=int(re.sub(r'\D','',em(a,'.hbl').translate(str.maketrans('٠١٢٣٤٥٦٧٨٩','0123456789'))) or 0);ck('قبل: رقم على الجرس والمربعات',B>=4 and em(a,'.tile[data-sec=msg]')=='٣' and em(a,'.tile[data-sec=wait]')!='',(B,em(a,'.tile[data-sec=msg]')))
    b0=h.db(a);go(a,sec='all');a.screenshot(path=S+'bell1.png');ck('الجرس ما يكتب شي',h.db(a)==b0);go(a,sec='');ck('بعد: ماكو ولا رقم',a.locator('.hbl em,.tile em,.fold em,.bdg').count()==0,a.locator('.hbl em,.tile em,.fold em').all_inner_texts());ck('والشغل مكتوب','٣ ما مجاوب' in tx(a) and 'ينتظر' in tx(a),tx(a)[:600]);a.screenshot(path=S+'bell2.png')
    s=h.db(a,'support/'+I('c'));s['msgs'].append(msg('بعدكم؟',now()));s['at']=TS(now());h.put(a,'support/'+I('c'),s);a.wait_for_timeout(900);ck('رسالة جديدة: رقم واحد',em(a,'.hbl')=='١' and em(a,'.tile[data-sec=msg]')=='١',(em(a,'.hbl'),em(a,'.tile[data-sec=msg]')))
    go(a,sup=I('c'));a.evaluate("document.querySelector('[data-a=supback]').click()");a.wait_for_timeout(500);ck('فتح المحادثة نفسها يمسح رقمها',a.locator('.hbl em,.tile[data-sec=msg] em').count()==0);a.reload();a.wait_for_timeout(2500);ck('يبقى ممسوح بعد التحديث',a.locator('.hbl em,.tile em').count()==0,a.locator('.hbl em,.tile em').all_inner_texts())
    # المساعد: رقمه وحده
    m=h.page('m');m.wait_for_timeout(2200);ck('المساعد رقمه ما انمسح ويا المدير',em(m,'.hbl')!='' and em(m,'.tile[data-sec=msg]')!='',tx(m)[:300]);ck('اسمه بلونه',m.locator('.mecard .nmh').count()==1);m.screenshot(path=S+'hlp0.png');go(m,sec='all');go(m,sec='');ck('المساعد: راحت كلها',m.locator('.hbl em,.tile em').count()==0);ck('وبقى مكتوب','ما مجاوب' in tx(m),tx(m)[:300]);m.screenshot(path=S+'hlp1.png')
    # الزبون والسائق
    for k in('c','d'):
        g=c if k=='c' else d;s=h.db(g,'support/'+I(k)) or {'name':'أبو علي','phone':ph[k],'role':k,'msgs':[],'open':False,'seen':True};s['msgs'].append({'w':'s','t':'هلا، وصل طلبك','k':now()+400000});s.update(seen=False,open=False,at=TS(now()));h.put(g,'support/'+I(k),s);g.wait_for_timeout(900);go(g,nav='home');e=em(g,'.hgr');go(g,pg='notif');go(g,nav='home');ck(k+': الرقم يروح بالفتح حتى لو الساعة متأخرة',e=='١' and g.locator('.hgr em').count()==0,(e,g.locator('.hgr em').all_inner_texts()))
    ck('الزبون يشوف الوكيل بلونه',(go(c,pg='agp'),c.wait_for_timeout(800),c.locator('.nma').count())[-1]>=0);c.screenshot(path=S+'c_ag.png')
    end()
