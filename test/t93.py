from h import *
import h as HH;HH.H.ask=True
def drag(g):
    g.wait_for_timeout(500);g.mouse.move(200,300);g.mouse.down();g.mouse.move(150,220,steps=6);g.mouse.up();g.wait_for_timeout(1500)
with P() as p:
    db=seed(plan=85,spots=[{'n':'مستشفى الصدر','p':[32.012,44.352]}]);db['live/u'+ph['d']]={'name':'أبو علي','fem':False,'card':True,'lat':32.03,'lng':44.36,'at':TS(now())}
    h=H(p,db);c=h.page('m');c.wait_for_timeout(700)
    NOM['l']=[{'name':'مديرية ماء النجف','display_name':'مديرية ماء النجف، شارع الجنسية، النجف','lat':'32.055','lon':'44.41'},{'name':'مديرية ماء المدينة','display_name':'مديرية ماء المدينة، حي السعد، النجف','lat':'31.902','lon':'44.452'}]
    c.select_option('[data-s=to]','حي السعد');c.wait_for_timeout(900);c.fill('#note','مديرية ماء النجف');c.locator('#note').blur();c.wait_for_timeout(300);c.click('[data-a=order]');c.wait_for_selector('#pkl');x=c.inner_text('#pkl');print(x);ck('المسافة','كم من مكانك' in x or 'متر من مكانك' in x);ck('تنبيه البعيد','يبعد' in x);c.screenshot(path='/tmp/q0.png')
    c.click('#pkl [data-i=""]');c.wait_for_timeout(300);ck('إلغاء ما يطلب',not h.trips(c));c.click('[data-a=order]');c.wait_for_selector('#pkl');c.click('#pkl [data-i=m]');c.wait_for_timeout(600);ck('الزر مطفي',c.is_disabled('#pkok'));c.screenshot(path='/tmp/q1.png');NOM['sub']='الكوفة';drag(c);ck('تنبيه حي ثاني','مو حي السعد' in c.inner_text('#pkn'),c.inner_text('#pkn'));c.screenshot(path='/tmp/q2.png');c.click('#pkx');NOM['sub']='حي السعد'
    NOM['l']=[];NOM['hit']={'lat':'x','lon':'x'};c.fill('#note','كلمة ما موجودة');c.locator('#note').blur();c.wait_for_timeout(300);c.click('[data-a=order]');c.wait_for_selector('#pk:not([hidden])');ck('ماكو خيارات: دبوس مباشرة',c.locator('#pkl').count()==0);drag(c);c.screenshot(path='/tmp/q3.png');c.click('#pkx')
    c.fill('#note','يم مستشفى الصدر');c.locator('#note').blur();c.wait_for_timeout(300);c.click('[data-a=order]');c.wait_for_selector('#pkl');c.click('#pkl [data-i="0"]');c.wait_for_timeout(1500);t=list(h.trips(c).values());ck('مكان معروف',len(t)==1 and t[0]['to']['at']==[32.012,44.352] and 'مستشفى الصدر' in t[0]['to']['a'],t[0]['to'] if t else toast(c));ck('العرض',wide(c)<=390);end()
