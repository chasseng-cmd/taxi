from h import *
with P() as p:
    db=seed();db['drivers/u'+ph['d']].update(cr=50000);h=H(p,db);c=h.page('m');d=h.page('d');a=h.page('a');d.click('[data-a=on]');w(d,'متاح')
    def go(to,cc=c,pay='c'):
        cc.wait_for_timeout(300);cc.select_option('[data-s=to]',to);cc.wait_for_timeout(500);(cc.click('[data-a=pyo]') if not cc.locator('#payb').count() else 0,cc.wait_for_timeout(150),cc.click('[data-pay='+pay+']'));cc.click('[data-a=order]');d.wait_for_selector('[data-a=accept]',timeout=9000);d.click('[data-a=accept]');d.wait_for_selector('[data-step=here]')
    def trip():return sorted(h.trips(c).items(),key=lambda x:x[1]['created']['__t'])[-1]
    go('حي السعد');ck('زر تغيير الوجهة',c.locator('[data-a=dch]').count()==1);d.click('[data-step=here]');w(c,'رمز بدء');d.fill('#pinv',c.inner_text('.pinb b'));d.click('#pinf .main');d.wait_for_selector('[data-step=done]')
    c.click('[data-a=dch]');c.select_option('#dcs','حي الأمير');c.wait_for_timeout(500);ck('نفس السعر','نفس السعر' in c.inner_text('#dchb'),c.inner_text('#dchb')[-200:]);c.select_option('#dcs','المشخاب');c.wait_for_timeout(600);ck('الفرق ١٢ ألف','١٢٬٠٠٠' in c.inner_text('#dchb'),c.inner_text('#dchb')[-200:]);c.screenshot(path='/tmp/s1.png',full_page=True);c.click('[data-a=dchok]');c.wait_for_timeout(600);k,t=trip();ck('تغيرت',t['fare']==15000 and t['to']['n']=='المشخاب' and t['xf']==12000,str(t['fare'])+toast(c));w(d,'غيّر الوجهة');d.screenshot(path='/tmp/s2.png',full_page=True);d.click('[data-a=chok]')
    # خروج عن الطريق: من جهة السائق والزبون
    h.x.set_geolocation({'latitude':32.0305,'longitude':44.3655});c.wait_for_timeout(500)
    for i in range(3):
        h.x.set_geolocation({'latitude':32.06+i*.004,'longitude':44.33-i*.004});d.wait_for_timeout(5600)
    c.wait_for_timeout(300);ck('سؤال الزبون','تغيير الطريق؟' in c.inner_text('#v'),c.inner_text('#v')[:200]);ck('تنبيه السائق','انت غيرت الاتجاه' in d.inner_text('#v'));c.screenshot(path='/tmp/s3.png',full_page=True);c.click('[data-oans=n]') if c.locator('[data-oans=n]').count() else None;c.wait_for_timeout(300)
    # انقطاع الموقع
    c.evaluate("()=>{const n=Date.now;Date.now=()=>n()+200000;window.dispatchEvent(new Event('x'))}");d.click('[data-step=done]') if 0 else None
    d.close();c.wait_for_timeout(15800);ck('انقطع موقع السائق','انقطع موقع السائق' in c.inner_text('#v'),c.inner_text('#v')[:160]);c.screenshot(path='/tmp/s4.png',full_page=True)
    c.close();d=h.page('d');d.click('[data-step=done]');d.wait_for_timeout(500);t=trip.__call__() if 0 else None
    ev={k:v for k,v in h.db(a).items() if k.startswith('ev/')};print(sorted(k.split('_')[1] for k in ev));ck('الأحداث انكتبت',{'dst','off','ans','lost'}<= {v['k'] for v in ev.values()})
    a.click('[data-nav=rep]');a.wait_for_timeout(1000);a.screenshot(path='/tmp/s5.png',full_page=True);ck('تقرير التنبيهات','تغيرت الوجهة' in a.inner_text('#v'))
    end()
