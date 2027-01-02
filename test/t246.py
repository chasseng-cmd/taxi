from h import *
# الحجز: قائمة السواق بالاسم، معلومات السائق، والرجوع خطوة خطوة بالزر وبرجوع الموبايل
I=lambda k:'u'+ph[k];tx=lambda g:g.inner_text('#v');S='/tmp/p246_'
go=lambda g,**d:(g.evaluate("d=>{document.querySelector('#zz')?.remove();const b=document.createElement('button');b.id='zz';Object.assign(b.dataset,d);document.querySelector('#v').append(b);b.click()}",d),g.wait_for_timeout(700))
bk=lambda g:(g.evaluate("history.back()"),g.wait_for_timeout(500))
with P() as p:
    db=seed(plan=85,crOn=True,cls={I('d'):'v'});db['drivers/'+I('d')].update(cr=50000)
    N0=['حسين الكعبي','علي الشمري','أحمد الجبوري','كرار حيدر','مصطفى المهندس','سجاد عباس','عباس فاضل']
    for i,n in enumerate(N0):db[f'dir/z{i}']={'name':n,'car':['كيا سورينتو بيضاء','كورولا صفراء'][i%2],'fem':False,'photo':'','rat':[5,4.8,0][i%3],'n':[3,12,0][i%3],'at':TS(now())}
    db['dir/zf']={'name':'أم زهراء','car':'ألنترا','fem':True,'photo':'','rat':0,'n':0,'at':TS(now())}
    h=H(p,db);c=h.page('m');d=h.page('d');c.wait_for_timeout(1500);d.wait_for_timeout(800)
    ck('السائق مو بالقائمة إلا إذا شغلها',h.db(d,'dir/'+I('d')) is None and 'استقبال الحجز المسبق' in tx(d));d.click('[data-bk="dir|"]');d.wait_for_timeout(600)
    c.click('[data-svc=b]');c.wait_for_timeout(500);c.select_option('[data-s=to]','المشخاب');c.wait_for_timeout(500)
    t=c.evaluate("()=>{const d=new Date(Date.now()+6*36e5),p=n=>String(n).padStart(2,'0');return `${d.getFullYear()}-${p(d.getMonth()+1)}-${p(d.getDate())}T${p(d.getHours())}:${p(d.getMinutes())}`}")
    c.fill('[data-px=at]',t);c.press('[data-px=at]','Tab');c.fill('[data-px=wph]','07801112233');c.press('[data-px=wph]','Tab');c.fill('#note','يم الجامع')
    c.fill('[data-px=who]','أمي');c.locator('.bks').scroll_into_view_if_needed();c.wait_for_timeout(200);y=c.evaluate('scrollY');c.screenshot(path=S+'1.png');ck('أول شي أي سائق متاح','أي سائق متاح' in c.inner_text('.bks'))
    y=c.evaluate("()=>{const y=scrollY;document.querySelector('.bks').click();return y}");c.wait_for_selector('[data-bkv]');c.wait_for_timeout(300);c.screenshot(path=S+'2.png');ck('كل السواق بالاسم',c.locator('[data-bkv]').count()==8 and c.locator('.bkl button').first.get_attribute('data-bkd')=='',tx(c));ck('ماكو سائقات للزبون الرجل','زهراء' not in tx(c))
    c.fill('#bkq','احمد');c.wait_for_timeout(300);ck('بحث بالاسم بدون همزة',c.locator('[data-bkv]:visible').count()==1 and 'أحمد الجبوري' in tx(c));c.screenshot(path=S+'3.png');c.fill('#bkq','زززز');c.wait_for_timeout(200);ck('ماكو بهذا الاسم',c.locator('#bkn').is_visible());c.fill('#bkq','');c.wait_for_timeout(200)
    c.click(f'[data-bkv={I("d")}]');c.wait_for_timeout(500);X=tx(c);c.screenshot(path=S+'4.png');q=c.locator('.bkgo').bounding_box();ck('زر الاختيار مبين بدون نزول',q['y']+q['height']<=745,q);ck('معلومات السائق',all(q in X for q in('أبو علي','كورولا صفراء','مميز')),X);ck('بدون رقم سيارة ولا موبايل ولا عنوان','١١١٢٢' not in X and '0770' not in X and '٠٧٧' not in X and 'حي الأمير' not in X,X)
    # الرجوع
    c.click('#v [data-a=back]');c.wait_for_timeout(500);ck('رجوع: للقائمة',c.locator('.bkl').count()==1);c.click('#v [data-a=back]');c.wait_for_timeout(900);V=lambda:[c.input_value(q) for q in('[data-px=at]','[data-px=who]','[data-px=wph]','#note')];ck('رجوع: لصفحة الحجز واللي كتبه باقي',V()==[t,'أمي','07801112233','يم الجامع'],V());ck('ونفس المكان بالصفحة',abs(c.evaluate('scrollY')-y)<60,(y,c.evaluate('scrollY')))
    c.click('.bks');c.wait_for_timeout(500);c.click(f'[data-bkv={I("d")}]');c.wait_for_timeout(500);bk(c);ck('رجوع الموبايل: للقائمة',c.locator('.bkl').count()==1,tx(c)[:100]);bk(c);ck('رجوع الموبايل: للحجز',c.locator('.bks').count()==1 and V()[1]=='أمي');bk(c);ck('رجوع الموبايل: للرئيسية',c.locator('.bks').count()==0 and c.locator('[data-svc=t]').get_attribute('aria-pressed')=='true');u=c.url
    ck('بالرئيسية ماكو خطوة معلگة',not c.evaluate('history.state?.hb'),c.evaluate('history.state'))
    # يختار
    c.click('[data-svc=b]');c.wait_for_timeout(500);ck('اللي كتبه بعده',V()[1]=='أمي',V());c.click('.bks');c.wait_for_timeout(500);c.click(f'[data-bkv={I("d")}]');c.wait_for_timeout(400);c.click('.main[data-bkd]');c.wait_for_timeout(900);ck('رجع للحجز والاسم مختار','أبو علي' in c.inner_text('.bks') and V()[1]=='أمي');c.screenshot(path=S+'5.png')
    c.click('[data-a=book]');c.wait_for_timeout(900);B=[v for k,v in h.db(c).items() if k.startswith('bk/')];ck('الحجز باسمه',len(B)==1 and B[0]['drv']==I('d') and B[0]['dn']=='أبو علي',(B,toast(c)))
    # باقي الصفحات: خطوة خطوة
    for g,nm in((c,'زبون'),(d,'سائق')):
        go(g,nav='home');go(g,pg='acc');go(g,pg='wal');a1=tx(g)[:60];go(g,pg='mov');bk(g);ck(nm+': من الحركات للمحفظة',tx(g)[:60]==a1,tx(g)[:60]);bk(g);ck(nm+': للحساب','حسابي' in g.inner_text('#hb')+tx(g)[:60]);bk(g);ck(nm+': للرئيسية',g.locator('#tjbt').is_visible());
        g.click('#tjbt');g.wait_for_selector('#tj');g.wait_for_timeout(1500);g.mouse.click(250,300);g.wait_for_timeout(1000);ck(nm+' تجوال: أكو أجرة',g.locator('.tjf').count()==1);bk(g);ck(nm+' تجوال: خطوة بس',g.locator('#tj').count()==1 and g.locator('.tjf').count()==0);bk(g);ck(nm+' تجوال: طلع',g.locator('#tj').count()==0 and g.locator('#tjbt').is_visible())
    c.click('[data-qk=to]') if c.locator('[data-qk=to]').count() else None;c.wait_for_timeout(500);ck('البحث ينفتح',c.locator('#sr').count()==1);bk(c);ck('والرجوع يسده بس',c.locator('#sr').count()==0 and c.locator('#tjbt').is_visible())
    a=h.page('a');a.wait_for_timeout(1500);go(a,sec='set') ;go(a,sec='hlp');bk(a);ck('الإدارة: خطوة',a.locator('#sec-set').count()==1,tx(a)[:80]);bk(a);ck('الإدارة: للوحة',a.locator('#sec-set').count()==0 and 'يحتاجك هسه' in tx(a));end()
