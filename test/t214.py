from h import *
# الدفعة ٤: حجز مسبق واختار «من محفظتي»: السائق يعرف من تبدي الرحلة، ويدفع من رصيده أو تك
S='/tmp/p214_';I=lambda k:'u'+ph[k]
t=lambda h:time.strftime('%Y-%m-%dT%H:%M',time.localtime(time.time()+h*3600))
with P() as p:
    db=seed(plan=85,tcOn=True,rate={'whN':0});db['users/'+I('c')].update(bal=9000,cb=0);db['upin/'+I('c')]={'c':'2468','n':0,'g':'','by':'','at':TS(now()),'tr':''};db['drivers/'+I('d')]['cr']=50000
    h=H(p,db);h.ask=True;c=h.page('c');d=h.page('d');d.wait_for_timeout(700)
    def bk(pay,n):
        c.click('[data-svc=b]');c.wait_for_timeout(600);c.select_option('[data-s=to]','حي السعد');c.wait_for_timeout(500);c.fill('[data-px=at]',t(5));c.press('[data-px=at]','Tab');c.wait_for_timeout(500)
        if not c.locator('[data-pay=w]').count():c.click('[data-a=pyo]');c.wait_for_timeout(300)
        c.click(f'[data-pay={pay}]');c.wait_for_timeout(300)
        if n==0:c.screenshot(path=S+'1.png',full_page=True)
        ck(pay+' اختياره مأشر',c.locator(f'[data-pay={pay}]').first.get_attribute('aria-pressed')=='true')
        b0={k for k in h.db(c) if k.startswith('bk/')};c.evaluate("window.confirm=t=>{window.__c=t;return true}");c.click('[data-a=book]')
        for _ in range(3):
            c.wait_for_timeout(700)
            if c.locator('#pks').is_visible():c.click('#pks')
            elif c.locator('#pkok').is_visible():c.click('#pkok')
        b=[k for k in h.db(c) if k.startswith('bk/') and k not in b0];ck('انحجز',len(b)==1,toast(c));ck('السؤال يذكر طريقة الدفع',('من محفظتك' if pay=='w' else 'نقداً للسائق') in c.evaluate('window.__c'),c.evaluate('window.__c'));return b[0]
    def go(b,pv):
        d.evaluate("document.querySelector('[data-nav=home]')?.click()");d.wait_for_selector('[data-bk^=ok]',timeout=9000);d.click('[data-bk^=ok]');d.wait_for_timeout(900);h.put(d,b,{'when':TS(now()+18e5)});d.wait_for_timeout(700);d.click('[data-bk^=go]');d.wait_for_timeout(1800);k='trips/'+b[3:];T=h.db(c,k);ck('بدت الرحلة',T and T['status']=='acc',toast(d));ck('طريقة الدفع وصلت الرحلة',(T or {}).get('pv','c')==pv,(T or {}).get('pv'));return k
    b=bk('w',0);k=go(b,'w');ck('السائق يشوفها','محفظ' in d.inner_text('#v'),d.inner_text('#v')[:700]);d.screenshot(path=S+'2.png',full_page=True);c.screenshot(path=S+'3.png',full_page=True)
    # يغيرها لنقد، وتبقى مثل ما غيرها حتى بعد التحديث
    c.click('[data-a=nc]');c.wait_for_timeout(200);c.click('[data-pv=c]');c.wait_for_timeout(700);c.reload();c.wait_for_timeout(2200);ck('غيرها لنقد وما رجعت',h.db(c,k).get('pv')=='c',h.db(c,k).get('pv'));c.click('[data-a=nc]');c.wait_for_timeout(200);c.click('[data-pv=w]');c.wait_for_timeout(700)
    h.put(c,k,{'status':'done'});c.wait_for_timeout(900);f=h.db(c,k)['fare'];cr=h.db(c,'drivers/'+I('d'))['cr'];c.click('[data-tz="br:fare|"]');c.wait_for_selector('#brpp');c.fill('#brpp','2468');c.click('#brp .main');c.wait_for_timeout(1500);ck('دفعها من التك',h.db(c,k)['paid']=='ok' and h.db(c,'users/'+I('c'))['bal']==9000-f and h.db(c,'drivers/'+I('d'))['cr']==cr+f,(h.db(c,'users/'+I('c'))['bal'],f,toast(c)))
    h.put(c,k,{'status':'closed'});c.wait_for_timeout(500);c.evaluate("document.querySelector('#brg button')?.click();document.querySelector('[data-nav=home]')?.click()");c.wait_for_timeout(600);d.evaluate("document.querySelector('#brg button')?.click()")
    b=bk('c',1);go(b,'c');ck('عرض',wide(c)<=390 and wide(d)<=390);end()
