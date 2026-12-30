# بلاطات شوارع اصطناعية لفحص شكل الخارطة
import math,mapbox_vector_tile as M
from shapely.geometry import LineString,Point,box
Z=14;n=2**Z
def xy(lat,lng):return((lng+180)/360*n,(1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*n)
F=[]
def rd(a,b,cl,nm):F.append(('transportation',LineString([xy(*a),xy(*b)]),{'class':cl}));F.append(('transportation_name',LineString([xy(*a),xy(*b)]),{'class':cl,'name':nm,'name:ar':nm}))
for i in range(-20,40):
    la=32.0+i*.0014;rd((la,44.30),(la+.004,44.42),'primary' if i%9==0 else 'tertiary' if i%4==0 else 'minor',['شارع الكوفة','شارع المدينة','شارع الجنسية','شارع الروان'][i%4])
for i in range(0,70):
    lo=44.30+i*.0017;rd((31.96,lo),(32.06,lo-.004),'secondary' if i%10==0 else 'minor',['شارع ٢٠','شارع الإسكان','شارع المستشفى'][i%3])
for i in range(12):
    for j in range(12):
        F.append(('place',Point(xy(31.98+i*.006,44.31+j*.009)),{'class':'suburb','name':['حي العدالة','حي الأمير','حي السعد'][(i+j)%3]}));F.append(('poi',Point(xy(31.982+i*.006,44.313+j*.009)),{'class':'x','rank':3,'name':['جامع العدالة','صيدلية النور','مدرسة الغري'][(i*j)%3]}))
def tile(z,x,y):
    if z!=Z:return b''
    B=box(x-.05,y-.05,x+1.05,y+1.05);L={}
    for l,g,p in F:
        c=g.intersection(B)
        if not c.is_empty:L.setdefault(l,[]).append({'geometry':c,'properties':p})
    return M.encode([{'name':k,'features':v} for k,v in L.items()],default_options={'quantize_bounds':(x,y,x+1,y+1),'y_coord_down':True})
