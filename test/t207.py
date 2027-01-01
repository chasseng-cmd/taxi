# الأرقام: عربي 123 وفارسي بكل خانة، وكلمة المرور القديمة والجديدة
from h import *
S='/tmp/p207_';I=lambda k:'u'+ph[k]
AR=str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩');FA=str.maketrans('0123456789','۰۱۲۳۴۵۶۷۸۹')
def ty(g,sel,v):g.click(sel);g.fill(sel,'');[g.keyboard.type(x) for x in v]
def go(g,a):g.evaluate("a=>{document.activeElement?.blur();const b=document.createElement('button');Object.assign(b.dataset,a);document.querySelector('#v').append(b);b.click();b.remove()}",a);g.wait_for_timeout(700)
def login(p,w):
    g=h.x.new_page();g.on('pageerror',lambda e:er.append(str(e)));g.add_init_script("sessionStorage.u||''");g.goto('https://app.test/');g.wait_for_selector('#phone');ty(g,'#phone',p);ty(g,'#pass',w);g.click('#auth .main');g.wait_for_timeout(1800);r=g.locator('#phone').count()==0;t=toast(g);return g,r,t
with P() as p:
    db=seed(plan=85,cards=True);db['users/'+I('c')].update(cb=20000,bal=20000);db['upin/'+I('c')]={'c':'7391','n':0,'g':'','by':'','at':TS(now()-9e8),'tr':''}
    h=H(p,db);z=h.x.new_page();z.goto('https://app.test/');z.evaluate("p=>{const o=JSON.parse(localStorage.pw);o['%s@phone.banat-taxi.app']='سر١٢٣٤٥';localStorage.pw=JSON.stringify(o)}"%ph['m'],0);z.close()
    for n,a,b,ok in(('عربي للرقم والكلمة',ph['c'].translate(AR),'secret١',True),('فارسي',ph['c'].translate(FA),'secret۱',True),('إنكليزي',ph['c'],'secret1',True),('كلمة قديمة عربية تنكتب إنكليزي',ph['m'],'سر12345',True),('كلمة قديمة عربية مثل ما هي',ph['m'].translate(AR),'سر١٢٣٤٥',True),('غلط ينرفض',ph['c'],'secret٢',False)):
        g,r,t=login(a,b);ck('دخول: '+n,r==ok,t);g.close()
    c=h.page('c')
    # الرقم السري: القديم والجديد عربي
    go(c,{'tz':'br:go|upn'});c.wait_for_timeout(500);ty(c,'#brn0','٧٣٩١');ty(c,'#brn1','٢٥٨٠');ty(c,'#brn2','2580');c.click('#brn .main');c.wait_for_timeout(900);ck('الرقم السري عربي وإنكليزي',h.db(c,'upin/'+I('c'))['c']=='2580',(toast(c),h.db(c,'upin/'+I('c'))))
    # السحب
    go(c,{'pg':'wd'});c.wait_for_timeout(600);ty(c,'#wdn','٧٥٠٠');ck('المبلغ يتحول',c.input_value('#wdn')=='7500',c.input_value('#wdn'));ck('يحسب',len(c.inner_text('#wdx'))>10);ty(c,'#wda','٠٧٧٠١١١٢٢٣٣');ck('رقم المحفظة يتحول',c.input_value('#wda')=='07701112233')
    ty(c,'#wdn','٩٩٩');c.click('#wdf .main');c.wait_for_timeout(300);ck('أقل من الحد ينگال',toast(c)!='' and 'support/'+I('c') not in h.db(c),toast(c));ty(c,'#wdn','۵۰۰۰');c.click('#wdf .main');c.wait_for_timeout(900);ck('وصل الطلب',h.db(c,'support/'+I('c'))['msgs'][-1]['t']=='💸 سحب 5000 دينار. الحساب: زين كاش 07701112233',h.db(c).get('support/'+I('c')))
    # الإدارة: مبلغ ونسبة
    a=h.page('a');go(a,{'sec':'pay'});ty(a,'[data-rate=cbM]','٦٠٠٠٠');a.evaluate('document.activeElement.blur()');a.wait_for_timeout(900);ck('الإدارة: الحد',h.db(a,'config/main')['rate']['cbM']==60000,(h.db(a,'config/main')['rate'].get('cbM'),toast(a)))
    go(a,{'sec':'price'});n=a.locator('#v [data-nu]').count();bad=a.evaluate("()=>{const r=[];for(const e of document.querySelectorAll('#v input[data-nu]')){const o=e.value;e.value='١٢٣';e.dispatchEvent(new Event('input',{bubbles:true}));if(e.value!=='123')r.push(e.id||JSON.stringify(e.dataset));e.value=o}return r}");ck(f'كل خانات الأسعار {n}',n>5 and not bad,bad)
    # تسجيل جديد
    g=h.x.new_page();g.goto('https://app.test/');g.wait_for_selector('#phone');g.click('[data-a=reg]');g.locator('[data-reg=m]').first.click();g.wait_for_timeout(400)
    for s,v in(('#name','علي كاظم'),('#phone','٠٧٧١٢٣٤٩٨٧٦'),('#pass','كلمة٤٥٦')):ty(g,s,v)
    for s in g.locator('#auth input[type=checkbox]').all():s.check()
    g.click('#auth .main');g.wait_for_timeout(2500);pw=json.loads(g.evaluate('localStorage.pw'));ck('التسجيل ينحفظ بشكل واحد',pw.get('07712349876@phone.banat-taxi.app')=='كلمة456',(toast(g),[k for k in pw if '9876' in k]));g.close()
    for w0 in('كلمة٤٥٦','كلمة456'):g,r,t=login('07712349876',w0);ck('يدخل بـ'+w0,r,t);g.close()
    end()
