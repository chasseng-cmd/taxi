from h import *
# كل واحد يغير اسمه من حسابه (بعد القواعد الجديدة)، والمدير كسائق وكزبون كل واحد وحده، والإدارة TK بس، والاسم القديم يم الجديد بالإدارة
S='/tmp/p226_';I=lambda k:'u'+ph[k];NEW="'180'" in open(RULES).read()
tx=lambda g:g.inner_text('#v')
mode=lambda g,k:(g.click(f'#adb [data-mode={k}]'),g.wait_for_timeout(1800))
go=lambda g,**d:(g.evaluate("d=>{document.querySelector('#zz')?.remove();const b=document.createElement('button');b.id='zz';Object.assign(b.dataset,d);document.querySelector('#v').append(b);b.click()}",d),g.wait_for_timeout(700))
def nme(g):go(g,nav='acc');go(g,pg='prof');g.wait_for_timeout(500);return g.locator('#v button[data-pg=nme]:not(#zz)')
def sv(g,n,k=2):g.fill('#nmei',n);g.evaluate("k=>{const b=document.querySelector('#nmef .main');while(k--)b.click()}",k);g.wait_for_timeout(1500);return toast(g)
with P() as p:
    db=seed(plan=85,tcOn=True,crOn=True,cbOn=True);A=I('a');db['users/'+A].update(role='c',cb=4000);db['drivers/'+A]={**db['drivers/'+I('d')],'name':'TK غسان','phone':ph['a'],'plate':'نجف 55566'}
    for k in'acd':db['support/'+I(k)]={'name':db['users/'+I(k)]['name'],'phone':ph[k],'role':'c','msgs':[{'w':'u','t':'قديمة','k':now()-9e5}],'at':TS(now()-9e5),'open':False,'seen':True}
    db['dc/33334444']={'u':A,'nm':db['users/'+A]['name'].split()[0],'r':'c'};db['dc/33336666']={'u':I('d'),'nm':'أبو علي','r':'d'};db['dir/'+I('d')]={'name':'أبو علي','car':'كورولا صفراء','fem':False,'photo':'','rat':0,'n':0,'at':TS(now())}
    db['trips/old']={'cust':I('c'),'custName':'نور حسين','custPhone':'','status':'done','created':TS(now()-9e7),'fare':3000,'from':{'n':'حي السعد','a':''},'to':{'n':'حي الأمير','a':''},'code':'1111','custG':'f','pay':'c','offer':I('d'),'drv':{'name':'أبو علي'}}
    h=H(p,db);a=h.page('a');a.wait_for_timeout(1200);r=a.locator('.mecard .tkr');ck('الإدارة: TK حمرا وحدها',r.count()==1 and r.inner_text().strip()=='TK' and a.evaluate("()=>getComputedStyle(document.querySelector('.mecard .tkr i')).color==='rgb(211, 18, 46)'"),r.inner_text());a.screenshot(path=S+'1.png')
    go(a,sec='set');ck('ماكو «اسم الإدارة»','اسم الإدارة' not in tx(a) and a.locator('#v [data-pg=nme]:not(#zz)').count()==0,tx(a)[:300])
    # المدير، بكل القواعد
    old=h.db(a,'users/'+A)['name'];mode(a,'d');q=nme(a);ck('المدير كسائق: زر الاسم',q.count()==1);q.click();a.wait_for_timeout(500);ck('عنوانه',a.inner_text('#v h2')=='اسمك كسائق' and a.input_value('#nmei')=='TK غسان');sv(a,'أبو جعفر');D=h.db(a);ck('اسم السائق وحده',D['drivers/'+A]['name']=='أبو جعفر' and D['users/'+A]['name']==old,toast(a))
    mode(a,'c');nme(a).click();a.wait_for_timeout(500);ck('كزبون',a.inner_text('#v h2')=='اسمك كزبون' and a.input_value('#nmei')==old);sv(a,'أبو زينب');D=h.db(a);ck('اسم الزبون وحده',D['users/'+A]['name']=='أبو زينب' and D['drivers/'+A]['name']=='أبو جعفر' and D['support/'+A]['name']=='أبو زينب' and D['dc/33334444']['nm']=='أبو',(toast(a),D['dc/33334444']))
    c=h.page('c');d=h.page('d');c.wait_for_timeout(1500);d.wait_for_timeout(500)
    if not NEW:
        for g,k in((c,'زبونة'),(d,'سائق')):ck(k+': بالقواعد القديمة ماكو زر يفشل',nme(g).count()==0);go(g,pg='nme');ck(k+': والصفحة ما بيها شي',g.locator('#nmef').count()==0)
        end();raise SystemExit
    q=nme(c);ck('الزبونة: زر الاسم',q.count()==1);q.click();c.wait_for_timeout(500);ck('بيها اسمها',c.input_value('#nmei')=='نور حسين');c.screenshot(path=S+'2.png')
    ck('فارغ','اكتب الاسم' in sv(c,'   ',1));
    for n in('TK','tk نور','فريق الدعم','الإدارة'):ck('ما يتشبه بالإدارة: '+n,'يشبه اسم الإدارة' in sv(c,n,1) and h.db(c,'users/'+I('c'))['name']=='نور حسين',toast(c))
    sv(c,'أم  زهراء');U=h.db(c,'users/'+I('c'));ck('انحفظ والقديم بالقائمة',U['name']=='أم زهراء' and U['nml']==['نور حسين'],(U.get('name'),U.get('nml'),toast(c)));ck('بالدعم هم',h.db(c,'support/'+I('c'))['name']=='أم زهراء');go(c,nav='home');ck('يطلع بالراس','أم زهراء' in c.inner_text('#hb'));ck('الرحلة القديمة مثل ما هي',h.db(c,'trips/old')['custName']=='نور حسين')
    nme(d).click();d.wait_for_timeout(500);sv(d,'أبو حسين');D=h.db(d);ck('السائق: السجلين سوية',D['drivers/'+I('d')]['name']=='أبو حسين' and D['drivers/'+I('d')]['nml']==['أبو علي'] and D['users/'+I('d')]['name']=='أبو حسين',(D['drivers/'+I('d')].get('name'),toast(d)));ck('وكارته',D['dc/33336666']['nm']=='أبو حسين',D['dc/33336666']);ck('وقائمة الحجز',D['dir/'+I('d')]['name']=='أبو حسين',D['dir/'+I('d')])
    d.screenshot(path=S+'3.png');nme(d).click();d.wait_for_timeout(500);sv(d,'حسين الطيار')
    # يطلب ويقبل بالاسم الجديد
    go(d,nav='home')
    for _ in range(4):
        if d.locator('[data-a=off]').count():break
        d.locator('[data-a=on]').first.evaluate('e=>e.click()');d.wait_for_timeout(800)
    m=h.page('m');m.wait_for_timeout(1500);m.select_option('[data-s=to]','حي السعد');m.wait_for_timeout(600);m.locator('[data-a=order]').evaluate('e=>e.click()');d.wait_for_selector('[data-a=accept]',timeout=9000);d.click('[data-a=accept]');m.wait_for_timeout(1500);ck('القبول بالاسم الجديد','حسين الطيار' in tx(m),tx(m)[:200])
    # الإدارة تشوف القديم
    a.reload();a.wait_for_timeout(1500);mode(a,'a');go(a,sec='drv');a.wait_for_timeout(800);X=tx(a);ck('الإدارة: القديم يم الجديد','حسين الطيار' in X and 'اسمه القديم: أبو حسين، أبو علي' in X,X[:600]);a.evaluate("document.querySelector('.nmo')?.scrollIntoView({block:'center'})");a.wait_for_timeout(300);a.screenshot(path=S+'4.png')
    go(a,sec='reg');a.wait_for_timeout(900);ck('وبالمسجلين','اسمها القديم: نور حسين' in tx(a),tx(a)[:500]);ck('عرض',wide(a)<=390)
end()
