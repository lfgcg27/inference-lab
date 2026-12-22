"use strict";
window.addEventListener("DOMContentLoaded",()=>{
 const series=Object.values(reto.modelos);
 const total=(s,n)=>Object.keys(reto.preguntas).length-s[n].errores.length;
 const aciertos=n=>series.reduce((a,s)=>a+total(s,n),0);
 $("med").textContent=aciertos("Medio");
 $("high").textContent=aciertos("Alto");
 $("gains").textContent=series.filter(s=>total(s,"Alto")>total(s,"Medio")).length+" de "+series.length+" modelos";

 const vueltas=[reto.modelos["GPT-6.2 Sol"],reto.repeticion_sol];
 const claves=Object.keys(reto.preguntas);
 const notas={
   X01:"El último número cuenta los grupos con la carga máxima. Medio obtuvo 30 y alto acertó los 31.",
   X03:"La caché registra cuatro aciertos. Medio contó cinco. Los demás valores coinciden.",
   Y01:"Hay 66 grupos válidos y 35 alcanzan la carga máxima. Medio se quedó a uno en ambos recuentos.",
   Y08:"El tercer total suma 10 + 10 + 14 + 7. Alto dio 41 y medio, 46."
 };
 function diferencia(serie,k){
   const [,enunciado,ref]=reto.preguntas[k];
   $("diffTitle").textContent=tarea(k)[0];
   $("diffTask").textContent=tarea(k)[1];
   $("diffPrompt").textContent=enunciado;
   if(serie===vueltas[0]){
     $("pair").value=k;
     $("pair").dispatchEvent(new Event("change"));
     $("diffText").textContent=$("reason").textContent;
   }else $("diffText").textContent=notas[k];
   $("diffRows").replaceChildren();
   $("allValues").replaceChildren();
   const fallo=[serie.Medio,serie.Alto].find(s=>estado(s,k)!=="yes").respuestas[k];
   const indice=ref.findIndex((v,i)=>fallo[i]!==v);
   const etiqueta=document.createElement("b");
   etiqueta.textContent=tarea(k)[2][indice]+" · "+k;
   $("diffRows").append(etiqueta);
   for(const n of ["Solución","Medio","Alto"]){
     const s=serie[n];
     const row=document.createElement("div"),nombre=document.createElement("span"),valor=document.createElement("samp");
     nombre.textContent=n;
     if(s){
       const ok=estado(s,k)==="yes";
       row.className=ok?"right":"wrong";
       nombre.textContent+=ok?" · 1 punto":" · 0 puntos";
     }
     const valores=s?s.respuestas[k]:ref;
     valor.textContent=valores[indice];
     const titulo=document.createElement("strong"),detalle=document.createElement("p");
     titulo.textContent=n;
     detalle.textContent=leerRespuesta(k,valores);
     $("allValues").append(titulo,detalle);
     row.append(nombre,valor);
     $("diffRows").append(row);
   }
   for(const b of $("differences").children)b.setAttribute("aria-pressed",b.dataset.id===k);
   for(const m of $("traces").querySelectorAll("i"))m.classList.toggle("chosen",m.dataset.id===k);
 }
 function traza(serie,nivel){
   const s=serie[nivel];
   const fila=document.createElement("div");
   fila.className="trace";
   const etiqueta=document.createElement("div");
   etiqueta.className="level";
   etiqueta.textContent=nivel;
   fila.append(etiqueta);
   for(const letra of ["X","Y"]){
     const bloque=document.createElement("span");
     bloque.setAttribute("aria-hidden","true");
     for(const k of claves.filter(id=>id.startsWith(letra))){
       const marca=document.createElement("i");
       marca.dataset.id=k;
       const error=estado(s,k)!=="yes";
       marca.title=k+(error?" · Error":" · Acierto");
       if(error){marca.className="miss";marca.textContent="×"}
       bloque.append(marca);
     }
     fila.append(bloque);
   }
   const nota=document.createElement("strong");
   nota.textContent=total(serie,nivel)+" / "+claves.length;
   fila.append(nota);
   return fila;
 }
 function mostrar(i){
   const serie=vueltas[i];
   $("returnRound").href=menuLab.destino(i===1?"index.html?vuelta=2#ejemplo":"index.html#ejemplo");
   $("pairing").querySelector("h1").textContent=i===0?"La misma nota, distintos errores":"El empate no se repitió";
   $("firstTurn").setAttribute("aria-pressed",i===0);
   $("secondTurn").setAttribute("aria-pressed",i===1);
   $("traces").replaceChildren(traza(serie,"Medio"),traza(serie,"Alto"));
   $("turnSummary").textContent=i===0?
     "Empataron a 22. Acertaron 20 preguntas en común. En las otras cuatro, cada nivel acertó dos que el otro falló.":
     "Con las mismas preguntas, alto acertó las 24 y medio falló cuatro. Los errores de medio cambiaron respecto a la primera vuelta.";
   $("differences").replaceChildren();
   const cambios=claves.filter(k=>estado(serie.Medio,k)!==estado(serie.Alto,k));
   for(const k of cambios){
     const boton=document.createElement("button");
     boton.dataset.id=k;
     boton.textContent=tarea(k)[0]+(cambios.some(id=>id!==k&&id.slice(1)===k.slice(1))?(k[0]==="X"?" · 1":" · 2"):"");
     boton.onclick=()=>diferencia(serie,k);
     $("differences").append(boton);
   }
   diferencia(serie,i===0?"X12":cambios[0]);
 }
 $("firstTurn").onclick=()=>mostrar(0);
 $("secondTurn").onclick=()=>mostrar(1);
 mostrar(new URLSearchParams(location.search).get("vuelta")==="2"?1:0);

 filamentos({inicio:"Explorar",metodo:"Método",empate:"El caso de Sol",modelos:"Resultados",laboratorio:"Laboratorio SQL"});
});
