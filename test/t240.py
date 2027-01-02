from h import *
# تجوال: خارطة كل المحافظات، أجرة بين مكانين، بدون أي طلب ولا كتابة
S='/tmp/p240_';I=lambda k:'u'+ph[k]
def tj(g):return g.inner_text('#tjs')
def tap(g,x,y):g.mouse.click(x,y);g.wait_for_timeout(1100)
def find(g,q,n=0,has=None):
    g.click('[data-tj=q]');g.wait_for_timeout(250);g.fill('#tji',q);g.wait_for_timeout(500);b=g.locator('#tjl [data-tjf]',has_text=has) if has else g.locator('#tjl [data-tjf]');b.nth(n).click();g.wait_for_timeout(1300)
def df(o,g):
    o=json.loads(o);n=h.db(g);return [(k,o.get(k),n.get(k)) for k in set(o)|set(n) if o.get(k)!=n.get(k)]
def fk(g):
    km=float(g.evaluate("()=>document.querySelector('.tjf span').textContent.replace('٫','.').replace(/[٠-٩]/g,d=>'٠١٢٣٤٥٦٧٨٩'.indexOf(d)).match(/([\\d.]+) كم/)[1]"));f=int(g.evaluate("()=>document.querySelector('.tjf b').textContent.replace(/[٬,]/g,'').replace(/[٠-٩]/g,d=>'٠١٢٣٤٥٦٧٨٩'.indexOf(d)).match(/\\d+/)[0]"))
    return f,km
with P() as p:
    db=seed(plan=85,crOn=True);geo=json.load(open(APP+'geo.json',encoding='utf8'));db['config/main']['gvs']={x['n']:True for x in geo};db['config/main']['kmT']={};h=H(p,db);h.nosel=True;h.ask=True
    import math
    def rt(r):
        q=r.request.url.split('driving/')[1].split('?')[0].split(';');(o1,a1),(o2,a2)=[tuple(map(float,x.split(','))) for x in q];d=math.hypot((a1-a2)*111,(o1-o2)*94)*1.25;r.fulfill(json={'routes':[{'distance':d*1000,'duration':d/45*3600,'geometry':{'coordinates':[[o1,a1],[o1+(o2-o1)*.3,a1+(a2-a1)*.5],[o2,a2]]},'legs':[{'steps':[]}]}]},headers={'access-control-allow-origin':'*'})
    h.x.route('**/router.project-osrm.org/**',rt)
    a=h.page('a');a.wait_for_timeout(2500);a.close()
    for k in('c','d'):
        g=h.page(k);rq=[];g.on('request',lambda q:rq.append(q.url));g.wait_for_timeout(1500)
        ck(k+' الملف ما ينزل إلا بالضغط',not any('tour.js' in u or '/geo/' in u for u in rq));b=g.locator('#tjbt');ck(k+' الزر على الخارطة',b.is_visible() and 'تجوال' in b.inner_text() and b.bounding_box()['height']>=44);g.screenshot(path=S+k+'_home.png');db0=g.evaluate('localStorage.db')
        b.click();g.wait_for_selector('#tj');g.wait_for_timeout(1500);ck(k+' من موقعه هسه','موقعي هسه' in tj(g) and 'اضغط على أي مكان' in tj(g),tj(g));ck(k+' المحافظات كلها',g.locator('#tjg option').count()==19)
        g.select_option('#tjg','كربلاء');g.wait_for_timeout(1200);ck(k+' كربلاء: أسماء الأحياء تبين',g.locator('#tjm .leaflet-areas-pane span').count()>3,g.locator('#tjm .leaflet-areas-pane').inner_text()[:200]);n0=len([u for u in rq if 'route/v1' in u])
        tap(g,200,330);t=tj(g);ck(k+' المكان والأجرة','د.ع' in t and 'كم' in t and 'كربلاء' in t,t);ck(k+' طلب طريق واحد',len([u for u in rq if 'route/v1' in u])==n0+1,len([u for u in rq if 'route/v1' in u])-n0);ck(k+' الحجز للزبون بس',g.locator('[data-tj=book]').count()==(1 if k=='c' else 0),t);f,km=fk(g);ck(k+' من النجف لكربلاء بالكيلومتر، مو سعر ثابت',km>50 and abs(f-(1500+350*km))<=150,(f,km));g.screenshot(path=S+k+'_tap.png')
        # مكانين جوه كربلاء
        g.click('[data-tj=a]');g.wait_for_timeout(900);g.select_option('#tjg','كربلاء');g.wait_for_timeout(300)
        g.evaluate("()=>{}");g.click('[data-tj=b]');g.wait_for_timeout(700);g.click('[data-tj=a]');g.wait_for_timeout(300);g.select_option('#tjg','بغداد');g.wait_for_timeout(200);g.select_option('#tjg','كربلاء');g.wait_for_timeout(900);tap(g,120,240);t=tj(g)
        ck(k+' كربلاء بيها: الخدمة هنا قريباً','الخدمة هنا قريباً' in t and g.locator('[data-tj=book]').count()==0,t);f,km=fk(g);ck(k+' ١٥٠٠ و٣٥٠ للكيلو',abs(f-(1500+350*km))<=150,(f,km));g.screenshot(path=S+k+'_two.png')
        g.click('[data-tj=way]');g.wait_for_timeout(600);ck(k+' شوف الطريق',g.locator('#tjm .spot').count()==2)
        g.click('[data-tj=save]');g.wait_for_timeout(300);ck(k+' انحفظ بالموبايل',len(g.evaluate(f"JSON.parse(localStorage['sp{I(k)}']||'[]')"))==1 and 'المحفوظة' in toast(g),toast(g));R=g.evaluate("[...['#toast','#tjs','.tjh']].map(q=>{const r=document.querySelector(q).getBoundingClientRect();return [r.top,r.bottom]})");ck(k+' الرسالة ما تغطي الأسطر ولا البحث',R[0][1]<=R[1][0] and R[0][0]>=R[2][1]-1,R);ck(k+' صار محفوظ',g.locator('.tjok').count()==1 and g.locator('[data-tj=save]').count()==0);g.screenshot(path=S+k+'_saved.png');g.click('#tjp');g.wait_for_timeout(300);ck(k+' قائمة المحفوظة',g.locator('#tjl .tjv').count()==1 and not g.locator('#tji').is_visible() and g.inner_text('#tjh2')=='المحفوظة' and g.locator('#toast').is_hidden());q=g.locator('#tjl .tjx').bounding_box();ck(k+' × تبين',q['x']>=8 and q['width']>=40,q);g.screenshot(path=S+k+'_list.png');g.click('[data-tj=qx]');ck(k+' ما انكتب شي ولا طلب',not df(db0,g),df(db0,g))
        g.click('[data-tj=q]');g.wait_for_timeout(300);ck(k+' المحفوظ يطلع بالبحث','المحفوظة' in g.inner_text('#tjl'));g.fill('#tji','البصرة');g.wait_for_timeout(400);ck(k+' بحث بأي محافظة','البصرة' in g.inner_text('#tjl'));g.screenshot(path=S+k+'_find.png');g.locator('#tjl [data-tjf]').first.click();g.wait_for_timeout(1200);ck(k+' راح للبصرة',g.input_value('#tjg')=='البصرة' and 'البصرة' in tj(g),tj(g))
        g.click('[data-tj=q]');g.wait_for_timeout(300);g.fill('#tji','حي الحسين');g.wait_for_timeout(300);g.click('[data-tj=all]');g.wait_for_timeout(2500);ck(k+' كل المحافظات',len(set(x.split('،')[-1] for x in g.locator('#tjl .cl').all_inner_texts()))>=3,g.inner_text('#tjl')[:200]);g.click('[data-tj=qx]')
        # الرجوع خطوة خطوة، والخروج وحده
        t0=tj(g);g.click('[data-tj=q]');g.wait_for_timeout(200);g.click('[data-tj=qx]');g.click('[data-tj=b]');g.wait_for_timeout(500);ck(k+' غيّر: يگلك شنو تسوي','اضغط على المكان الجديد' in tj(g),tj(g));g.click('#tjbk');g.wait_for_timeout(300);ck(k+' رجوع يلغي التغيير بس',tj(g)==t0,(t0,tj(g)))
        g.click('#tjbk');g.wait_for_timeout(500);ck(k+' رجوع يشيل «إلى» ويبقى بالتجوال',g.locator('#tj').count()==1 and 'حدده بالخارطة' in tj(g) and 'د.ع' not in tj(g),tj(g));g.click('#tjbk');g.wait_for_timeout(500);ck(k+' وبعدها «من» ترجع موقعه','موقعي هسه' in tj(g) and g.locator('#tj').count()==1 and not g.locator('#tjbk').is_visible(),tj(g))
        g.select_option('#tjg','كربلاء');g.wait_for_timeout(1000);tap(g,200,330);ck(k+' يكمل التجوال','د.ع' in tj(g),tj(g));g.click('[data-tj=b]');g.wait_for_timeout(400);tap(g,120,260);ck(k+' يبدل «إلى» بضغطة','د.ع' in tj(g) and 'اضغط على المكان الجديد' not in tj(g),tj(g))
        g.click('#tjp');g.wait_for_timeout(300);g.locator('#tjl [data-tjs]').first.click();g.wait_for_timeout(1000);ck(k+' المحفوظ يوديه إله',g.locator('#tjq').is_hidden() and g.locator('.tjok').count()==1,tj(g));g.click('#tjp');g.wait_for_timeout(300);g.click('#tjl .tjx');g.wait_for_timeout(300);ck(k+' × تشيله',g.locator('#tjl .tjv').count()==0);g.click('[data-tj=qx]');ck(k+' الزر يختفي إذا ماكو',g.locator('#tjp').is_hidden() and g.locator('[data-tj=save]').count()==1);g.click('[data-tj=b]');g.wait_for_timeout(300);tap(g,120,260)
        for W,H0 in((320,568),(390,844)):
            g.set_viewport_size({'width':W,'height':H0});g.wait_for_timeout(300);ck(f'{k} {W}: ما يطلع برا والخارطة تبين',wide(g)<=W and g.locator('#tjm').bounding_box()['height']>=150 and g.evaluate("()=>[...document.querySelectorAll('.tjb button')].every(b=>b.scrollWidth<=b.clientWidth+1)"),(wide(g),g.locator('#tjm').bounding_box()));g.screenshot(path=S+f'{k}_{W}.png')
        if k=='c':
            # أسعاره الثابتة والحجز
            g.click('[data-tj=a]');g.wait_for_timeout(300);(g.click('[data-tj=me]') if g.locator('[data-tj=me]').count() else None);g.wait_for_timeout(700);find(g,'حي السعد',0,'حي السعد') if 0 else None
            g.click('[data-tj=b]');g.select_option('#tjg','كربلاء');g.wait_for_timeout(900);tap(g,200,330);g.click('[data-tj=book]');g.wait_for_timeout(2500);t=g.inner_text('#v');ck('الحجز ينفتح معبي',g.locator('#tj').count()==0 and 'حجز تكسي بموعد' in t and g.locator('#v .srg').count()>=1 and g.input_value('[data-px=at]')!='',t[:400]);ck('ما انرسل حجز',not [x for x in h.db(g) if x.startswith('bk')]);g.screenshot(path=S+'book.png',full_page=True)
        else:g.click('[data-tj=x]');ck('خروج يسد',g.locator('#tj').count()==0 and g.locator('#tjbt').is_visible())
    end()
