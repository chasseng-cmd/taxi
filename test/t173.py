from h import *
from playwright.sync_api import Browser
_o=Browser.new_context
def _n(self,**k):
    k['device_scale_factor']=2;return _o(self,**k)
Browser.new_context=_n
N=lambda k:'u'+ph[k]
def S(g,n,sel=None,off=110,keep=0):
    if not keep:g.evaluate("document.getElementById('toast').style.display='none'")
    if sel:g.evaluate("([s,o])=>{const e=document.querySelector(s);e&&scrollBy(0,e.getBoundingClientRect().top-o)}",[sel,off])
    g.wait_for_timeout(250);g.screenshot(path='/tmp/wn/c_%s.png'%n);g.evaluate("document.getElementById('toast').style.display=''")
def nv(d):
    for _ in range(3):
        if d.locator('#nv:not([hidden]) [data-a=nav]').count():d.locator('#nv [data-a=nav]').click();d.wait_for_timeout(300)
def lk(h,g):t=h.trips(g);return max(t,key=lambda k:t[k]['created']['__t'] if isinstance(t[k]['created'],dict) else 0)
ls=lambda h,g:h.trips(g)[lk(h,g)]
with P() as p:
    db=seed(plan=85,cards=True,tcOn=True);db['config/main']['pin2']=False;C,D=N('c'),N('d');H.keep=True;h=H(p,db);d=h.page('d');c=h.page('c');d.wait_for_timeout(800)
    cr=lambda:h.db(d,'drivers/'+D)['cr']
    def start():
        c.select_option('[data-s=to]','المناذرة');c.wait_for_timeout(1200);c.click('[data-a=order]');c.wait_for_timeout(900);d.wait_for_selector('[data-a=accept]',timeout=9000);d.click('[data-a=accept]');d.wait_for_timeout(1200);nv(d);d.click('#v [data-step=here]');d.wait_for_timeout(900);nv(d)
        c.evaluate("document.querySelector('[data-a=ak]')?.click()");d.wait_for_timeout(700)
    d.click('[data-a=on]');d.wait_for_timeout(700);b=cr();start();ck('قبل البداية ما ينخصم',cr()==b,(b,cr()))
    d.click('#v [data-step=ride]');d.wait_for_timeout(1500);T=ls(h,d);k=T['fare']*T['com']//100;print(T['fare'],k,toast(d));ck('بدت وانخصمت',T['status']=='ride' and T['cp']==k and cr()==b-k,(b,cr(),toast(d)));S(d,'1',keep=1);nv(d);S(d,'1b',keep=1)
    c.wait_for_timeout(900);ck('السؤال طلع',c.locator('#inq').count()==1 and c.locator('#inq a[href^="tel:"]').count()==1);S(c,'q');c.click('#inq [data-a=sos]');c.wait_for_timeout(500);ck('الطوارئ تنفتح',c.locator('#inq').count()==0);S(c,'sos');c.reload();c.wait_for_timeout(1800);ck('يبقى بعد التحديث',c.locator('#inq').count()==1);c.click('[data-a=inn0]');c.wait_for_timeout(2500);T=ls(h,d);ck('رجعت للسائق',T['status']=='here' and T['cp']==0 and cr()==b,(T['status'],T.get('cp'),cr(),toast(d)));S(d,'2',keep=1)
    c.evaluate("document.querySelector('[data-a=ak]')?.click()");d.wait_for_timeout(700);nv(d);d.click('#v [data-step=ride]');d.wait_for_timeout(1500);T=ls(h,d);ck('انخصمت ثاني مرة',T['status']=='ride' and cr()==b-k and T['nb'] is False,(cr(),T));nv(d);c.wait_for_timeout(500);ck('يسأل من جديد',c.locator('#inq').count()==1);c.click('[data-a=inn1]');c.wait_for_timeout(900);ck('نعم',c.locator('#inq').count()==0 and ls(h,d)['inn'] is True)
    d.evaluate("history.length");h.put(d,lk(h,d),{'fare':T['fare']+2000,'xf':2000});d.wait_for_timeout(600);nv(d);d.click('#v [data-step=done]');d.wait_for_timeout(1800);k2=(T['fare']+2000)*T['com']//100;ck('النهاية: الفرق بس',ls(h,d)['status']=='done' and cr()==b-k2,(b,k,k2,cr(),toast(d)));t1=lk(h,d)
    d.click('[data-nav=acc]');d.wait_for_timeout(400);d.evaluate("document.querySelector('[data-pg=mov]')?.click()");d.wait_for_timeout(500);print(d.inner_text('#v')[:300]);S(d,'3')
    # رحلة ثانية: الإدارة تنهيها وترجع النسبة
    d.click('[data-nav=home]');d.wait_for_timeout(400);h.put(d,t1,{'status':'closed','paid':'ok'});d.wait_for_timeout(600);c.reload();c.wait_for_timeout(1800);d.reload();d.wait_for_timeout(1800);d.evaluate("document.querySelector('[data-a=on]')?.click()");d.wait_for_timeout(800);b=cr();start();d.click('#v [data-step=ride]');d.wait_for_timeout(1500);T=ls(h,d);k=T['cp'];ck('الثانية انخصمت',cr()==b-k);h.put(d,lk(h,d),{'sr':TS(now()-720000)});c.wait_for_timeout(900);c.click('[data-a=inn0]');c.wait_for_timeout(900);ck('لا متأخرة: بلاغ وما ترجع',ls(h,d)['status']=='ride' and ls(h,d)['inn'] is False and cr()==b-k and any('_nin_' in q for q in h.db(c)),toast(c))
    a=h.page('a');a.wait_for_timeout(1200);a.evaluate("window.confirm=t=>{window.__c=t;return true}");a.click('[data-sec=find]');a.wait_for_timeout(400);a.fill('#fdq','المناذرة');a.click('#fdf .main');a.wait_for_timeout(1500);a.locator(f'tr[data-tr="{lk(h,d).split('/')[-1]}"] .tnm').click();a.wait_for_timeout(500);ck('زر الترجيع',a.locator('[data-cpb]').count()==1);S(a,'4','.tdx',260)
    ck('الجواب عند الإدارة','جاوب لا' in a.inner_text('.tdx'));a.locator('[data-cpb]').click();a.wait_for_timeout(2000);print(a.evaluate('window.__c'));T=ls(h,d);ck('رجعت من الإدارة',cr()==b and T['status']=='cancel' and T['cpb'] is True,(b,cr(),T['status'],toast(a)))
    a.wait_for_timeout(400);a.locator(f'tr[data-tr="{t1.split('/')[-1]}"] .tnm').click();a.wait_for_timeout(500);print(a.inner_text('.tdx') if a.locator('.tdx').count() else 'مغلق',a.locator('.tdx').count(),h.trips(d)[t1]);a.screenshot(path='/tmp/wn/dbg.png');b=cr();a.locator('[data-cpb]').click(timeout=4000);a.wait_for_timeout(1500);ck('رحلة خلصانة ترجع مرة',cr()==b+k2 and a.locator('[data-cpb]').count()==0,(b,cr(),k2))
    x=a.evaluate("1");ck('عرض',wide(a)<=390 and wide(d)<=390);end()
