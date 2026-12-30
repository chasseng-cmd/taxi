from h import *
import h as Q
from playwright.sync_api import Browser
_o=Browser.new_context
def _n(self,**k):
    k['device_scale_factor']=2;return _o(self,**k)
Browser.new_context=_n
def api(q):
    if q.method=='GET':return {'on':1,'k':'x','u':''}
    b=json.loads(q.post_data);return {'c':'mrktz'} if b['a']=='code' else {'l':[]} if b['a'] in('inbox','can') else {'n':0}
Q.PUSH=api
S=lambda g,n,**k:(g.evaluate("document.getElementById('toast').style.display='none'"),g.wait_for_timeout(250),g.screenshot(path=f'/tmp/wm/g/{n}.png',**k))
with P() as p:
    db=seed(plan=85,tcOn=True,cards=True,wa='07800000000',pays=[{'n':'ماستر','a':'x'},{'n':'زين كاش','a':'07800000000'},{'n':'نقداً للإدارة','a':''}]);db['config/main']['verOn']=False
    db['users/u'+ph['c']].update({'cb':12000,'bal':1500,'rn':4});H.keep=True;h=H(p,db);c=h.page('c');T={}
    c.wait_for_timeout(800);S(c,'home')
    c.select_option('[data-s=to]','حي السعد');c.wait_for_timeout(1300);c.evaluate('scrollTo(0,520)');S(c,'order');T['order']=c.inner_text('#v')
    c.click('[data-nav=acc]');c.wait_for_timeout(500);c.evaluate('scrollTo(0,0)');S(c,'acc');T['acc']=c.inner_text('#v')
    c.locator('#v [data-pg=wal]').first.click();c.wait_for_timeout(500);c.evaluate('scrollTo(0,0)');S(c,'wal');T['wal']=c.inner_text('#v')
    c.click('[data-nav=acc]');c.wait_for_timeout(300);c.locator('[data-pg=apq]').click();c.wait_for_selector('.dqr');c.wait_for_timeout(600);S(c,'apq');T['apq']=c.inner_text('#v')
    for t,n in(('المكافآت','rew'),('ارب','ear')):
        c.locator('nav button',has_text=t).click();c.wait_for_timeout(500);c.evaluate('scrollTo(0,0)');S(c,n);T[n]=c.inner_text('#v')
    c.click('[data-nav=acc]');c.wait_for_timeout(300);c.locator('.mrow b',has_text='تعليمات').click();c.wait_for_timeout(400);T['help']=c.inner_text('#v')
    x=h.b.new_context(viewport={'width':390,'height':844});x.route('**/*',Q.serve);g=x.new_page();g.goto('https://app.test/');g.wait_for_selector('#pass');S(g,'login');g.locator('button',has_text='إنشاء حساب').click();g.wait_for_timeout(400);g.locator('[data-reg]').first.scroll_into_view_if_needed();S(g,'reg');g.evaluate("document.querySelector('#name').scrollIntoView({block:'start'});scrollBy(0,-60)");g.fill('#name','نور حسين');g.fill('#phone','07705550103');g.fill('#pass','secret1');g.evaluate('document.activeElement.blur()');S(g,'reg2')
    for k,v in T.items():print('#####',k);print(v[:5200 if k=='help' else 1300])
    end()
