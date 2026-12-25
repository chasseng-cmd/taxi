/* خريطة واضحة (MapLibre + OpenFreeMap) فوق خريطة OpenStreetMap العادية. إذا ما اشتغلت، تبقى العادية */
const CDN='https://cdnjs.cloudflare.com/ajax/libs/maplibre-gl/5.6.0/maplibre-gl.',add=(t,o)=>new Promise((ok,no)=>{const e=Object.assign(document.createElement(t),o);e.crossOrigin='anonymous';e.onload=ok;e.onerror=no;document.head.append(e)});
const NAME=['coalesce',['get','name:ar'],['get','name']],road=(...c)=>['match',['get','class'],c,true,false],w=(...s)=>['interpolate',['exponential',1.5],['zoom'],...s];
const line=(id,f,color,width,x={})=>({id,type:'line',source:'m','source-layer':'transportation',filter:f,layout:{'line-cap':'round','line-join':'round'},paint:{'line-color':color,'line-width':width},...x});
const text=(id,l,f,size,color,x={},p={})=>({id,type:'symbol',source:'m','source-layer':l,filter:f,layout:{'text-field':NAME,'text-font':['Noto Sans Bold'],'text-size':size,'text-max-width':8,...x},paint:{'text-color':color,'text-halo-color':'#fff','text-halo-width':2,...p}});
const MAIN=road('motorway','trunk'),PRI=road('primary','secondary'),TER=road('tertiary'),MIN=road('minor','service','track'),PL=(...c)=>['match',['get','class'],c,true,false];
export const STYLE={version:8,glyphs:'https://tiles.openfreemap.org/fonts/{fontstack}/{range}.pbf',sources:{m:{type:'vector',url:'https://tiles.openfreemap.org/planet',attribution:'© OpenStreetMap, OpenMapTiles'}},layers:[
 {id:'bg',type:'background',paint:{'background-color':'#f3f1ee'}},
 {id:'use',type:'fill',source:'m','source-layer':'landuse',filter:['match',['get','class'],['school','university','hospital','cemetery'],true,false],paint:{'fill-color':['match',['get','class'],'hospital','#fbe3e3','cemetery','#e3e6dc','#f6ecd6']}},
 {id:'green',type:'fill',source:'m','source-layer':'landcover',filter:['match',['get','class'],['grass','wood','farmland'],true,false],paint:{'fill-color':'#dcebd0'}},
 {id:'park',type:'fill',source:'m','source-layer':'park',paint:{'fill-color':'#cfe8c2'}},
 {id:'water',type:'fill',source:'m','source-layer':'water',paint:{'fill-color':'#a9d6f0'}},
 {id:'river',type:'line',source:'m','source-layer':'waterway',paint:{'line-color':'#a9d6f0','line-width':w(10,1,16,6)}},
 {id:'bld',type:'fill',source:'m','source-layer':'building',minzoom:15,paint:{'fill-color':'#e6e2dd','fill-outline-color':'#d6d0c9'}},
 line('min0',MIN,'#d5cfc8',w(12.5,.8,14,3.5,16,10,18,24),{minzoom:12.5}),line('ter0',TER,'#cbc4bc',w(10,1,14,6.5,16,15,18,32)),line('pri0',PRI,'#e0b04c',w(9,1.4,14,9,16,19,18,40)),line('main0',MAIN,'#d58a26',w(7,1.6,14,11,16,22,18,46)),
 line('min',MIN,'#ffffff',w(12.5,.4,14,2.3,16,8,18,21),{minzoom:12.5}),line('ter',TER,'#ffffff',w(10,.6,14,5,16,12.5,18,28)),line('pri',PRI,'#ffe39a',w(9,.9,14,7,16,16,18,36)),line('main',MAIN,'#ffc85c',w(7,1,14,8.5,16,19,18,42)),
 text('rd','transportation_name',['match',['get','class'],['motorway','trunk','primary','secondary','tertiary','minor'],true,false],w(12,12,16,15),'#4a4340',{'symbol-placement':'line','text-font':['Noto Sans Regular'],'symbol-spacing':260}),
 {...text('poi','poi',['<=',['get','rank'],12],13,'#8a3a56',{'text-font':['Noto Sans Regular'],'text-padding':12}),minzoom:15},
 text('hood','place',PL('suburb','quarter','neighbourhood'),w(11,12.5,15,17),'#5b1230'),
 text('town','place',PL('village','town','hamlet'),w(8,12,14,18),'#2b1a20'),text('city','place',PL('city'),w(5,14,13,24),'#1d1216',{},{'text-halo-width':2.5})]};
export async function clearMap(map,raster){try{const g=document.createElement('canvas');if(!g.getContext('webgl2'))return;
 await Promise.all([add('link',{rel:'stylesheet',href:CDN+'css',integrity:'sha384-Nq6PQ+9vJPvw7U/VfDELyrWoGQMsy0gi6QShhaSrGzkpF5KkM40csg2leky+YMTd'}),add('script',{src:CDN+'min.js',integrity:'sha384-/fkW0eF+JadmqTh/3DP/LoBDPsacir3SNbnZ8aD7sozuTkUVhgCNHPSBfJura3aL'})]);
 await add('script',{src:'https://cdn.jsdelivr.net/npm/@maplibre/maplibre-gl-leaflet@0.1.3/leaflet-maplibre-gl.js',integrity:'sha384-LIxE/QjpJKC2A91yD40ZisdYtFbgAjl58jqpo9/MUZNgwhqsTfzwrTlqv6nDdzzB'});
 window.maplibregl.setRTLTextPlugin('https://cdn.jsdelivr.net/npm/@mapbox/mapbox-gl-rtl-text@0.3.0/dist/mapbox-gl-rtl-text.js',false).catch(()=>{});
 const l=window.L.maplibreGL({style:STYLE,interactive:false}).addTo(map),m=l.getMaplibreMap();m.on('error',e=>console.warn('map',e.error?.message));m.once('idle',()=>{if(m.areTilesLoaded()&&m.isStyleLoaded()&&m.queryRenderedFeatures().length)raster.remove();else setTimeout(()=>{if(m.queryRenderedFeatures().length)raster.remove()},5000)})}catch(e){console.warn(e)}}
