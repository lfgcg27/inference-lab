"use strict";
function filamentos(titulos){
 const $=id=>document.getElementById(id);
 const scene=$("scene"),canvas=$("waves"),ctx=canvas.getContext("2d");
 const links=[...scene.querySelectorAll(".place")];
 const reduce=matchMedia("(prefers-reduced-motion: reduce)");
 let w,h,scale,paths=[],active=null,paused=reduce.matches,request=0,elapsed=0,last=0;
 const cache=document.createElement("canvas");
 const ink=cache.getContext("2d");
 const pos=el=>{
   const a=el.querySelector(".pin").getBoundingClientRect(),r=scene.getBoundingClientRect();
   return [a.left+a.width/2-r.left,a.top+a.height/2-r.top];
 };
 // Las curvas pasan por el centro de las cuatro entradas, también al cambiar de tamaño.
 function curva(a,b,c,d,pasos=70){
   const points=[];
   for(let j=0;j<=pasos;j++){
     const t=j/pasos,s=1-t;
     points.push(a.map((x,i)=>x*s*s*s+3*b[i]*s*s*t+3*c[i]*s*t*t+d[i]*t*t*t));
   }
   return points;
 }
 function rutas(){
   const [fin,met,caso,lab]=links.map(pos);
   const p=(x,y)=>[x*w,y*h],plus=(a,x,y)=>[a[0]+x*w,a[1]+y*h];
   if(w<=900){
     const ancho=w>560;
     return [
       curva(p(1.15,.18),p(.98,.28),plus(fin,.19,-.02),fin),
       curva(fin,plus(fin,-.25,.025),plus(met,-.13,-.055),met),
       curva(met,plus(met,.26,ancho?.07:.025),plus(caso,.73,-.074),caso),
       curva(caso,plus(caso,-.34,.04),plus(lab,-.13,-.035),lab),
       curva(lab,plus(lab,.4,.03),p(.83,.74),p(1.16,.94))
     ];
   }
   const centro=p(.56,.535);
   return [
     curva(p(-.14,.91),p(-.025,.8),plus(met,-.12,.025),met),
     curva(met,plus(met,.128,-.03),plus(caso,-.13,-.034),caso),
     curva(caso,plus(caso,.08,.019),plus(centro,-.055,.074),centro),
     curva(centro,plus(centro,.067,-.085),plus(fin,-.065,.024),fin),
     curva(fin,plus(fin,.12,-.042),p(.93,.5),p(1.16,.21)),
     curva(centro,plus(centro,.048,-.041),plus(lab,-.086,-.007),lab),
     curva(lab,plus(lab,.13,-.035),p(.97,.5),p(1.12,.33))
   ];
 }
 const palette=["#63ecd6","#ad92ff","#89c9ff","#ff9c6d"];
 function destino(e){
   if(e.target!==scene&&e.target!==$("home"))return null;
   const box=scene.getBoundingClientRect();
   const x=e.clientX-box.left,y=e.clientY-box.top;
   let min=w<=900?22:47,idx=-1,t=0;
   paths.forEach((path,j)=>path.forEach(([u,v],k)=>{
     const d=Math.hypot(u-x,v-y);
     if(d<min){min=d;idx=j;t=k/(path.length-1)}
   }));
   if(idx<0)return null;
   const ends=w<=900?[[0,0],[0,1],[1,2],[2,3],[3,3]]:[[1,1],[1,2],[2,2],[0,0],[0,0],[3,3],[3,3]];
   return links[ends[idx][t<.5?0:1]];
 }
 function destacar(link){
   if(link===active)return;
   active?.classList.remove("near");
   active=link;
   active?.classList.add("near");
   scene.style.cursor=active?"pointer":"";
   paint();
 }
 scene.addEventListener("pointermove",e=>{
   if(e.pointerType!=="touch")destacar(e.target.closest(".place")||destino(e));
 });
 scene.addEventListener("pointerleave",()=>destacar(null));
 scene.addEventListener("click",e=>destino(e)?.click());
 function dibujar(){
   if($("home").hidden)return;
   w=scene.clientWidth;h=scene.clientHeight;
   if(!w||!h)return;
   scale=Math.min(2,window.devicePixelRatio||1);
   canvas.width=cache.width=Math.round(w*scale);
   canvas.height=cache.height=Math.round(h*scale);
   ctx.setTransform(scale,0,0,scale,0,0);
   ink.setTransform(scale,0,0,scale,0,0);
   paths=rutas();
   const small=w<=900;
   const colores=small?[[2,2],[2,0],[0,1],[1,3],[3,3]]:[[0,0],[0,1],[1,1],[1,2],[2,2],[1,3],[3,3]];
   let seed=34167;
   const rnd=()=>((seed=(1664525*seed+1013904223)>>>0)/4294967296);
   ink.globalCompositeOperation="lighter";
   paths.forEach((path,j)=>{
     const [a,b]=colores[j];
     const [x0,y0]=path[0],[x1,y1]=path.at(-1);
     const gradient=ink.createLinearGradient(x0,y0,x1,y1);
     gradient.addColorStop(0,palette[a]);
     gradient.addColorStop(1,palette[b]);
     const thick=small?Math.min(48,w*.064):Math.min(125,w*.073);
     const width=thick*(small?[.76,.7,.96,.78,1][j]:[1.2,.83,.5,.9,.82,.81,1.12][j]);
     ink.strokeStyle=gradient;
     for(let k=0;k<path.length;k+=4){
       const [x,y]=path[k],r=width*1.6;
       const glow=ink.createRadialGradient(x,y,0,x,y,r);
       const color=palette[k<path.length*.5?a:b];
       glow.addColorStop(0,color+"0a");
       glow.addColorStop(.55,color+"03");
       glow.addColorStop(1,color+"00");
       ink.globalAlpha=.72;
       ink.fillStyle=glow;
       ink.fillRect(x-r,y-r,r*2,r*2);
     }
     for(let q=0;q<113;q++){
       const z=(q-56)/56,noise=rnd(),phase=q*.08+j*.85;
       ink.globalAlpha=(.048+noise*.155)*(q%5===0?1:.66);
       ink.lineWidth=.32+noise*.68;
       ink.beginPath();
       path.forEach(([x,y],i)=>{
         const t=i/(path.length-1),weight=Math.sin(Math.PI*t);
         const [nx,ny]=path[Math.min(path.length-1,i+1)],dx=nx-x,dy=ny-y,len=Math.hypot(dx,dy)||1;
         const form=.55*Math.sin(5.2*t+phase)+.39*z+.18*Math.sin(t*7.9+phase*.57)+.1*(noise-.5);
         const spread=width*form*weight;
         const px=x-dy/len*spread,py=y+dx/len*spread;
         ink.lineTo(px,py);
         if(rnd()<.086){
           ink.fillStyle=gradient;
           const size=rnd()*1.7+.35;
           ink.fillRect(px+(rnd()-.5)*width*.9,py+(rnd()-.5)*width*.82,size,size);
         }
       });
       ink.lineTo(x1,y1);ink.stroke();
     }
   });
   paint();
 }
 function paint(){
   if(!w||!h)return;
   ctx.clearRect(0,0,w,h);
   ctx.globalAlpha=1;
   ctx.globalCompositeOperation="source-over";
   ctx.drawImage(cache,0,0,w,h);
   ctx.globalCompositeOperation="lighter";
   const mobile=w<=900;
   const branch=mobile?[[0,1],[1,2],[2,3],[3,4]]:[[3,4],[0,1],[1,2],[5,6]];
   const chosen=links.indexOf(active);
   paths.forEach((path,j)=>{
     const hot=branch[chosen]?.includes(j);
     ctx.lineCap="round";
     ctx.strokeStyle="#ddf3ff";
     ctx.lineWidth=hot?1.8:1;
     const progress=(elapsed*.00021+j*.271)%1;
     for(let i=0;i<5;i++){
       const t=(progress+i*.2)%1,k=t*(path.length-1);
       const index=Math.floor(k);
       const [x,y]=path[index],[u,v]=path[index+1];
       const sx=x+(u-x)*(k-index),sy=y+(v-y)*(k-index);
       ctx.globalAlpha=(hot?.93:.61)*Math.sin(t*Math.PI);
       ctx.fillStyle="#e1efff";
       ctx.beginPath();ctx.arc(sx,sy,hot?2.45:1.55,0,Math.PI*2);ctx.fill();
       if(hot){
         ctx.beginPath();ctx.globalAlpha*=.7;
         for(let m=Math.max(0,index-4);m<=index;m++)ctx.lineTo(...path[m]);
         ctx.lineTo(sx,sy);ctx.stroke();
       }
     }
   });
   if(active){
     const [x,y]=pos(active),color=getComputedStyle(active).getPropertyValue("--tint").trim();
     const g=ctx.createRadialGradient(x,y,0,x,y,Math.min(w*.16,155));
     g.addColorStop(0,color+"60");g.addColorStop(1,color+"00");
     ctx.fillStyle=g;ctx.globalAlpha=1;ctx.fillRect(x-160,y-160,320,320);
   }
 }
 function frame(t){
   request=0;
   if(paused||document.hidden||$("home").hidden)return;
   if(t-last>33){elapsed+=Math.min(t-last,70);last=t;paint()}
   iniciar();
 }
 function iniciar(){
   if(!request&&!paused&&!document.hidden&&!$("home").hidden)request=requestAnimationFrame(frame);
 }
 function movimiento(p){
   paused=p;
   const label=p?"Activar movimiento":"Pausar movimiento";
   $("still").title=label;
   $("still").setAttribute("aria-label",label);
   $("still").innerHTML='<svg aria-hidden="true" viewBox="0 0 20 20" fill="currentColor"><path d="'+(p?"M5 3V17L17 10Z":"M5 4H8V16H5ZM12 4H15V16H12Z")+'"/></svg>';
   iniciar();
 }
 let origen=null,desplazamiento=0;
 for(const link of links){
   link.addEventListener("click",()=>{origen=link;desplazamiento=window.scrollY});
   for(const event of ["pointerenter","focus"])link.addEventListener(event,()=>destacar(link));
   for(const event of ["pointerleave","blur"])link.addEventListener(event,()=>destacar(null));
 }
 $("still").onclick=()=>movimiento(!paused);
 reduce.onchange=e=>movimiento(e.matches);
 document.addEventListener("visibilitychange",iniciar);
 new ResizeObserver(dibujar).observe(scene);
 function paginaActual(){
   const vista=document.querySelector("main section:not([hidden])").dataset.vista;
   document.title=titulos[vista]+" · Inference Lab";
   destacar(null);
   if(vista==="inicio"){
     dibujar();iniciar();
     if(origen){
       window.scrollTo(0,desplazamiento);
       origen.focus({preventScroll:true});
       origen=null;
     }
   }
 }
 window.addEventListener("hashchange",paginaActual);
 movimiento(paused);
 paginaActual();
}
