// Headsville site: mobile nav + zoomable lightbox
(function(){
  var t=document.querySelector('.nav-toggle'),l=document.querySelector('.nav-links');
  if(t&&l){t.addEventListener('click',function(){var o=l.classList.toggle('open');t.setAttribute('aria-expanded',o)});}
  // gallery filters
  document.querySelectorAll('[data-filter-group]').forEach(function(bar){
    var target=document.getElementById(bar.getAttribute('data-filter-group'));
    bar.querySelectorAll('button').forEach(function(b){b.addEventListener('click',function(){
      bar.querySelectorAll('button').forEach(function(x){x.classList.remove('active')});b.classList.add('active');
      var f=b.getAttribute('data-filter');
      target.querySelectorAll('.g-item').forEach(function(it){it.style.display=(f==='all'||it.getAttribute('data-cat')===f)?'':'none'});
    })});
  });
})();
window.HLB=(function(){
  var ov,stage,img,cap,count,items=[],idx=0,s=1,x=0,y=0,fit=1,ptrs={},pinch0=null,drag=null;
  function build(){
    ov=document.createElement('div');ov.className='lb-overlay';ov.setAttribute('role','dialog');ov.setAttribute('aria-modal','true');
    ov.innerHTML='<div class="lb-bar"><span class="count"></span><button data-a="out" title="Zoom out" aria-label="Zoom out">−</button><button data-a="in" title="Zoom in" aria-label="Zoom in">+</button><button data-a="fit" title="Fit to screen" aria-label="Fit">⤢</button><a class="lbbtn" data-a="open" target="_blank" rel="noopener" title="Open full image">↗</a><button data-a="close" title="Close (Esc)" aria-label="Close">✕</button></div><div class="lb-stage"><img alt=""><button class="lb-prev" aria-label="Previous">‹</button><button class="lb-next" aria-label="Next">›</button></div><div class="lb-cap"></div>';
    document.body.appendChild(ov);stage=ov.querySelector('.lb-stage');img=stage.querySelector('img');cap=ov.querySelector('.lb-cap');count=ov.querySelector('.count');
    ov.querySelector('[data-a=close]').onclick=close;ov.querySelector('[data-a=in]').onclick=function(){zoomAt(1.5)};
    ov.querySelector('[data-a=out]').onclick=function(){zoomAt(1/1.5)};ov.querySelector('[data-a=fit]').onclick=reset;
    ov.querySelector('.lb-prev').onclick=function(e){e.stopPropagation();go(-1)};ov.querySelector('.lb-next').onclick=function(e){e.stopPropagation();go(1)};
    img.onload=reset;
    stage.addEventListener('wheel',function(e){e.preventDefault();var r=stage.getBoundingClientRect();zoomAt(e.deltaY<0?1.2:1/1.2,e.clientX-r.left,e.clientY-r.top)},{passive:false});
    stage.addEventListener('dblclick',function(e){var r=stage.getBoundingClientRect();zoomAt(2,e.clientX-r.left,e.clientY-r.top)});
    stage.addEventListener('pointerdown',function(e){if(e.target.tagName==='BUTTON')return;stage.setPointerCapture(e.pointerId);ptrs[e.pointerId]={x:e.clientX,y:e.clientY};
      var k=Object.keys(ptrs);if(k.length===1){drag={x:e.clientX,y:e.clientY,ox:x,oy:y};stage.classList.add('dragging')}
      if(k.length===2){var a=ptrs[k[0]],b=ptrs[k[1]];pinch0={d:Math.hypot(a.x-b.x,a.y-b.y),s:s,x:x,y:y,cx:(a.x+b.x)/2,cy:(a.y+b.y)/2};drag=null}});
    stage.addEventListener('pointermove',function(e){if(!ptrs[e.pointerId])return;ptrs[e.pointerId]={x:e.clientX,y:e.clientY};var k=Object.keys(ptrs);
      if(k.length===2&&pinch0){var a=ptrs[k[0]],b=ptrs[k[1]],d=Math.hypot(a.x-b.x,a.y-b.y),r=stage.getBoundingClientRect();var ns=Math.max(fit*0.5,Math.min(pinch0.s*d/pinch0.d,fit*20));
        var cx=pinch0.cx-r.left,cy=pinch0.cy-r.top;x=cx-(cx-pinch0.x)*ns/pinch0.s;y=cy-(cy-pinch0.y)*ns/pinch0.s;s=ns;apply()}
      else if(drag){x=drag.ox+e.clientX-drag.x;y=drag.oy+e.clientY-drag.y;apply()}});
    function up(e){delete ptrs[e.pointerId];if(Object.keys(ptrs).length<2)pinch0=null;if(!Object.keys(ptrs).length){drag=null;stage.classList.remove('dragging')}}
    stage.addEventListener('pointerup',up);stage.addEventListener('pointercancel',up);
    document.addEventListener('keydown',function(e){if(!ov.classList.contains('open'))return;if(e.key==='Escape')close();if(e.key==='ArrowRight')go(1);if(e.key==='ArrowLeft')go(-1);if(e.key==='+'||e.key==='=')zoomAt(1.5);if(e.key==='-')zoomAt(1/1.5)});
  }
  function apply(){img.style.transform='translate('+x+'px,'+y+'px) scale('+s+')';img.style.left='0';img.style.top='0'}
  function reset(){var r=stage.getBoundingClientRect(),w=img.naturalWidth||1,h=img.naturalHeight||1;fit=Math.min(r.width/w,r.height/h,1)*0.98;s=fit;x=(r.width-w*s)/2;y=(r.height-h*s)/2;apply()}
  function zoomAt(f,cx,cy){var r=stage.getBoundingClientRect();if(cx===undefined){cx=r.width/2;cy=r.height/2}var ns=Math.max(fit*0.5,Math.min(s*f,fit*20));x=cx-(cx-x)*ns/s;y=cy-(cy-y)*ns/s;s=ns;apply()}
  function show(){var it=items[idx];img.removeAttribute('src');img.src=it.href;img.alt=it.alt||'';cap.innerHTML=it.cap||'';count.textContent=(idx+1)+' / '+items.length;ov.querySelector('[data-a=open]').href=it.href;
    ov.querySelector('.lb-prev').style.display=ov.querySelector('.lb-next').style.display=items.length>1?'':'none'}
  function go(d){idx=(idx+d+items.length)%items.length;show()}
  function open(list,i){if(!ov)build();items=list;idx=i||0;ov.classList.add('open');document.documentElement.style.overflow='hidden';show()}
  function close(){ov.classList.remove('open');document.documentElement.style.overflow=''}
  function collect(a){var g=a.getAttribute('data-group')||'default';var all=[].slice.call(document.querySelectorAll('a.lb[data-group="'+g+'"]')).filter(function(n){return n.offsetParent!==null||n===a});
    return {list:all.map(function(n){var c=n.closest('figure');var tpl=n.parentNode.querySelector('template.cap');return{href:n.getAttribute('href'),alt:(n.querySelector('img')||{}).alt,cap:tpl?tpl.innerHTML:(c&&c.querySelector('figcaption')?c.querySelector('figcaption').innerHTML:'')}}),i:all.indexOf(a)}}
  document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a.lb');if(!a)return;e.preventDefault();var c=collect(a);open(c.list,c.i)});
  return {open:open};
})();
