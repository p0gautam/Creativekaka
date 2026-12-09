(()=>{
 const section=document.querySelector('.commercial-reel');if(!section)return;
 const viewport=section.querySelector('.reel-window'),track=section.querySelector('.reel-track'),group=section.querySelector('.reel-group'),toggle=section.querySelector('.reel-toggle');
 const clone=group.cloneNode(true);clone.setAttribute('aria-hidden','true');track.append(clone);
 const reduced=matchMedia('(prefers-reduced-motion: reduce)');let paused=reduced.matches,hover=false,visible=false,last=0,frame=0,carry=0;
 const label=()=>{toggle.textContent=paused?'Resume motion':'Pause motion';toggle.setAttribute('aria-pressed',String(paused));};label();
 const normalize=()=>{const w=group.getBoundingClientRect().width;if(w&&viewport.scrollLeft>=w)viewport.scrollLeft-=w;};
 const step=t=>{if(last&&!paused&&!hover&&visible&&!document.hidden){carry+=Math.min(t-last,50)*.028;const pixels=Math.floor(carry);if(pixels){viewport.scrollLeft+=pixels;carry-=pixels;normalize();}}last=t;frame=requestAnimationFrame(step);};frame=requestAnimationFrame(step);
 toggle.addEventListener('click',()=>{paused=!paused;label();});
 viewport.addEventListener('mouseenter',()=>hover=true);viewport.addEventListener('mouseleave',()=>hover=false);
 viewport.addEventListener('pointerdown',()=>{paused=true;label();});
 viewport.addEventListener('focusin',()=>hover=true);viewport.addEventListener('focusout',()=>hover=false);
 const move=direction=>{paused=true;label();const width=group.getBoundingClientRect().width;if(direction<0&&viewport.scrollLeft<1)viewport.scrollLeft=width;viewport.scrollLeft+=direction*Math.min(viewport.clientWidth*.7,500);normalize();};
 section.querySelector('.reel-prev').addEventListener('click',()=>move(-1));section.querySelector('.reel-next').addEventListener('click',()=>move(1));
 viewport.addEventListener('keydown',e=>{if(e.key==='ArrowLeft'||e.key==='ArrowRight'){e.preventDefault();move(e.key==='ArrowLeft'?-1:1);}});
 viewport.addEventListener('scroll',normalize,{passive:true});reduced.addEventListener('change',e=>{paused=e.matches;label();});
 new IntersectionObserver(([entry])=>{visible=entry.isIntersecting;last=0;}).observe(section);
 window.addEventListener('pagehide',()=>cancelAnimationFrame(frame));
})();
