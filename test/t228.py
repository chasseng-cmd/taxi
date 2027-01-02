from h import *
import base64,io
from PIL import Image,ImageDraw
# الصورة الشخصية: زبونة، زبون، سائق بموافقة، سائقة، مدير. إضافة وتغيير وإزالة
S='/tmp/p228_';I=lambda k:'u'+ph[k]
def pic(n,c):
    i=Image.new('RGB',(900,1200),c);d=ImageDraw.Draw(i);d.ellipse((250,250,650,700),fill='#f2c9a5');d.pieslice((150,720,750,1400),180,360,fill='#335577');i.save(n);return n
A1,A2=pic('/tmp/av1.jpg','#8fc1a9'),pic('/tmp/av2.png','#d9a441');open('/tmp/av3.txt','w').write('مو صورة')
tx=lambda g:g.inner_text('#v')
def go(g,z):g.evaluate("z=>{document.querySelector('#zz')?.remove();const b=document.createElement('button');b.id='zz';b.dataset.pg=z;document.querySelector('#v').append(b);b.click()}",z);g.wait_for_timeout(500)
acc=lambda g:(g.evaluate("document.querySelector('[data-nav=acc]').click()"),g.wait_for_timeout(500))
mode=lambda g,k:(g.evaluate("k=>{const b=document.createElement('button');b.dataset.mode=k;document.querySelector('#v').append(b);b.click()}",k),g.wait_for_timeout(1800))
with P() as p:
    db=seed(plan=85);db['drivers/'+I('d')]['photo']='';h=H(p,db)
    for k,nm in(('c','زبونة'),('m','زبون')):
        g=h.page(k);g.wait_for_timeout(1200);acc(g);ck(nm+': بالبداية العادية',g.locator('.avb .noph').count()==1 and g.locator('.avb').count()==1);g.click('.avb');g.wait_for_timeout(500);ck(nm+': الصفحة','الصورة الشخصية' in tx(g) and ('إنتي' if k=='c' else 'إنت ') in tx(g) and g.locator('[data-a=avadel]').count()==0,tx(g)[:300]);g.screenshot(path=S+k+'0.png')
        g.set_input_files('#avaf','/tmp/av3.txt');g.wait_for_timeout(700);ck(nm+': ملف مو صورة ينرفض',h.db(g,'pp/'+I(k)) is None and 'ما انفتحت' in toast(g),toast(g))
        g.set_input_files('#avaf',A1);g.wait_for_timeout(1500);v=h.db(g,'pp/'+I(k));ck(nm+': انحفظت صغيرة',v and v['p'].startswith('data:image/jpeg;base64,') and len(v['p'])<60000 and set(v)=={'p','at'},v and len(v['p']));ck(nm+': ما دخلت بسجل الحساب','photo' not in h.db(g,'users/'+I(k)) and 'p' not in h.db(g,'users/'+I(k)));g.screenshot(path=S+k+'1.png')
        acc(g);ck(nm+': تطلع بحسابي',g.locator('.avb img.face').get_attribute('src')==v['p']);g.screenshot(path=S+k+'2.png');g.set_input_files('#avaf',A2) if g.locator('#avaf').count() else (g.click('.avb'),g.wait_for_timeout(400),g.set_input_files('#avaf',A2));g.wait_for_timeout(1300);v2=h.db(g,'pp/'+I(k));ck(nm+': تتغير',v2['p']!=v['p']);g.reload();g.wait_for_timeout(1800);ck(nm+': تبقى بعد الفتح',g.locator('.mecard img.face').count()==1 and g.locator('.mecard img.face').get_attribute('src')==v2['p'])
        g.click('.mecard');g.wait_for_timeout(500);ck(nm+': زر بمعلوماتي','الصورة الشخصية' in tx(g),tx(g)[:300]);ck(nm+' عرض',wide(g)<=390)
    # السائق ما يشوف صورة الزبونة
    c=h.page('c');c.wait_for_timeout(900);d=h.page('d');d.wait_for_timeout(900);pc=h.db(c,'pp/'+I('c'))['p'];ck('السائق ما توصله',pc not in d.content() and not any('data:image' in json.dumps(v) and v.get('p')==pc for k2,v in h.db(d).items() if not k2.startswith('pp/')))
    # السائق: بموافقة
    acc(d);d.click('.avb');d.wait_for_timeout(500);d.screenshot(path=S+'d0.png');d.set_input_files('#mypic',A1);d.wait_for_timeout(1500);x=h.db(d,'drivers/'+I('d'));ck('السائق: تنتظر الموافقة',x['newPhoto'] and not x['photo'] and 'بانتظار' in tx(d),tx(d)[:300]);d.screenshot(path=S+'d1.png');d.click('[data-a=avano]');d.wait_for_timeout(700);ck('يلغيها',h.db(d,'drivers/'+I('d'))['newPhoto']=='');d.set_input_files('#mypic',A1);d.wait_for_timeout(1300)
    a=h.page('a');a.wait_for_timeout(1500);a.evaluate("i=>{const b=document.createElement('button');b.dataset.picok=i;document.querySelector('#v').append(b);b.click()}",I('d'));a.wait_for_timeout(900);x=h.db(a,'drivers/'+I('d'));ck('الإدارة توافق',x['photo'] and not x['newPhoto']);d.wait_for_timeout(500);ck('السائق: تطلع وما يكدر يزيلها',d.locator('.avp img.face').count()==1 and d.locator('[data-a=avadel]').count()==0,tx(d)[:200])
    # المدير
    a.evaluate("document.querySelector('[data-nav=hub]').click()");a.wait_for_timeout(500);ck('المدير: الدرع بالبداية',a.locator('.avb .noph').count()==1);a.click('.avb');a.wait_for_timeout(500);a.set_input_files('#avaf',A2);a.wait_for_timeout(1400);ck('المدير: انحفظت',h.db(a,'audit/ava_'+I('a')) is not None and h.db(a,'pp/'+I('a')) is None,tx(a)[:200]);a.screenshot(path=S+'a1.png');a.evaluate("document.querySelector('[data-nav=hub]').click()");a.wait_for_timeout(500);ck('المدير: باللوحة',a.locator('.mecard .avb img.face').count()==1);a.screenshot(path=S+'a2.png')
    db2=h.db(a);h.put(a,'support/'+I('c'),{'name':'نور','phone':ph['c'],'role':'c','msgs':[{'w':'u','t':'هلو','k':now()}],'at':TS(now()),'open':True,'seen':True});a.wait_for_timeout(600);a.evaluate("i=>{const b=document.createElement('button');b.dataset.sup=i;document.querySelector('#v').append(b);b.click()}",I('c'));a.wait_for_timeout(1200);ck('المدير يشوف صورة الزبونة بالمحادثة',a.locator('.avh img.face').count()==1 and a.locator('.avh img.face').get_attribute('src')==h.db(a,'pp/'+I('c'))['p']);a.screenshot(path=S+'a3.png')
    mode(a,'c');acc(a);ck('المدير بوضع الزبون: صورة الإدارة ما تطلع',a.locator('.avb img.face').count()==0)
    # الإزالة
    acc(c);c.click('.avb');c.wait_for_timeout(500);c.click('[data-a=avadel]');c.wait_for_timeout(900);ck('الزبونة تزيلها: ترجع العادية',h.db(c,'pp/'+I('c')) is None and c.locator('.avp svg,.avp img:not(.face)').count()>0 and c.locator('.avp img.face').count()==0,tx(c)[:200]);acc(c);ck('بحسابي العادية',c.locator('.avb .noph').count()==1)
    # الحذف: يحذف الصورة
    m=h.page('m');m.wait_for_timeout(900);ck('صورة الزبون موجودة',h.db(m,'pp/'+I('m')) is not None);m.evaluate("k=>localStorage.pw=JSON.stringify({[k]:'123456'})",ph['m']+'@phone.banat-taxi.app');go(m,'prof');m.click('[data-a=delask]');m.wait_for_selector('#delp');ck('نص الحذف','وصورتك' in tx(m),tx(m)[:500]);m.fill('#delp','123456');m.locator('#delf button:not(.eye)').click();m.wait_for_timeout(4500);ck('حذف الحساب يمسح الصورة',h.db(m,'pp/'+I('m')) is None and h.db(m,'users/'+I('m')) is None and m.evaluate("k=>localStorage[k]",'pp'+I('m')) is None,toast(m));h.b.close()
    # سائقة: تزيل
    db=seed(plan=85);db['drivers/'+I('d')].update(fem=True,photo='data:image/jpeg;base64,AAAA');db['users/'+I('d')]['g']='f';h=H(p,db);d=h.page('d');d.wait_for_timeout(1000);acc(d);d.click('.avb');d.wait_for_timeout(500);ck('السائقة عندها إزالة',d.locator('[data-a=avadel]').count()==1,tx(d)[:200]);d.click('[data-a=avadel]');d.wait_for_timeout(800);ck('انزالت',h.db(d,'drivers/'+I('d'))['photo']=='');h.b.close()
end()
