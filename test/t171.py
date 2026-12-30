from h import *
N=lambda k:'u'+ph[k]
src=open('/home/claude/real/test/t92.py').read().split("    T=lambda")[1].split("\n")[0];exec('T=lambda'+src)
with P() as p:
    db=seed(plan=85,cards=True);n=now();C,D=N('c'),N('d')
    for i in range(5):
        db[f'trips/X{i}']=T(i*60,status='cancel');db[f'trips/X{i}'].update(cust=C,custName='نور حسين',offer=D);db[f'ev/X{i}_can_0']={'t':f'X{i}','k':'can','i':0,'u':C,'w':'c','a':'mind','at':TS(n-i*36e5-9e6)}
        db[f'ev/X{i}_dcx_0']={'t':f'X{i}','k':'dcx','i':0,'u':D,'w':'d','a':'far','at':TS(n-i*36e5-8e6)}
    for i in(0,1):db[f'ev/X{i}_ns_0']={'t':f'X{i}','k':'ns','i':0,'u':D,'w':'d','at':TS(n-i*36e5-7e6)}
    db['mv/m_1']={'fr':C,'to':D,'k':'cd','v':3000,'frn':'x','ton':'y','at':TS(n-8.5e6)};db['mv/m_2']={'fr':C,'to':N('d2'),'k':'cd','v':3000,'frn':'x','ton':'y','at':TS(n-8.5e6)}
    H.keep=True;h=H(p,db);a=h.page('a');a.wait_for_timeout(1800);a.click('.tile[data-sec=wait]');a.wait_for_timeout(900);t=a.inner_text('#v');ck('تحويل بعد إلغاء يطلع مشبوه','رحلات مشبوهة' in t and 'لنفس السائق بعد الإلغاء' in t,t[:300]);a.screenshot(path='/tmp/wm/k_sus.png',full_page=True);ck('وحدة بس',t.count('لنفس السائق بعد الإلغاء')==1)
    a.click('nav [data-nav=rep]');a.wait_for_timeout(900);t=a.inner_text('#v');ck('يلغون هواي','يلغون هواي' in t and 'لغى ٥ مرات' in t and 'اعتذر ٥ مرات' in t and 'ما طلع للسائق مرتين' in t,t[:600]);a.evaluate("[...document.querySelectorAll('h3')].find(e=>e.textContent.includes('يلغون')).scrollIntoView()");a.wait_for_timeout(200);a.screenshot(path='/tmp/wm/k_cx.png')
    a.click('[data-nav=hub]');a.wait_for_timeout(400);a.click('.tile[data-sec=wait]');a.wait_for_timeout(500);a.locator('[data-evx^="ok|"]').first.click();a.wait_for_timeout(500);ck('يختفي من تخلصه','لنفس السائق بعد الإلغاء' not in a.inner_text('#v'));a.reload();a.wait_for_timeout(2000);a.click('.tile[data-sec=wait]');a.wait_for_timeout(600);ck('وما يرجع','لنفس السائق بعد الإلغاء' not in a.inner_text('#v'));end()
