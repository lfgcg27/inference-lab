"use strict";
// Solo se conservan los nombres elegidos en los enlaces locales de esta visita.
// No se deduce ningún permiso ni estado de cuenta de esta selección.
const menuLab=(()=>{
  const nombres={chatgpt:"ChatGPT",gemini:"Gemini",claude:"Claude"};
  let preferencia=null;
  function leer(){
    if(preferencia!==null)return preferencia;
    let valor=new URLSearchParams(location.search).get("servicios");
    const seleccion=Object.keys(nombres).filter(k=>(valor||"").split(",").includes(k));
    return seleccion;
  }
  function destino(ruta,seleccion=leer()){
    const url=new URL(ruta,location.href);
    if(seleccion.length)url.searchParams.set("servicios",seleccion.join(","));
    else url.searchParams.delete("servicios");
    return url.href;
  }
  const enlaces=new Map();
  for(const a of document.links){
    const ruta=a.getAttribute("href");
    if(!/^(index|comparar|explorar|parse-or-pause|informe-ronda|informe-regresion|informe-auditoria)\.html(#|$)/.test(ruta))continue;
    a.href=destino(ruta);
    enlaces.set(a,a.href);
  }
  function elegir(seleccion){
    preferencia=Object.keys(nombres).filter(k=>seleccion.includes(k));
    for(const [a,url] of enlaces){
      // Algunos botones de vuelta ya apuntan al estudio de esta pestaña.
      if(a.getAttribute("href").startsWith("#"))continue;
      a.href=destino(url);
    }
    // Al abrir desde archivo el navegador puede impedir cambiar la consulta.
    try{history.replaceState(history.state,"",destino(location.href))}catch{}
  }
  function volver(enlace,hayEstudio){
    const propio=hayEstudio||document.getElementById("estudioLocal");
    enlace.href=propio?"#inicio":destino("index.html");
    enlace.textContent=propio?"← Mi estudio":"← Portada";
  }
  return {nombres,leer,destino,volver,elegir};
})();
