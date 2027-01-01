from h import *
# رقم المحفظة ٨ أرقام، عداد البحث، التقييم المنفصل، سجل شحن المساعد، ومكان السائق
S='/tmp/p196_';OLD='863' in RULES
I=lambda k:'u'+ph[k]
def base():
    db=seed(plan=85,cards=True,tcOn=True,wa='07800000000',pays=[{'n':'زين كاش','a':'07800000000'}]);db['users/'+I('c')].update(cb=20000);db['users/'+I('m')].update(cb=1000)
    for k in('c','m','d'):db['upin/'+I(k)]={'c':'5678','n':0,'g':'','by':'','at':TS(1),'tr':''}
    db['dc/4827']={'u':I('m'),'nm':'مهند','r':'c'};db['dc/11112222']={'u':I('g'),'nm':'أبو','r':'c'};db['users/'+I('m')]['wn']='4827'
    return db
def tr(o,**x):return {'cust':I('c'),'custName':'نور حسين','custG':'f','from':{'n':'حي الأمير','at':[32.03,44.36]},'to':{'n':'حي السعد','at':[32.01,44.35]},'note':'','fare':4000,'label':'','pay':'c','paid':'cash','want':'','kind':'s','status':'closed','offer':o,'tried':[],'code':'1234','msgs':[],'drv':{'name':'أبو علي','phone':ph['d'],'plate':'نجف ١','car':'كورولا','fem':False,'payTo':'','photo':'','rat':5,'n':999},'dloc':None,'rate':0,'created':TS(now()-36e5),'com':15,'comp':True,**x}
def wal(g):
    g.evaluate("document.querySelector('[data-nav=acc]').click()");g.wait_for_timeout(300);g.locator('#v [data-pg=wal]').first.click();g.wait_for_timeout(900)
def sndw(g):
    g.evaluate("document.querySelector('[data-nav=acc]').click()");g.wait_for_timeout(300);g.click('.wlc');g.wait_for_timeout(700);g.click('#v [data-pg=snd]');g.wait_for_timeout(300);g.click('[data-tz="br:num|"]');g.wait_for_timeout(600)
with P() as p:
    db=base();h=H(p,db);m=h.page('m');wal(m);m.wait_for_timeout(700);D=h.db(m);mine=[k for k,v in D.items() if k.startswith('dc/') and v['u']==I('m')];ck('رقم جديد ٨ أرقام والقديم راح',len(mine)==1 and len(mine[0])==11,mine);ck('الرصيد ما تغير',D['users/'+I('m')]['cb']==1000)
    new=mine[0][3:] if mine else '';m.evaluate("document.querySelector('[data-nav=acc]').click()");m.wait_for_timeout(300);m.evaluate("goPg&&0" if 0 else "1")
    c=h.page('c');sndw(c);c.fill('#brcn',new);c.click('#brc .main');c.wait_for_timeout(1200);t=c.inner_text('#v');ck('لگى صاحب الرقم الجديد','مهند' in t,t[:200]);c.screenshot(path=S+'1.png');q=h.db(c,'dq/'+I('c'))
    ck('العداد انحسب' if not OLD else 'القواعد القديمة: بدون عداد',(q or {}).get('n')==1 if not OLD else q is None,q)
    c.fill('#brsv','2000');c.click('#brs .main');c.wait_for_timeout(500);c.fill('#brpp','5678');c.locator('#brp .main').click();c.wait_for_timeout(1500);D=h.db(c);v=[x for k,x in D.items() if k.startswith('mv/')];ck('التحويل تم',len(v)==1 and D['users/'+I('m')]['cb']==3000,(len(v),D['users/'+I('m')]['cb'],c.inner_text('#v')[:300]));ck('اسم المحوّل',v and v[0]['frn']=='نور',v)
    sndw(c);c.fill('#brcn','4827');c.click('#brc .main');c.wait_for_timeout(900);ck('رقم قديم: رسالة واضحة','رقم قديم' in toast(c),toast(c));c.screenshot(path=S+'2.png')
    if not OLD:
        dd=int(time.time()//86400);h.put(c,'dq/'+I('c'),{'i':'1','n':60,'d':dd});c.fill('#brcn','11112222');c.click('#brc .main');c.wait_for_timeout(1200);ck('حد اليوم','هواي اليوم' in toast(c),toast(c))
    h.b.close()
    # التقييم
    db=base();db['trips/o1']=tr(I('d'),rate=4);db['trips/o2']=tr(I('d'),rate=5);db['trips/o3']=tr(I('d2'),rate=2);db['trips/n1']=tr(I('d'),status='done',comp=False);db['dir/'+I('d')]={'name':'أبو علي','car':'كورولا صفراء','fem':False,'photo':'','rat':5,'n':999,'at':TS(1)}
    h=H(p,db);a=h.page('a');a.wait_for_timeout(2500);D=h.db(a)
    if OLD:ck('القواعد القديمة: ما ينكتب حساب',not any(k.startswith('rt/') for k in D))
    else:ck('حساب التقييم من الرحلات',D.get('rt/'+I('d'),{}).get('s')==9 and D['rt/'+I('d')]['n']==2 and D['rt/'+I('d2')]=={'s':2,'n':1,'lt':''},{k:v for k,v in D.items() if k.startswith('rt/')});ck('الدليل تصلح',D['dir/'+I('d')]['rat']==4.5 and D['dir/'+I('d')]['n']==2,D['dir/'+I('d')])
    c=h.page('c');c.wait_for_timeout(1200);c.locator('[data-star="3"]').click();c.wait_for_timeout(900);D=h.db(c);ck('النجوم انكتبت',D['trips/n1']['rate']==3)
    if not OLD:
        ck('وانحسبت',D['rt/'+I('d')]['s']==12 and D['rt/'+I('d')]['n']==3,D['rt/'+I('d')]);c.locator('[data-star="5"]').click();c.wait_for_timeout(900);D=h.db(c);ck('غيرها: العدد نفسه',D['rt/'+I('d')]['s']==14 and D['rt/'+I('d')]['n']==3 and D['trips/n1']['rate']==5,D['rt/'+I('d')])
    c.screenshot(path=S+'3.png');c.locator('[data-a=close]').first.click();c.wait_for_timeout(700);ck('تنغلق الرحلة',h.db(c,'trips/n1')['status']=='closed')
    d=h.page('d');d.wait_for_timeout(1500);d.evaluate("document.querySelector('[data-nav=acc]').click()");d.wait_for_timeout(500);t=d.inner_text('#v');ck('السائق يشوف تقييمه',('٤٫٧' if not OLD else '٤٫٠') in t,t[:200])
    if not OLD:d.wait_for_timeout(800);ck('الدليل يتبع الحساب',h.db(d,'dir/'+I('d'))['n']==3 and h.db(d,'dir/'+I('d'))['rat']==4.7,h.db(d,'dir/'+I('d')))
    h.b.close()
    # الزبون يشوف تقييم الحساب مو اللي كاتبه السائق
    db=base();db['trips/n1']=tr(I('d'),status='acc',comp=False);db['rt/'+I('d')]={'s':8,'n':2,'lt':''};h=H(p,db);c=h.page('c');c.wait_for_timeout(1500);t=c.inner_text('#v');ck('تقييم حقيقي للزبونة',('(٢ تقييم)' in t) if not OLD else '٩٩٩' in t,t[:300]);h.b.close()
    # المساعد يشحن: ينكتب السطر
    db=base();db['helpers/'+I('g')]={'name':'أبو','p':{'top':True,'sup':True,'drv':True}};db['support/'+I('c')]={'name':'نور حسين','phone':ph['c'],'role':'c','msgs':[{'w':'u','t':'🔋 تعبئة رصيد 5000 دينار بطريقة «زين كاش».','k':now()}],'at':TS(now()),'open':True,'seen':True}
    db['support/'+I('d')]={'name':'أبو علي','phone':ph['d'],'role':'d','msgs':[{'w':'u','t':'🔋 تعبئة رصيد 6000 دينار بطريقة «زين كاش».','k':now()}],'at':TS(now()),'open':True,'seen':True};db['drivers/'+I('d')]['ln']=2000
    h=H(p,db);g=h.page('g');g.wait_for_timeout(1200);g.locator('#v [data-sec=crq]').first.evaluate('x=>x.click()');g.wait_for_timeout(900)
    for k in('c','d'):g.locator(f'[data-crok="{I(k)}"]').first.evaluate('x=>x.click()');g.wait_for_timeout(1500)
    D=h.db(g);L=[v for k,v in D.items() if k.startswith('ledger/')];ck('المساعد شحن',D['users/'+I('c')]['cb']==25000 and D['drivers/'+I('d')]['cr']==24000 and D['drivers/'+I('d')]['ln']==0,(D['users/'+I('c')]['cb'],D['drivers/'+I('d')].get('cr'),toast(g)));ck('سطرين بالسجل',len(L)==2,L)
    if not OLD:ck('السطر مربوط',D['users/'+I('c')].get('tl') and D['drivers/'+I('d')].get('tl'))
    h.b.close()
    # زبون رقمه مو موثق: ما يشوف السيارات، وما يطلع خطأ
    db=base();db['users/'+I('m')]['ver']='';db['live/'+I('d')]={'fem':False,'card':True,'lat':32.03,'lng':44.36,'at':TS(now())};h=H(p,db);m=h.page('m');m.wait_for_timeout(2500);ck('غير الموثق بدون أخطاء',not [x for x in er if 'permission' in x.lower()],er);h.b.close()
end()
