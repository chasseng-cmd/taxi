from h import *
from PIL import Image,ImageDraw
import base64,io
# صورة السيارة الحقيقية: تطلع للزبونة من يقبل السائق، صغيرة الحجم، وتكبر بالضغط
S='/tmp/p199_';I=lambda k:'u'+ph[k]
def car():
    im=Image.new('RGB',(480,320),'#b9d3e8');d=ImageDraw.Draw(im);d.rectangle((0,190,480,320),fill='#77736d');d.rectangle((0,110,480,190),fill='#cdbfa6')
    for x in range(20,480,95):d.rectangle((x,125,x+45,165),fill='#8b7a62')
    c=Image.open(APP+'car-s.webp').convert('RGBA').resize((420,251));im.paste(c,(30,58),c);d.rectangle((195,232,300,262),fill='#fff',outline='#111',width=2);d.text((222,240),'NJF 12345',fill='#111');b=io.BytesIO();im.save(b,'JPEG',quality=88);return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
PIC=car()
def order(g):
    g.select_option('[data-s=to]','حي السعد');g.wait_for_timeout(1000);g.click('[data-want=""]') if g.locator('[data-want=""]').count() else None;g.click('[data-a=order]');g.wait_for_timeout(900)
    if g.locator('#pks:visible').count():g.click('#pks');g.wait_for_timeout(700)
def run(p,pic,name,**k):
    db=seed(plan=85,crOn=True,**k);del db['drivers/'+I('d2')];db['users/'+I('d2')]['role']='c';db['drivers/'+I('d')]['carPic']=pic
    db['drivers/'+I('d')].update(car='كيا سيراتو بيضاء',plate='نجف ١٢٣٤٥')
    h=H(p,db);h.ask=True;d=h.page('d');d.wait_for_timeout(900);d.click('[data-a=on]');d.wait_for_timeout(1200);c=h.page('c');c.wait_for_timeout(900);order(c)
    d.wait_for_selector('[data-a=accept]',timeout=12000);ck(name+' قبل القبول: ماكو صورة',c.locator('.cpg').count()==0);d.click('[data-a=accept]');d.wait_for_timeout(1200);c.wait_for_timeout(1200);return h,d,c
with P() as p:
    h,d,c=run(p,PIC,'ويا صورة');t=[x for x in h.trips(c).values() if x['status']=='acc'];ck('انقبل',len(t)==1,toast(d));z=(t[0]['drv'].get('cpic') or '') if t else '';ck('الصورة صغيرة',0<len(z)<=20000,len(z));print('الحجم',len(z),'الأصل',len(PIC))
    ck('تطلع للزبونة جوّه الرقم',c.locator('.plate + .cpg img').count()==1 and c.evaluate("document.querySelector('.cpg img').naturalWidth")==330);b=c.locator('.cpg img').bounding_box();ck('كبيرة',b['width']>=280 and b['height']>=180,b);ck('العرض',wide(c)<=390)
    c.locator('.trk .who').first.scroll_into_view_if_needed();c.evaluate("window.scrollBy(0,-90)");c.wait_for_timeout(400);c.screenshot(path=S+'trip.png');c.locator('.cpg img').click();c.wait_for_timeout(300);ck('تكبر',c.locator('#zoom img').is_visible());c.mouse.click(195,30);c.wait_for_timeout(200);ck('تنسد',not c.locator('#zoom').is_visible())
    d.wait_for_timeout(300);ck('السائق ما تأثر',d.locator('.cpg').count()==0)
    ck('اللوحة والصورة بنفس الشاشة',c.locator('.cpg img').count()==1);c.close();d.close()
    # وصل التكسي، بدون رمز
    h,d,c=run(p,PIC,'بدون رمز',pin2=False);d.evaluate("document.querySelector('[data-a=nvs]').click()");d.wait_for_timeout(1200);c.wait_for_timeout(1200);ck('مربع وصل التكسي',c.locator('#arv .cpg img').count()==1,[x['status'] for x in h.trips(c).values()])
    if c.locator('#arv [data-a=ak]').count():b=c.locator('#arv [data-a=ak]').bounding_box();ck('زر جاية ظاهر بالشاشة',b['y']+b['height']<=844,b);c.screenshot(path=S+'arv.png')
    c.close();d.close()
    h,d,c=run(p,'','بدون صورة');t=[x for x in h.trips(c).values() if x['status']=='acc'];ck('بدون صورة: انقبل',len(t)==1 and 'cpic' not in t[0]['drv']);ck('بدون صورة: ماكو مربع مكسور',c.locator('.plate').count()==1 and c.locator('.cpg').count()==0);d.evaluate("document.querySelector('[data-nav=acc]')?.click()");c.close();d.close()
    # صورة خربانة ما توقف القبول
    h,d,c=run(p,'data:image/jpeg;base64,AAAA','خربانة');ck('خربانة: انقبل',any(x['status']=='acc' and 'cpic' not in x['drv'] for x in h.trips(c).values()),toast(d));c.close();d.close()
    db=seed(plan=85,crOn=True);db['drivers/'+I('d')]['carPic']=PIC;h=H(p,db);d=h.page('d');d.wait_for_timeout(900);d.click('[data-nav=acc]');d.wait_for_timeout(300);d.evaluate("document.querySelector('#v [data-pg=car]').click()");d.wait_for_timeout(500);ck('السائق يعرف إنها تطلع للزبون','صورة السيارة تطلع للزبون' in d.inner_text('#v'));d.screenshot(path=S+'drv.png',full_page=True)
    end()
