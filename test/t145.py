from h import *
import h as Q
CO={'u'+ph['c']:'mrktz','u'+ph['d']:'bcdfg','u'+ph['m']:'hjkmn'}
def api(q):
    if q.method=='GET' and 'c=' in q.url:
        c=q.url.split('c=')[1];return {'u':{v:k for k,v in CO.items()}.get(c,'')}
    if q.method=='GET':return {'on':1,'k':'BPcMbnWQL5GOYX_5LKZXT6sLmHiMsJSiEvIFvfcDvX7IZ9qqtq68onpTPEYmyxSQNiH7UD_98AUcQ12kBoxz_0s'}
    b=json.loads(q.post_data);who=q.headers['authorization'][7:]
    return {'c':CO.get(who,'')} if b['a']=='code' else {'l':[]} if b['a'] in('inbox','can') else {'n':0}
Q.PUSH=api
SH="navigator.share=async d=>{window.__sh=d};"
with P() as p:
    db=seed(plan=85,crOn=True,tcOn=True,cards=True);db['config/main']['verOn']=False;h=H(p,db);h.x.add_init_script(SH)
    order=lambda g:g.evaluate("[...document.querySelectorAll('.gh')].map(e=>e.textContent)")
    rows=lambda g:g.evaluate("[...document.querySelectorAll('.mg:last-of-type .mrow b')].map(e=>e.textContent)")
    R={}
    for k in 'cd':
        g=h.page(k);g.wait_for_timeout(500);g.click('[data-nav=acc]');g.wait_for_timeout(300);R[k]=order(g);l=g.evaluate("[...document.querySelectorAll('.mrow b')].map(e=>e.textContent)");ck(k+' باركود قبل الخروج',l[-2:]==['باركود التطبيق','تسجيل خروج'],str(l));ck(k+' بدون سهم',g.locator('.mrow[data-pg=apq]>.ic').count()==0 and g.locator('.mrow[data-pg=apq] i svg path').count()>5)
        g.evaluate('scrollTo(0,1e6)');g.wait_for_timeout(200);g.screenshot(path=f'/tmp/v_{k}.png')
        ck(k+' المساعدة',g.locator('.mrow b',has_text='تعليمات').count()==1 and 'المساعدة' in R[k]);g.locator('.mrow b',has_text='تعليمات').click();g.wait_for_timeout(300);ck(k+' التعليمات تنفتح','المحفظة والكارتات' in g.inner_text('#v'));g.close()
    print(R)
    c=h.page('c');c.wait_for_timeout(500);c.click('[data-nav=acc]');c.locator('[data-pg=apq]').click();c.wait_for_selector('.dqr');c.wait_for_timeout(300);ck('الرمز يطلع','mrktz' in c.inner_text('.icc') and c.locator('.box [data-copy]').first.get_attribute('data-copy')=='mrktz');ck('عرض',wide(c)<=390);c.evaluate('scrollTo(0,260)');c.wait_for_timeout(150);c.screenshot(path='/tmp/v_q.png')
    with c.expect_download() as d:c.click('[data-a=apqs]')
    d.value.save_as('/tmp/v_p.png')
    c.locator('nav button',has_text='ارب').click();c.wait_for_timeout(400);c.click('[data-a=invite]');c.wait_for_selector('#shs');s=c.inner_text('#shs .shp');c.click('#shs [data-a=shx]');ck('نص الدعوة','/i/mrktz' in s and 'رمز الدعوة: mrktz' in s and ph['c'] not in s,s)
    def reg(url,name,phn,ref=None,shot=None,via=None):
        x=h.b.new_context(viewport={'width':390,'height':844},device_scale_factor=2);x.route('**/*',Q.serve);g=x.new_page();g.goto('https://app.test/');g.evaluate("d=>{localStorage.db=d}",db_);g.goto('https://app.test/'+url);g.wait_for_selector('#pass');g.locator('button',has_text='إنشاء حساب').click();g.wait_for_timeout(300);g.click('[data-reg=f]');g.wait_for_timeout(300);v=g.input_value('#refp') if g.locator('#refp').count() else None
        g.fill('#name',name);g.fill('#phone',phn);g.fill('#pass','secret1')
        if shot:g.locator('#pass').scroll_into_view_if_needed();g.screenshot(path=shot)
        g.locator('#auth .main').click();g.wait_for_timeout(1500);u=[v2 for k,v2 in json.loads(g.evaluate('localStorage.db')).items() if k.startswith('users/') and v2.get('phone')==phn];return v,(u[0] if u else None),toast(g)
    db_=c.evaluate('localStorage.db')
    v,u,t=reg('?r=mrktz','سارة علي','07701230001',shot='/tmp/v_r.png');ck('رابط الرمز',v=='mrktz' and u and u.get('ref')=='u'+ph['c'],str((v,u,t)))
    v,u,t=reg('?r='+ph['c'],'هدى علي','07701230005');ck('الرابط القديم',u and u.get('ref')==ph['c'],str((u,t)))
    v,u,t=reg('','هدى علي','07701230006',shot='/tmp/v_g.png');ck('العام: ماكو خانة ويسجل',v is None and u and 'ref' not in u,str((u,t)))
    v,u,t=reg('?r=u'+ph['c'],'هدى علي','07701230010');ck('رابط قديم بالحساب',u and u.get('ref')=='u'+ph['c'],str((v,u,t)))
    v,u,t=reg('?r=zzzzz','هدى علي','07701230011');ck('رمز ماله صاحب: يسأل قبل ما يكمل',not u,str((u,t)))
    end()
