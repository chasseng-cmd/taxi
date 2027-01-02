from h import *
import urllib.parse as up
# زر الواتساب: يسأل مرة وحدة عادي لو أعمال، ينحفظ، وبعدها يفتح كبل. وإذا ما انفتح تطلع لوحة
S='/tmp/p238_';UA={'i':'Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 Version/18.5 Mobile/15E148 Safari/604.1','a':'Mozilla/5.0 (Linux; Android 14; SM-A15) AppleWebKit/537.36 Chrome/140 Mobile Safari/537.36','p':''}
def go(g,d):g.evaluate("d=>{document.activeElement?.blur();document.querySelector('#zz')?.remove();const b=document.createElement('button');b.id='zz';Object.assign(b.dataset,d);document.querySelector('#v').append(b);b.click()}",d);g.wait_for_timeout(700)
def rows(g):return [(round(b['height']),round(b['width'])) for b in (x.bounding_box() for x in g.locator('#wks .wkb').all())]
for dev in('i','a','p'):
  with P() as p:
    db=seed(plan=85);db['config/pub']={'wa':'07700000001'};db['config/main']['wa']='07700000001';h=H(p,db);h.keep=True
    if UA[dev]:h.x.add_init_script("Object.defineProperty(navigator,'userAgent',{get:()=>%r})"%UA[dev])
    c=h.page('c');L=[];k0=h.x.new_cdp_session(c);k0.send('Page.enable');k0.on('Page.frameRequestedNavigation',lambda m:L.append(m['url']));k0.on('Page.frameScheduledNavigation',lambda m:L.append(m['url'])) if 0 else None;pop=[];h.x.on('page',lambda q:pop.append(q))
    c.click('[data-nav=acc]');c.wait_for_timeout(800);c.locator('#v button:has-text("دعوة لصديقت")').first.click();c.wait_for_timeout(500)
    last=lambda:([x for x in L if "'whatsapp" in x or "'intent:" in x or 'whatsapp-' in x or 'intent:' in x] or [''])[-1]
    if dev=='p':
        ck('حاسبة: بدون سؤال وبدون سطر',c.locator('#shs .wch').count()==0);c.click('#shs [data-shw]');c.wait_for_timeout(900);ck('حاسبة: رابط عادي',len(pop)==1 and c.locator('#wks').count()==0,len(pop));continue
    ck(dev+' قبل الاختيار: السطر مخفي',not c.locator('#shs .wch').is_visible())
    c.click('#shs [data-shw]');c.wait_for_timeout(700);ck(dev+' يسأل',c.locator('#wks .wkb').count()==2 and 'مرة وحدة بس' in c.inner_text('#wks'),c.content()[-300:]);ck(dev+' أزرار كبيرة',all(a>=70 and b>=340 for a,b in rows(c)),rows(c));ck(dev+' ما فتح شي قبل الجواب',not last() and not pop,last())
    c.screenshot(path=S+dev+'_ask.png');c.click('#wks [data-wk=b]');c.wait_for_timeout(700);u=up.unquote(last())
    ck(dev+' يفتح الأعمال',('whatsapp-smb://send?text=' if dev=='i' else 'intent://send?text=') in u and (dev=='i' or 'package=com.whatsapp.w4b;' in u),u[:300]);ck(dev+' الرسالة والرابط يوصلون','/i/' in u or 'http' in u,u[:400]);ck(dev+' انحفظ',c.evaluate("localStorage.wak")=='b')
    c.wait_for_timeout(3600);ck(dev+' ما انفتح: لوحة مو زر ميت','ما انفتح الواتساب؟' in c.inner_text('#wks') and c.locator('#wks a[href^="https://wa.me/"]').count()==1,c.locator('#wks').count());c.screenshot(path=S+dev+'_fail.png')
    c.click('#wks .ghost');c.wait_for_timeout(200);c.locator('#v button:has-text("دعوة لصديقت")').first.click();c.wait_for_timeout(500);ck(dev+' السطر يبين','غيّر الواتساب' in c.inner_text('#shs .wch') and 'الأعمال' in c.inner_text('#shs .wch'));c.screenshot(path=S+dev+'_line.png')
    n=len(L);c.click('#shs [data-shw]');c.wait_for_timeout(600);ck(dev+' ثاني مرة كبل بدون سؤال',c.locator('#wks').count()==0 and len(L)>n,len(L)-n);c.wait_for_timeout(300)
    c.wait_for_timeout(3300);c.click('#wks [data-wk="?"]');c.wait_for_timeout(300);ck(dev+' يغير من اللوحة',c.locator('#wks .wkb[aria-pressed=true]').count()==1);c.click('#wks [data-wk=n]');c.wait_for_timeout(600);u=up.unquote(last());ck(dev+' يفتح العادي',('whatsapp-consumer://' in u) if dev=='i' else 'package=com.whatsapp;' in u,u[:200]);ck(dev+' العادي انحفظ',c.evaluate("localStorage.wak")=='n')
    c.reload();c.wait_for_timeout(2500);c.wait_for_selector('[data-nav=acc]');c.click('[data-nav=acc]');c.wait_for_timeout(500);go(c,{'a':'support'})
    if c.locator('#v a[href^="https://wa.me/"]').count()==0:go(c,{'a':'support'})
    b=c.locator('#v a[href^="https://wa.me/"]').first;ck(dev+' الدعم: السطر يم الزر',c.locator('#v .wch:visible').count()>=1,c.inner_text('#v')[:400]);b.click();c.wait_for_timeout(500);u=up.unquote(last());ck(dev+' الدعم يفتح العادي على نفس الرقم','phone=9647700000001' in u and c.locator('#wks').count()==0,u[:200])
    c.screenshot(path=S+dev+'_sup.png');c.wait_for_timeout(200);c.evaluate("document.querySelector('#v .wch').click()");c.wait_for_timeout(300);c.click('#wks [data-wk=b]');c.wait_for_timeout(400);ck(dev+' غيّر الواتساب: يحفظ وما يفتح شي',c.evaluate("localStorage.wak")=='b' and 'الأعمال' in c.inner_text('#v .wch') and 'صار يفتح' in toast(c),toast(c))

end()
