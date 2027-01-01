from h import *
from playwright.sync_api import Browser
_o=Browser.new_context
def _n(self,**k):k['device_scale_factor']=2;return _o(self,**k)
Browser.new_context=_n
D='/home/claude/pdf/166/'
with P() as p:
    db=seed(plan=85,crOn=True);db['users/x1']={'name':'محمد كاظم','phone':'07710001111','role':'c','g':'f','bal':0}
    db['users/x2']={'name':'سجاد علي','phone':'07710001112','role':'c','g':'m','bal':0,'ref':'u'+ph['c'],'refS':'wait'}
    for i,(n,g) in enumerate([('أبو كرار','f'),('عبد الله حسن','f'),('نور علي','f'),('أم محمد','f'),('زينب محمد','f'),('صباح كاظم','f'),('السيد علي','f')]):db['users/y%d'%i]={'name':n,'phone':'0772000%04d'%i,'role':'c','g':g,'bal':0}
    H.keep=True;h=H(p,db);a=h.page('a');a.wait_for_timeout(2500)
    a.evaluate("document.querySelector('[data-sec=tree]').click()");a.wait_for_timeout(900)
    a.click('[data-tk=c]');a.wait_for_timeout(300);b=a.locator('[data-sq="a|0|x1"]');ck('محمد بداية شجرة',b.count()==1 and 'محمد كاظم' in b.inner_text() and a.locator('[data-sq="a|0|x2"]').count()==0)
    a.evaluate("scrollTo(0,0)");a.wait_for_timeout(200);a.screenshot(path=D+'9 بداية الشجرة.png');b.click();a.wait_for_timeout(400);ck('ما دعا أحد','بداية شجرة' in a.inner_text('.sqb'));a.screenshot(path=D+'11 محمد مفتوح.png')
    a.evaluate("window.prompt=()=>'%s';window.confirm=()=>true"%ph['c']);a.click('[data-rfx=x1]');a.wait_for_timeout(900);u=h.db(a,'users/x1');ck('انربط',u.get('ref')=='u'+ph['c'],(u,toast(a)));ck('ما بقى راس شجرة',b.count()==0)
    a.wait_for_timeout(1200);t=h.db(a,'team/u'+ph['c']);ck('بشجرة نور',any(q['i']=='x1' for q in (t or {}).get('l',[])),t)
    a.evaluate("document.querySelector('[data-nav=hub]').click()");a.wait_for_timeout(300)
    print([x for x in a.evaluate("[...document.querySelectorAll('[data-sec]')].map(e=>e.dataset.sec+':'+e.innerText.replace(/\\n/g,' '))")])
    a.evaluate("document.querySelector('[data-sec=reg]').click()");a.wait_for_timeout(900)
    ck('تصحح وحده',all(h.db(a,'users/y%d'%i)['g']==g for i,g in enumerate('mmffffm')) and h.db(a,'users/x1').get('gx')==True and h.db(a,'config/main').get('mfx')==True)
    ck('ماكو زر',a.locator('[data-ugx],[data-a=menfix]').count()==0);b=a.locator('[data-ung=x1]');b.evaluate("e=>scrollTo(0,e.getBoundingClientRect().top+scrollY-350)");a.wait_for_timeout(200);a.evaluate("document.getElementById('toast').style.display='none'");a.screenshot(path=D+'10 تصحيح النوع.png')
    a.locator('[data-ung=y1]').click();a.wait_for_timeout(700);ck('ترجع زبونة',h.db(a,'users/y1')['g']=='f')
    ck('صار زبون',h.db(a,'users/x1')['g']=='m');t=h.db(a,'team/u'+ph['c']);ck('بالشجرة رجل',[q['k'] for q in t['l'] if q['i']=='x1']==['m'],t);ck('العرض',wide(a)<=390,wide(a))
    g=h.x.new_page();g.on('pageerror',lambda e:er.append(str(e)));g.goto('https://app.test/');g.wait_for_selector('[data-a=reg]');g.click('[data-a=reg]');g.wait_for_timeout(400)
    ck('ما مختار شي',g.locator('.rgk button').count()==3 and g.locator('#auth').count()==0);g.evaluate("scrollTo(0,0)");g.screenshot(path=D+'8 حساب جديد.png')
    g.click('.rgk [data-reg=m]');g.wait_for_timeout(300);ck('زبون',g.locator('[data-reg=m][aria-pressed=true]').count()==1);g.fill('#name','محمد جديد');g.fill('#phone','07712345679');g.fill('#pass','abc12345');g.click('#auth .main');g.wait_for_timeout(2000)
    ck('تسجل رجل',any(v.get('name')=='محمد جديد' and v.get('g')=='m' for k,v in h.db(g).items() if k.startswith('users/')),toast(g))
with P() as p:
    db=seed(plan=85,crOn=True);db['users/u'+ph['m']].update(gx=True);h=H(p,db);c=h.page('m');c.wait_for_timeout(1500);c.locator('[data-dest],#to').first.evaluate("e=>0") if 0 else None
    ck('الرقم مخفي بالكود',"me.gx||cfg.hideN||mHid()?{}:{custPhone" in open('/home/claude/real/app/app.js').read())
end()
