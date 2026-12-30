from h import *
import h as Q, urllib.parse as U
# الدعوة والمشاركة: واتساب بنص جاهز، نسخ، وتطبيق ثاني. ومكافأة الدعوة من تنطفي تختفي من الكل
S='/tmp/p197_'
I=lambda k:'u'+ph[k]
CO={I('c'):'mrktz',I('d'):'bcdfg',I('m'):'hjkmn'}
def api(q):
    if q.method=='GET' and 'c=' in q.url:return {'u':{v:k for k,v in CO.items()}.get(q.url.split('c=')[1],'')}
    if q.method=='GET':return {'on':1,'k':'BPcMbnWQL5GOYX_5LKZXT6sLmHiMsJSiEvIFvfcDvX7IZ9qqtq68onpTPEYmyxSQNiH7UD_98AUcQ12kBoxz_0s'}
    b=json.loads(q.post_data);who=q.headers['authorization'][7:]
    return {'c':CO.get(who,'')} if b['a']=='code' else {'l':[]} if b['a'] in('inbox','can') else {'n':0}
Q.PUSH=api
SH="navigator.share=async d=>{window.__sh=d};navigator.clipboard.writeText=async t=>{window.__cp=t};"
wa=lambda g:U.unquote(g.get_attribute('#shs [data-shw]','href').split('text=')[1])
BON=('٥٠٠ تك','وفوگها','كل شخص تدعوه','تأكيد الإدارة')
def tree(g):
    g.click('[data-nav=acc]');g.wait_for_timeout(300);g.locator('#v [data-pg=tree]').first.click();g.wait_for_timeout(900)
with P() as p:
    db=seed(plan=85,crOn=True,cards=True,net={'on':True,'p':[5,4,3,2,1]},soc={'fb':'https://facebook.com/x'});db['config/main']['verOn']=False;db['config/main'].setdefault('rate',{})
    db['config/main']['rate']['ref']=500
    h=H(p,db);h.x.add_init_script(SH)
    for k,code in(('c','mrktz'),('d','bcdfg'),('m','hjkmn')):
        g=h.page(k);g.wait_for_timeout(1500);g.locator('nav button',has_text='ارب').click();g.wait_for_timeout(500);s=g.inner_text('#v');ck(k+' المكافأة شغالة: تطلع','وفوگها' in s,s[-300:]);tree(g)
        g.locator('#v [data-a=invite]').first.click();g.wait_for_selector('#shs');g.wait_for_timeout(300);t=wa(g)
        ck(k+' الواتساب بيه النص كامل',t.startswith('✨ وصلتك دعوة') and t.endswith('https://banat-taxi.pages.dev/i/'+code) and 'رمز الدعوة: '+code in t and ph[k] not in t,t)
        ck(k+' يفتح الواتساب',g.get_attribute('#shs [data-shw]','href').startswith('https://wa.me/?text=%') and g.get_attribute('#shs [data-shw]','target')=='_blank')
        ck(k+' العرض',wide(g)<=390 and g.evaluate("document.querySelector('#shs>div').getBoundingClientRect().bottom<=innerHeight+1"));g.screenshot(path=S+k+'.png')
        g.click('#shs [data-a=shot]');g.wait_for_timeout(300);q=g.evaluate('window.__sh');ck(k+' تطبيق ثاني: النص والرابط',q.get('url')=='https://banat-taxi.pages.dev/i/'+code and code in q['text'] and 'https://banat' not in q['text'],q);ck(k+' انسدت',g.locator('#shs').count()==0)
        g.locator('#v [data-a=invite]').first.click();g.wait_for_selector('#shs');g.click('#shs [data-a=shcp]');g.wait_for_timeout(300);ck(k+' النسخ',g.evaluate('window.__cp')==t and 'تم نسخ الرسالة' in toast(g))
        g.locator('#v [data-a=invite]').first.click();g.wait_for_selector('#shs');g.keyboard.press('Escape');ck(k+' Esc',g.locator('#shs').count()==0)
        g.locator('#v [data-a=invite]').first.click();g.wait_for_selector('#shs');g.mouse.click(190,20);g.wait_for_timeout(200);ck(k+' الضغط برة',g.locator('#shs').count()==0)
        g.locator('#v [data-a=invite]').first.click();g.wait_for_selector('#shs')
        with h.x.expect_page() as np:g.click('#shs [data-shw]')
        np.value.close();g.wait_for_timeout(600);ck(k+' بعد الواتساب تنسد',g.locator('#shs').count()==0)
        # بدون قائمة مشاركة
        if k=='c':
            g.evaluate("Object.defineProperty(navigator,'share',{value:undefined,configurable:true})");g.locator('#v [data-a=invite]').first.click();g.wait_for_selector('#shs');ck('بدون قائمة: ماكو زر زايد',g.locator('#shs [data-a=shot]').count()==0 and g.locator('#shs [data-shw]').count()==1);g.click('#shs [data-a=shx]')
            # الطوارئ
            g.evaluate("document.querySelector('[data-nav=home]')?.click()");g.wait_for_timeout(500)
            if g.locator('[data-a=sos]').count():
                g.evaluate("document.querySelector('[data-a=sos]').click()");g.wait_for_timeout(500);g.wait_for_timeout(5200);g.click('[data-a=sosfam]');g.wait_for_selector('#shs');t=wa(g);ck('الطوارئ: النص والمكان','نور' in t and 'maps.google.com/?q=32.0' in t,t);ck('الطوارئ: SMS',g.get_attribute('#shs a[href^=sms]','href').startswith('sms:'));g.screenshot(path=S+'sos.png');g.click('#shs [data-a=shx]')
            else:ck('زر الطوارئ موجود',False)
        g.close()
    # تنطفي من زر الإدارة
    a=h.page('a');a.wait_for_timeout(2500);a.evaluate("(()=>{const b=document.createElement('button');b.dataset.refsw=1;document.body.append(b);b.click();b.remove()})()");a.wait_for_timeout(1200);D=h.db(a);ck('انطفت',D['config/main']['rate']['ref']==0,D['config/main']['rate'])
    for k in 'cdm':
        g=h.page(k);g.wait_for_timeout(1500);bad=[]
        pages=['home','acc'];tx=g.inner_text('#v')
        g.click('[data-nav=acc]');g.wait_for_timeout(300);tx+=g.inner_text('#v');n=g.evaluate("[...new Set([...document.querySelectorAll('#v [data-pg]')].map(e=>e.dataset.pg))]")
        for q in n:
            g.click('[data-nav=acc]');g.wait_for_timeout(200);g.evaluate("q=>document.querySelector(`#v [data-pg=\"${q}\"]`)?.click()",q);g.wait_for_timeout(350);tx+='\n#'+q+'\n'+g.evaluate("document.querySelector('#v').textContent")
        g.click('[data-nav=acc]');g.wait_for_timeout(200);g.locator('.mrow b',has_text='تعليمات').click();g.wait_for_timeout(300);tx+=g.evaluate("document.querySelector('#v').textContent")
        bad=[b for b in BON[:3] if b in tx];ck(k+' ما بقى أثر للمكافأة',not bad,[(b,tx[max(0,tx.index(b)-80):tx.index(b)+80]) for b in bad]);print(k,n)
        if k=='c':g.locator('nav button',has_text='ارب').click();g.wait_for_timeout(500);g.screenshot(path=S+'off.png',full_page=True)
        g.close()
    end()
