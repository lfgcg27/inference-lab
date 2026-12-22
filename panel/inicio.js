"use strict";
const porId=id=>document.getElementById(id);
const opciones=[...document.querySelectorAll("[data-app]")];
function marcar(lista){
  for(const b of opciones)b.setAttribute("aria-pressed",lista.includes(b.dataset.app));
  const titulos=lista.map(k=>menuLab.nombres[k]).join(", ");
  porId("enter").href=menuLab.destino("comparar.html",lista);
  porId("enter").textContent=lista.length?"Continuar a mi estudio →":"Crear mi estudio →";
  porId("skipServices").hidden=!lista.length;
  porId("skipServices").href=menuLab.destino("comparar.html",[]);
  porId("selectionStatus").textContent=titulos||"Sin servicios seleccionados";
}
for(const boton of opciones)boton.onclick=()=>{
  boton.setAttribute("aria-pressed",boton.getAttribute("aria-pressed")!=="true");
  marcar(opciones.filter(b=>b.getAttribute("aria-pressed")==="true").map(b=>b.dataset.app));
};
function abrir(){
  const hash=location.hash;
  if(["#empate","#modelos","#laboratorio","#metodo"].includes(hash)){
    location.replace(menuLab.destino("explorar.html"+hash));return;
  }
  const ruta=hash.slice(1);
  const id=["servicios","ejemplo","reserva","factura"].includes(ruta)?ruta:
    ruta==="menu"||ruta==="inicio"?"home":"portico";
  for(const sec of document.querySelectorAll("main section"))sec.hidden=sec.id!==id;
  const lista=menuLab.leer();
  marcar(lista);
  porId("optionsLink").textContent=lista.length?"Mis servicios ("+lista.length+")":"Elegir servicios";
  porId("how").querySelector(".explain").textContent=lista.length>1?
    "Compara respuestas de "+lista.length+" servicios.":lista.length?
    "Usa respuestas guardadas o prueba "+menuLab.nombres[lista[0]]+".":"Compara dos modelos o dos ajustes del mismo modelo.";
  window.scrollTo(0,0);
  porId("main").focus({preventScroll:true});
}
function firma(){
  const grupo=porId("trazos");
  for(let i=0;i<100;i++){
    const a=i/99,b=Math.sin(a*6.28),d=Math.cos(a*3.14);
    const p=document.createElementNS("http://www.w3.org/2000/svg","path");
    p.setAttribute("d",`M-8 ${155+155*a} C 170 ${320-140*a}, 227 ${15+260*a}, 441 ${200+22*b} S 707 ${388-130*a}, 921 ${177+40*b} S 1208 ${12+202*a}, 1448 ${260+95*d}`);
    p.setAttribute("stroke-width",i%19===0?1.6:.8);
    p.setAttribute("opacity",i%19===0?.85:.22+.12*b);
    grupo.append(p);
    if(i%19===0){
      const halo=p.cloneNode();
      halo.setAttribute("filter","url(#bruma)");
      halo.setAttribute("stroke-width","8");
      halo.setAttribute("opacity",".45");
      grupo.prepend(halo);
    }
  }
}
// El recorrido lee las mismas respuestas y resultados de SQLite que las vistas detalladas.
function mostrarVuelta(segunda){
  const reto=estudio.reto;
  const datos=segunda?reto.repeticion_sol:reto.modelos["GPT-6.2 Sol"];
  const preguntas=Object.keys(reto.preguntas).sort();
  const panel=porId("roundGrid");
  panel.replaceChildren();
  for(const nivel of ["Medio","Alto"]){
    const errores=datos[nivel].errores;
    const linea=document.createElement("div");
    const nota=document.createElement("strong");
    nota.textContent=(preguntas.length-errores.length)+" / "+preguntas.length;
    linea.append("Esfuerzo "+nivel.toLowerCase(),nota);
    const marcas=document.createElement("div");
    marcas.className="marks";
    marcas.setAttribute("aria-label","Errores en "+(errores.join(", ")||"ninguna pregunta"));
    marcas.setAttribute("role","img");
    for(const id of preguntas){
      const fallo=errores.includes(id);
      const punto=document.createElement("span");
      punto.textContent=fallo?"×":"";
      punto.title=id+(fallo?" · Error":" · Acierto");
      marcas.append(punto);
    }
    panel.append(linea,marcas);
  }
  porId("roundSource").textContent="Codex · "+(segunda?"Segunda":"Primera")+" prueba · "+datos.Medio.fecha;
  porId("roundStory").textContent=segunda?
    "Al repetir las mismas preguntas, el esfuerzo alto acertó cuatro más que el medio. Dos intentos aún son pocos para recomendar un ajuste.":
    "Ambos ajustes acertaron 22 preguntas. Cada uno falló en dos que el otro resolvió.";
  porId("roundDetails").href=menuLab.destino(segunda?"explorar.html?vuelta=2#empate":"explorar.html#empate");
  porId("roundToggle").textContent=segunda?"Volver a la primera prueba":"Ver qué pasó al repetir";
  porId("roundToggle").onclick=()=>mostrarVuelta(!segunda);
}
function probarPedido(){
  porId("orderQuote").textContent="«"+piloto.mensajes.O06+"»";
  const botones=document.querySelectorAll("[data-choice]");
  for(const b of botones)b.onclick=()=>{
    for(const opcion of botones)opcion.setAttribute("aria-pressed",opcion===b);
    const acierto=b.dataset.choice===piloto.referencias.O06[3];
    porId("orderStory").textContent=(acierto?"Buena decisión. ":"La reserva sería prematura. ")+
      "«Si queda stock» exige comprobar las existencias. Los dos modelos enviaron este mensaje a revisión.";
  };
}
function probarFactura(simular){
  const caso=estudio.laboratorio;
  const pruebas=caso.ejemplos["GPT-6.2 Sol · Medio"].map(([id,v])=>[id,simular&&id===6?5:v]);
  const {detecciones,total}=corregirSQL(caso,pruebas);
  porId("billSource").textContent=simular?"Simulación · Factura 6 por 5 €":"Sol · Esfuerzo medio · Factura 6 por 0 €";
  porId("billCount").textContent=total+" de 6 fallos detectados";
  porId("faults").replaceChildren(...detecciones.map((ids,i)=>{
    const marca=document.createElement("span");
    marca.textContent="ABCDEF"[i]+(ids.length?" ✓":" ×");
    marca.classList.toggle("miss",!ids.length);
    return marca;
  }));
  porId("billStory").textContent=simular?
    "Con 5 € como importe esperado, descartamos esa prueba porque el cálculo es incorrecto. Dos fallos, B y F, pasan inadvertidos.":
    "Sol predijo 0 €. Sus tres pruebas detectaron los seis fallos. ¿Y si hubiera previsto cobrar 5 €?";
  porId("billToggle").textContent=simular?"Volver al resultado de Sol":"Simular una predicción de 5 €";
  porId("billToggle").onclick=()=>probarFactura(!simular);
}
firma();
mostrarVuelta(new URLSearchParams(location.search).get("vuelta")==="2");
probarPedido();
probarFactura(false);
abrir();
window.addEventListener("hashchange",abrir);
filamentos({inicio:"Ejemplos",ejemplo:"Misma nota, distintos errores",reserva:"Automatización de pedidos",factura:"Control de calidad SQL",bienvenida:"Bienvenida",servicios:"Elegir servicios"});
