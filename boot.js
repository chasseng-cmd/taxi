/*v165*//* إذا طول الفتح: نگول للشخص السبب ونطلع زر إعادة، بدل ما تبقى الشاشة واگفة */
document.querySelectorAll('link[data-f]').forEach(function(l){var f=function(){l.media='all'};l.sheet?f():l.addEventListener('load',f)});
/* حفظ ملفات التطبيق بالموبايل حتى يفتح بسرعة بالنت الضعيف */
if('serviceWorker'in navigator)addEventListener('load',function(){setTimeout(function(){navigator.serviceWorker.register('sw.js').then(function(){return navigator.serviceWorker.ready}).then(function(g){g.active.postMessage({keep:performance.getEntriesByType('resource').map(function(e){return e.name})})}).catch(function(){})},2500)});
(function(){var t0=Date.now(),again=function(){try{var u=new URL(location.href);u.searchParams.set('r',Date.now());location.replace(u)}catch(e){location.reload()}};
function box(h,p){var b=document.getElementById('bt');if(!b)return;b.textContent='';var d=document.createElement('div');d.className='box';var x=document.createElement('h3');x.textContent=h;var y=document.createElement('p');y.textContent=p;var z=document.createElement('button');z.className='main';z.type='button';z.textContent='حاول مرة ثانية';z.onclick=again;d.append(x,y,z);b.append(d)}
window.__slow=box;
setTimeout(function(){box(navigator.onLine===false?'ماكو إنترنت':'الفتح طول شوية',navigator.onLine===false?'شغّل الواي فاي أو بيانات الموبايل، وجرب مرة ثانية.':'النت ضعيف هسه. انتظر شوية، أو اضغط الزر. إذا بقى، بدّل بين الواي فاي وبيانات الموبايل.')},8000);
/* رجع النت وبعده ما انفتح: يحاول وحده */
addEventListener('online',function(){if(document.getElementById('bt')&&Date.now()-t0>4000)again()})})();
