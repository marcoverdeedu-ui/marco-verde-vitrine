/* lp.js (23/12/2026): as tres landing pages */
(function(){var Z='5522997761164',$=function(i){return document.getElementById(i)},K='mv_origem';
function liga(a,t){a.href='https://wa.me/'+Z+'?text='+encodeURIComponent(t.replace(/\u00a0/g,' '))}
document.querySelectorAll('[data-wa]').forEach(function(a){liga(a,a.dataset.wa)});
/* guarda de que rede a pessoa veio, por 90 dias, como na pagina anterior */
function ler(){try{var d=JSON.parse(localStorage.getItem(K)||'null');return d&&Date.now()-new Date(d.em).getTime()<90*864e5?d:null}catch(e){return null}}
try{var q=new URLSearchParams(location.search),o={},tem=false;['utm_source','utm_medium','utm_campaign','utm_content','utm_term','gclid','fbclid','ttclid'].forEach(function(c){var v=q.get(c);if(v){o[c]=v;tem=true}});if(tem&&!ler()){o.pagina=location.pathname;o.referrer=document.referrer||'';o.em=new Date().toISOString();localStorage.setItem(K,JSON.stringify(o))}}catch(e){}
window.mvOrigem=ler;
var R=function(v){return'R$\u00a0'+Math.round(v).toLocaleString('pt-BR')};
function conta(){var p=+$('pes').value,m=+$('min').value,s=+$('sal').value,h=p*m/60*22,a=h*s/220,t=document.querySelector('[name=t]:checked').value,hh=Math.floor(m/60),mm=m%60;
$('o1').textContent=p;$('o2').textContent=hh?hh+'h'+(mm?String(mm).padStart(2,'0'):''):mm+' min';$('o3').textContent=R(s);$('n').textContent=R(a);$('h').textContent='São '+h.toLocaleString('pt-BR',{maximumFractionDigits:1})+' horas de trabalho por mês. Em um ano, '+R(a*12)+'.';
var hi=Math.round(h);if($('hv'))$('hv').textContent=hi===1?'1 hora':hi.toLocaleString('pt-BR')+' horas';
liga($('bz'),'Oi! Fiz a conta na página da Marco Verde. A tarefa que mais pesa aqui é '+t+': cerca de '+h.toLocaleString('pt-BR',{maximumFractionDigits:1})+' horas e '+R(a)+' por mês. Dá para tirar isso da frente?')}
if($('n')){document.querySelector('.conta form').addEventListener('input',conta);conta()}
document.querySelectorAll('video.roda').forEach(function(v){var q=matchMedia('(prefers-reduced-motion:reduce)').matches,t=function(){v.play().catch(function(){})},p=false;v.addEventListener('mouseenter',t);v.addEventListener('touchstart',function(){t()},{passive:true});v.addEventListener('click',function(){if(matchMedia('(hover:hover)').matches){p=!v.paused;p?v.pause():t()}});if('IntersectionObserver'in window)new IntersectionObserver(function(e){e[0].isIntersecting?(q||p||t()):v.pause()},{threshold:.35}).observe(v)});
/* capas novas: conversa e lista de tarefas entram uma por vez; sem movimento, aparecem prontas */
var x=document.querySelector('.vidro');if(x&&!matchMedia('(prefers-reduced-motion:reduce)').matches&&'IntersectionObserver'in window){x.classList.add('anima');var it=x.querySelectorAll('.cv p,.lt li'),k=0,tm=0,passo=+x.dataset.passo||1000,roda=function(){if(k<it.length){it[k++].classList.add('on');tm=setTimeout(roda,passo)}else tm=setTimeout(function(){it.forEach(function(e){e.classList.remove('on')});k=0;tm=setTimeout(roda,500)},5200)};
new IntersectionObserver(function(e){clearTimeout(tm);if(e[0].isIntersecting)tm=setTimeout(roda,350)},{threshold:.2}).observe(x)}
/* o 3D e um video pronto: so baixa se a pessoa nao pediu menos movimento nem economia de dados */
var v=$('v3d')||{},c=navigator.connection||{};if($('v3d')&&!matchMedia('(prefers-reduced-motion:reduce)').matches&&!c.saveData){v.src='/assets/encaixe4.mp4';v.play().catch(function(){})}
if('IntersectionObserver'in window){new IntersectionObserver(function(e){$('barra').classList.toggle('on',!e[0].isIntersecting);if(v.src){e[0].isIntersecting?v.play().catch(function(){}):v.pause()}},{threshold:.05}).observe($('capa'))}
})();
