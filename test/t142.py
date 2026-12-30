from h import *
with P() as p:
    db=seed(plan=85,crOn=True,rate={'ref':500,'refN':3,'com':15});db['rv/85']={}
    db['users/u'+ph['m']].update(ref='u'+ph['c'],refS='wait')
    src=open('/home/claude/real/test/t92.py').read().split("    T=lambda")[1].split("\n")[0];N=lambda k:'u'+ph[k];exec('T=lambda'+src,globals())
    for i in range(4):
        t=T(60*(i+1),status='closed',paid='ok');t['cust']='u'+ph['m'];t['com']=15;db['trips/R%d'%i]=t
    h=H(p,db);h.fold=False;a=h.page('a');a.wait_for_timeout(900)
    wait=lambda:a.evaluate("document.body.innerText.includes('للداعي')")
    def go(s):a.evaluate("document.querySelector('[data-sec=\"\"]')?.click()");a.wait_for_timeout(250);a.locator(f'[data-sec={s}]').first.evaluate('e=>e.click()');a.wait_for_timeout(700)
    def inv(k):
        c=h.page(k);c.locator('nav button',has_text='ارب').click();c.wait_for_timeout(500);s=c.inner_text('#v');c.click('[data-nav=acc]');c.click('[data-a=about]');c.wait_for_timeout(300);s+=c.inner_text('#v');c.close();return s
    go('wait');ck('المكافأة تطلع للإدارة',wait());s=inv('c');ck('تطلع للزبون','٥٠٠ تك' in s and '٣ رحلات' in s)
    go('net');a.locator('#refb').scroll_into_view_if_needed();b=a.inner_text('#refb');ck('الحساب','٤٤٥' in b and '٥٥' in b,b);a.screenshot(path='/tmp/r1.png')
    a.click('[data-refn="5"]');a.wait_for_timeout(700);b=a.inner_text('#refb');ck('خمس رحلات','٥ رحلات' in b and 'ربحان' in b and h.db(a,'config/main')['rate']['refN']==5,b);a.locator('#refb').scroll_into_view_if_needed();a.screenshot(path='/tmp/r2.png');go('wait');ck('٤ رحلات ما تكفي',not wait());s=inv('d');ck('السائق يشوف ٥','٥ رحلات' in s)
    go('net');a.fill('[data-rate=refN]','4');a.press('[data-rate=refN]','Tab');a.wait_for_timeout(700);ck('رقم يدوي','٤ رحلات' in a.inner_text('#refb'));go('wait');ck('رجعت',wait())
    go('net');a.click('[data-refsw]');a.wait_for_timeout(700);b=a.inner_text('#refb');ck('مطفية','مخفية' in b and '١ مكافأة' in b,b);a.locator('#refb').scroll_into_view_if_needed();a.screenshot(path='/tmp/r3.png');go('wait');ck('اختفت من الإدارة',not wait())
    for k in 'cd':s=inv(k);ck('اختفت من '+k,'وفوگها' not in s and 'كل شخص تدعوه' not in s and '٥٠٠ تك' not in s)
    go('net');a.click('[data-refsw]');a.wait_for_timeout(900);ck('اشتغلت بنفس الأرقام','٤ رحلات' in a.inner_text('#refb') and h.db(a,'config/main')['rate']['ref']==500);ck('عرض',wide(a)<=390)
    end()
