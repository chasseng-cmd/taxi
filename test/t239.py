from h import *
import os
# مربع مكان الوصول: سطر واحد وأزرار صغيرة، والخط كله يبين، وزر الطلب ما يغطي الخانة
S=os.environ.get('SH','/tmp/p239_');I=lambda k:'u'+ph[k];tx=lambda g:g.inner_text('#v')
def pickto(m,q):
    m.click('[data-qk=to]');m.wait_for_selector('#pq');m.wait_for_timeout(800);m.locator('#pq').press_sequentially(q,delay=60);m.wait_for_timeout(900);m.locator('#qr .crow').first.click();m.wait_for_timeout(1800)
with P() as p:
    db=seed(plan=85,crOn=True);h=H(p,db,geo=(31.905,44.487));h.nosel=True;h.ask=True
    m=h.page('c');m.wait_for_timeout(1500);NOM['sub']='حي الفرات'
    Q="""()=>{const r=q=>document.querySelector(q)?.getBoundingClientRect(),a=r('#v .srg'),n=r('#note'),o=r('.ordm'),M=r('#map');const mk=[...document.querySelectorAll('#map .leaflet-marker-pane .spot')].map(e=>e.getBoundingClientRect());return{h:a.height,nb:n.bottom,ot:o.top,mb:M.bottom,mt:Math.max(M.top,r('#adb')?.bottom||0),pins:mk.map(b=>[b.top,b.bottom,b.left,b.right]),btn:[...document.querySelectorAll('#v .srh button')].map(b=>[b.offsetWidth,b.offsetHeight,b.getAttribute('aria-label')]),y:scrollY}}"""
    pickto(m,'الفرات');
    for W,H in((390,844),(430,932),(375,667),(320,568)):
        m.set_viewport_size({'width':W,'height':H});m.wait_for_timeout(300);m.evaluate("scrollTo(0,0)");m.evaluate("dispatchEvent(new Event('resize'))");m.wait_for_timeout(700);q=m.evaluate(Q);ck(f'{W}: المربع صغير',q['h']<=112,q['h']);ck(f'{W}: ما يطلع برا الشاشة',wide(m)<=W);ck(f'{W}: الأزرار تنضغط ومكتوب شنو هي',len(q['btn'])==2 and all(b[0]>=44 and b[1]>=44 and b[2] for b in q['btn']),q['btn'])
        if H>=800:ck(f'{W}: زر الطلب ما يغطي خانة النقطة الدالة',q['nb']<=q['ot'],(q['nb'],q['ot']))
        if (W,H)==(390,844):ck('بداية ونهاية الخط يبينن',len(q['pins'])==2 and all(b[0]>=q['mt'] and b[1]<=q['mb']-22 and b[2]>=0 and b[3]<=W for b in q['pins']),q)
        m.screenshot(path=S+f'{W}.png')
    m.set_viewport_size({'width':390,'height':844});t=tx(m);ck('الكلام الطويل راح','السائق يوصلك' not in t and 'اختياري. إذا' not in t,t[:300]);ck('الخانة مكتوب شنو هي','أقرب نقطة دالة' in (m.get_attribute('#note','placeholder') or '') and 'أقرب نقطة دالة' in (m.get_attribute('#note','aria-label') or ''))
    m.click('#v .srh [data-qk=to]');m.wait_for_timeout(500);ck('القلم يفتح البحث',m.locator('#pq').is_visible());m.click('[data-a=qoff]');m.wait_for_timeout(500);m.click('#v [data-a=fxto]');m.wait_for_selector('#pk:not([hidden])');ck('تثبيت الوجهة يفتح',True);m.evaluate("document.querySelector('#pkok').disabled=false;document.querySelector('#pkok').click()");m.wait_for_timeout(1300);ck('تثبتت','الوجهة مثبتة' in tx(m),tx(m)[:200]);m.screenshot(path=S+'fix.png');m.click('#v .srh [data-a=qclr]');m.wait_for_timeout(600);ck('المسح يمسح',m.locator('#v .srg').count()==0)
    end()
