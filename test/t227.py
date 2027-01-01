from h import *
# الواتساب: تنبيه WhatsApp Business، وكل المفاتيح مطفية = ماكو زر ولا رقم ولا رابط، والتوثيق يمشي بالدعم
S='/tmp/p227_';I=lambda k:'u'+ph[k];DL=[]
tx=lambda g:g.inner_text('#v')
WA="()=>[...document.querySelectorAll('a[href*=\"wa.me\"],a[href^=\"tel:\"]')].map(a=>a.getAttribute('href')).filter(u=>!/wa\\.me\\/\\?text=/.test(u)&&!/tel:(911|104)/.test(u))"
def add(g,**d):g.evaluate("d=>{const b=document.createElement('button');Object.assign(b.dataset,d);document.querySelector('#v').append(b);b.click()}",d);g.wait_for_timeout(500)
with P() as p:
    db=seed(plan=85,wa='');db['config/main'].update(supOff=True,wa='',tel='',verOn=True);db['config/pub']={'wa':''};db['audit/sup']={'v':2,'tel':'07800000000','num':'07800000000','usr':'najaf.taxi','tOn':False,'nOn':False,'uOn':False};db['users/'+I('c')].pop('ver',None)
    h=H(p,db);h.ask=True;bad=[]
    for k in'cd':
        g=h.page(k);g.wait_for_timeout(900)
        def see(n):
            u=g.evaluate(WA);t=g.inner_text('body')
            if u or '07800000000' in t or '٠٧٨٠' in t or 'najaf.taxi' in t:bad.append((k,n,u))
        see('home');g.evaluate("document.querySelector('[data-nav=acc]').click()");g.wait_for_timeout(400);see('acc');L=g.eval_on_selector_all('#v [data-pg]','l=>[...new Set(l.map(x=>x.dataset.pg))]')
        for z in L+['prof','num','fpw','safe','ctips','dtips','notif']:
            add(g,pg=z);see(z);g.evaluate("document.querySelector('[data-nav=acc]')?.click()");g.wait_for_timeout(200)
        add(g,a='support');see('support');ck(k+' الدعم من داخل التطبيق','محادثة مباشرة' in tx(g) and 'مسؤول التطبيق' not in tx(g),tx(g)[:200])
    ck('كل المفاتيح مطفية: ماكو زر ولا رقم ولا رابط',not bad,bad[:6])
    c=h.page('c');c.wait_for_timeout(900);add(c,pg='prof');ck('التوثيق بدون واتساب',c.locator('[data-a=verask]').count()==1 and c.locator('[data-ver]').count()==0,tx(c)[:300]);c.click('[data-a=verask]');c.wait_for_timeout(900);v=h.db(c,'support/'+I('c'));ck('وصل طلب التوثيق','☎️' in v['msgs'][-1]['t'] and v['open'],v)
    a=h.page('a');a.wait_for_timeout(900);add(a,sec='wait');ck('الإدارة تشوف الطلب',a.locator(f'[data-verok="{I("c")}"]').count()==1,tx(a)[:400]);a.click(f'[data-verok="{I("c")}"]');a.wait_for_timeout(1000);ck('توثق',h.db(a,'users/'+I('c')).get('ver')==ph['c'])
    # تنبيه الإدارة
    a.remove_listener if False else None
    add(a,sec='set');a.wait_for_timeout(700);ck('تنبيه يم اليوزر','WhatsApp Business' in tx(a) and 'وما يطلع رقم الواتساب' not in tx(a),tx(a)[:600]);ms=[];a.on('dialog',lambda d:ms.append(d.message));a.click('[data-snw=uOn]');a.wait_for_timeout(300);a.screenshot(path=S+'1.png',full_page=True);a.click('#snf .main');a.wait_for_timeout(1200);ck('التنبيه بالتأكيد',ms and 'WhatsApp Business' in ms[-1] and '@najaf.taxi' in ms[-1],ms);ck('انحفظ',h.db(a,'config/main')['wa']=='najaf.taxi')
    ms.clear();a.click('[data-snw=uOn]');a.wait_for_timeout(200);a.click('#snf .main');a.wait_for_timeout(1000);ck('الإطفاء بدون تنبيه',not ms and h.db(a,'config/main')['wa']=='' and h.db(a,'config/main')['supOff'],ms)
    # الزبونة
    add(c,pg='num');c.wait_for_timeout(500);ck('تنبيه الزبونة','WhatsApp Business' in tx(c) and 'بدون ما' not in tx(c),tx(c)[:700]);c.fill('#wui','@noor.h');c.click('#wuf .main');c.wait_for_timeout(700);mc=[];c.on('dialog',lambda d:mc.append(d.message));c.click('[data-wh=f]');c.wait_for_timeout(700);ck('تأكيد قبل الإظهار',len(mc)==1 and 'رقمج' in mc[0] and h.db(c,'users/'+I('c'))['wh']=='f',mc);c.click('[data-wh=n]');c.wait_for_timeout(600);ck('الإخفاء بدون سؤال',len(mc)==1 and h.db(c,'users/'+I('c'))['wh']=='n');c.screenshot(path=S+'2.png',full_page=True);ck('عرض',wide(a)<=390 and wide(c)<=390)
    for k in'dm':
        g=h.page(k);g.wait_for_timeout(700);add(g,pg='num');g.wait_for_timeout(400);ck(k+' تنبيه','WhatsApp Business' in tx(g) and 'بدون ما' not in tx(g),tx(g)[:500])
end()
