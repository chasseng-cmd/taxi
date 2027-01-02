from h import *
# الجرس بمكان واحد، معلوماتي صفحة وحدة، حسابات الاستلام بالمحفظة، شريط البحث بعرض الشاشة، والمدن والأحياء والقرى
S='/tmp/p236_';I=lambda k:'u'+ph[k];tx=lambda g:g.inner_text('#v');h2=lambda g:g.locator('#v h2').first.inner_text()
def go(g,d):g.evaluate("d=>{document.activeElement?.blur();document.querySelector('#zz')?.remove();const b=document.createElement('button');b.id='zz';Object.assign(b.dataset,d);document.querySelector('#v').append(b);b.click()}",d);g.wait_for_timeout(600)
def shot(g,n,full=True):g.evaluate("document.querySelector('#zz')?.remove()");g.screenshot(path=S+n+'.png',full_page=full)
with P() as p:
    db=seed(plan=85);db['config/main']['gvs']={g['n']:True for g in json.load(open(APP+'geo.json',encoding='utf8'))};db['users/'+I('c')].update(bal=900,cb=12000)
    db['drivers/'+I('d2')].update(ok=1,fem=True);db['users/'+I('d2')].update(g='f')
    V=lambda u,s,i:{'uid':u,'of':'x','t':'كوب قهوة','shop':'كوفي السلام','cat':'كوفي','code':'12345%d'%i,'pts':100,'status':s,'at':TS(now()-1000*i),'end':now()+8e8}
    db['vouch/v1']=V(I('c'),'new',1);db['vouch/v2']=V(I('c'),'used',2);db['vouch/v3']=V(I('d'),'new',3)
    for i in(1,2):db['trips/q%d'%i]={'status':'closed','created':TS(now()-9e7-i*1000),'fare':3000,'from':{'n':'حي السعد','a':'','at':[32.0,44.33]},'to':{'n':'حي الأمير','a':'','at':[32.008,44.364]},'code':'1111','custG':'m','pay':'c','label':'','kind':'s','msgs':[],'tried':[],'paid':'cash','cust':'yy','custName':'زبون','offer':I('d'),'drv':{'name':'أبو علي','car':'','plate':'','phone':'','fem':False,'photo':''}}
    h=H(p,db);h.nosel=True;h.ask=True;h.keep=True;c=h.page('c');d=h.page('d');m=h.page('m');e=h.page('d2');a=h.page('a');c.wait_for_timeout(1500)
    FULL='match /hm/' in open(os.environ.get('RULES') or APP+'firestore.rules',encoding='utf8').read()
    for g,n in((c,'زبونة'),(d,'سائق'),(m,'زبون'),(e,'سائقة')):ck(n+': ماكو رمز الحساب بالرئيسية','رمز الحساب' not in tx(g) and not any(i in tx(g) for i in(I('c'),I('d'),I('m'),I('d2'))),tx(g)[-200:])
    # ===== الجرس
    for g,n in((c,'الزبونة'),(d,'السائق'),(m,'الزبون'),(e,'السائقة')):
        g.click('[data-nav=acc]');g.wait_for_timeout(500);ck(n+': جرس واحد وماكو زر ثاني',g.locator('[data-pg=notif]').count()==1 and g.locator('[data-pg=ntf]').count()==0 and 'الإشعارات' not in tx(g),tx(g)[:500]);shot(g,'hub_'+n[2:5]);g.click('[data-pg=notif]');g.wait_for_timeout(400);ck(n+': الجرس يفتح الإشعارات',h2(g)=='الإشعارات',tx(g)[:300]);shot(g,'ntf')
    ck('الإدارة: جرس واحد',a.locator('[data-sec=all]').count()==1 and a.locator('[data-pg=ntf]').count()==0,tx(a)[:300]);a.click('.hbl');a.wait_for_timeout(500);ck('جرس الإدارة يفتح',h2(a)=='الإشعارات',tx(a));shot(a,'abell')
    # ===== المكرر: المكافآت ورحلاتي بالشريط، وكلمة المرور بآخر حسابي، والدعوة تبقى. للزبون والسائق، رجال ونساء
    for g,n in((c,'زبونة'),(m,'زبون'),(d,'سائق'),(e,'سائقة')):
        g.click('[data-nav=acc]');g.wait_for_timeout(500);v=g.locator('#v');ck(n+': ماكو مكرر بحسابي',v.locator('[data-pg=rew],[data-pg=past],[data-pg=mas],[data-pg=car],[data-pg=docs]').count()==0 and v.locator('[data-pg=pw]').count()==1 and v.locator('[data-pg=notif]').count()==1,tx(g)[:700]);ck(n+': كلمة المرور بآخر حسابي','تغيير كلمة المرور' in tx(g)[-110:],tx(g)[-120:]);ck(n+': الدعوة باقية',v.locator('[data-pg=ad],[data-a=invite]').count()>=2,tx(g)[:400]);ck(n+': بالشريط',g.locator('#nav [data-nav=past]').count()==1 and g.locator('#nav [data-nav=rew]').count()==1);ck(n+' عرض حسابي',wide(g)<=390)
        g.click('#nav [data-nav=rew]');g.wait_for_timeout(700);ck(n+': ماكو رموزي، والكل باقي','رموزي' not in tx(g) and g.locator('[data-rc=""]').count()==1 and ('راوي هذا الرمز' in tx(g))==(n in('زبونة','سائق')),tx(g)[:500])
    c.click('#nav [data-nav=rew]');c.wait_for_timeout(300);ck('الرمز فوگ القائمة، والمستعمل ما يطلع',tx(c).index('راوي هذا الرمز')<tx(c).index('الكل') and 'مستعمل' not in tx(c) and c.locator('.vcode').count()==1,tx(c)[:400]);shot(c,'rew');shot(d,'rew_d')
    ck('شريط السائق بيه عدد الأجور اللي ما تأكدت',d.inner_text('#nav [data-nav=past] em')=='٢' if d.locator('#nav [data-nav=past] em').count() else False,d.inner_text('#nav'));d.click('#nav [data-nav=past]');d.wait_for_timeout(500);ck('وتفاصيلها بصفحة رحلاتي','ما تأكدت' in tx(d),tx(d)[:300]);shot(d,'past_d')
    # ===== معلوماتي
    for g,n in((c,'c'),(d,'d')):
        g.click('[data-nav=acc]');g.wait_for_timeout(400);v=tx(g);ck(n+' حسابي: سطر واحد لمعلوماتي','صورتي وسيارتي' not in v and 'مستنداتي' not in v and 'حسابات الاستلام' not in v and g.locator('.mrow[data-pg=prof],[data-pg=prof]').count()==2,v[:900])
        g.locator('[data-pg=prof]').last.click();g.wait_for_timeout(900);v=tx(g);ck(n+' معلوماتي: المعلومات','المعلومات' in v and g.locator('#hma').count()==(1 if FULL or n=='d' else 0) and g.locator('#hmg').count()==(1 if FULL else 0) and 'حسابات الاستلام' not in v,v[:600]);ck(n+' الصور للسائق بس',(g.locator('#mycarpic').count(),g.locator('[data-doc]').count())==((1,2) if n=='d' else (0,0)),v[:600])
        if FULL:
            g.fill('#hma','حي الأمير قرب الجامع');g.select_option('#hmg','بابل');shot(g,'prof_'+n);g.click('#hmf .main');g.wait_for_timeout(900);q=h.db(g,'hm/'+I(n));ck(n+' انحفظ',q['g']=='بابل' and q['a']==('' if n=='d' else 'حي الأمير قرب الجامع') and (n=='c' or h.db(g,'drivers/'+I('d'))['addr']=='حي الأمير قرب الجامع'),(q,toast(g)));g.reload();g.wait_for_timeout(1600);go(g,{'pg':'prof'});g.wait_for_timeout(700);ck(n+' يبقى بعد الفتح',g.input_value('#hma')=='حي الأمير قرب الجامع' and g.input_value('#hmg')=='بابل',(g.input_value('#hma'),g.input_value('#hmg')))
        ck(n+' عرض',wide(g)<=390)
    if FULL:go(a,{'sec':'balc'});a.wait_for_timeout(700);a.click(f'[data-bmv="{I("c")}|c"]');a.wait_for_timeout(1500);ck('الإدارة تشوف السكن','السكن: بابل، حي الأمير' in tx(a),tx(a)[:400]);ck('السائق ما عنده منه شي','حي الأمير قرب' not in json.dumps([v for k,v in h.db(d).items() if k.startswith(('trips/','dir'))],ensure_ascii=False,default=str))
    for g,n in((c,'c'),(d,'d')):
        go(g,{'pg':'wal'});ck(n+' حسابات الاستلام بالمحفظة يم السحب',g.locator('.sqg [data-pg=mas]').count()==1 and g.locator('.sqg [data-pg=wd]').count()==1,tx(g)[:500]);shot(g,'wal_'+n);g.click('.sqg [data-pg=mas]');g.wait_for_timeout(300);ck(n+' ينفتح',h2(g)=='حسابات الاستلام' and g.locator('#walf').count()==1);ck(n+' عرض المحفظة',wide(g)<=390)
    # ===== شريط البحث
    go(m,{'nav':'home'});m.click('[data-qk=to]');m.wait_for_selector('#pq');m.wait_for_timeout(500);b=m.locator('#pq').bounding_box();r=m.locator('.qft .ghost').bounding_box();ck('الشريط بعرض الشاشة وطويل',b['width']>=360 and b['height']>=60 and r['y']+r['height']<=b['y']+1,(b,r));ck('العنوان فوگه',m.inner_text('.qft label')=='وين تروح؟');m.fill('#pq','حي السعد');m.wait_for_timeout(600);shot(m,'qf',False)
    f=m.evaluate("parseFloat(getComputedStyle(document.querySelector('#pq')).fontSize)");ck('الخط كبير',f>=20,f)
    # ===== المحافظات
    GE=json.load(open(APP+'geo.json',encoding='utf8'))
    for g in GE:
        m.fill('#pq','');m.select_option('#sr [data-gv]',g['n']);m.wait_for_function("n=>document.querySelector('#qr h3')?.textContent.includes(n)",arg=g['n'],timeout=8000);m.wait_for_timeout(500);L=json.load(open(APP+'geo/'+g['k'].lower()+'.json',encoding='utf8')) if os.path.exists(APP+'geo/'+g['k'].lower()+'.json') else None
        n=m.locator('#qr .gar button').count();ck(g['n']+': المدن تطلع',n>=len(g['t'])>0,(n,len(g['t'])));ck(g['n']+': أحياء أو قرى',m.locator('[data-gam]').count()>=1,m.inner_text('#qr')[-300:])
    m.select_option('#sr [data-gv]','بابل');m.wait_for_timeout(700);shot(m,'bab',False)
    for k in('h','v'):
        q=m.locator(f'[data-gam={k}]')
        if q.count():n0=m.locator('#qr .gar button').count();q.first.click();m.wait_for_timeout(500);ck('تنفتح '+k,m.locator('#qr .gar button').count()>n0,n0)
    shot(m,'bab2',False);ck('عرض القائمة',wide(m)<=390)
    end()
