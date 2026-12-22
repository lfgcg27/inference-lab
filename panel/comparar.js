"use strict";
const $=id=>document.getElementById(id);
const {preguntas,modelos,version,reglas}=estudio.reto;
const ids=Object.keys(preguntas);
const areas={razonamiento:"Razonamiento",datos:"Datos",python:"Python",
  instrucciones:"Instrucciones",extraccion:"Extracción",planificacion:"Planificación"};
const campos=["proveedor","modelo","esfuerzo","canal","fecha"];
const formato="inference-lab/reto-1";
const archivos=new Map();
for(const [modelo,grupo] of Object.entries(modelos)){
  for(const [esfuerzo,d] of Object.entries(grupo)){
    archivos.set(d.carpeta,{modelo,esfuerzo,proveedor:"OpenAI",canal:"Codex",fecha:d.fecha,datos:d});
  }
}

function exigir(ok,msg){if(!ok)throw new Error(msg)}
function nodo(tag,texto,clase=""){
  const el=document.createElement(tag);
  el.textContent=texto;
  el.className=clase;
  return el;
}

// JSON.parse conserva solo la última clave repetida y convierte 1.0 en 1.
// Comprobamos ambas condiciones antes de admitir entregas.
function objeto(texto,pedidos=false){
  exigir(typeof texto==="string","Se esperaba texto JSON.");
  let dato;
  try{dato=JSON.parse(texto.trim())}catch{throw new Error("Copia solo el texto desde la primera { hasta la última }, sin explicaciones ni marcas de código.")}
  exigir(dato && typeof dato==="object" && !Array.isArray(dato),"La respuesta debe empezar por { y terminar en }.");
  const sinTextos=s=>s.replace(/"(?:[^"\\]|\\.)*"/g,'""');
  const limpio=sinTextos(texto);
  const claves=s=>(s.match(/:/g)||[]).length;
  exigir(claves(limpio)===claves(sinTextos(JSON.stringify(dato))),"Hay claves JSON duplicadas.");
  if (/[.eE]/.test(limpio.replace(/true|false/g,""))) {
    exigir(pedidos,"Los números deben ser enteros sin decimales ni exponentes.");
    // JSON.parse convierte 4.0 en 4. Marcar esos campos como inválidos solo
    // en la copia de cálculo. La entrega original se guarda sin modificar.
    const tokens=/"(?:[^"\\]|\\.)*"|-?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?/g;
    dato=JSON.parse(texto.trim().replace(tokens,t=>{
      if(t.startsWith('"')||!/[.eE]/.test(t))return t;
      exigir(Number.isFinite(Number(t)),"El número está fuera de rango.");
      return "false";
    }));
  }
  return dato;
}
function valorValido(v){
  return v===null || typeof v==="string" || Number.isSafeInteger(v) ||
         (Array.isArray(v)&&v.every(valorValido));
}
const actual="inference-lab/reto-2", corrector="exacto-2";
const medidas=["duracion_ms","tokens_entrada","tokens_salida","coste_usd"];
const situaciones={recibido:"Recibí la respuesta",proveedor:"El servicio dio un error",tiempo:"Se agotó el tiempo",formato:"La respuesta llegó vacía o ilegible",no_enviado:"No envié las preguntas"};
const camposExactos=(obj,lista)=>obj && !Array.isArray(obj) && typeof obj==="object" &&
  Object.keys(obj).length===lista.length && lista.every(k=>Object.hasOwn(obj,k));

async function huella(datos){
  const texto=JSON.stringify(datos,(_,v)=>v && typeof v==="object" && !Array.isArray(v)
    ?Object.fromEntries(Object.keys(v).sort().map(k=>[k,v[k]])):v);
  exigir(globalThis.crypto?.subtle,"Abre la demo local en un navegador con Web Crypto.");
  const digest=await crypto.subtle.digest("SHA-256",new TextEncoder().encode(texto));
  return Array.from(new Uint8Array(digest),n=>n.toString(16).padStart(2,"0")).join("");
}

function migrar(s){
  const base={vuelta:1,formularios:{X:"recibido",Y:"recibido"},
    medidas:Object.fromEntries(medidas.map(k=>[k,null]))};
  if(camposExactos(s,["archivo"])){
    const a=archivos.get(s.archivo);
    exigir(a,"El registro histórico no existe.");
    const respuestas=Object.fromEntries(ids.filter(k=>!a.datos.ausentes.includes(k)).map(k=>[k,a.datos.respuestas[k]]));
    const meta=Object.fromEntries(campos.map(k=>[k,a[k]]));
    return {...base,...s,...meta,entregas:[JSON.stringify(respuestas)]};
  }
  exigir(camposExactos(s,[...campos,"entregas"]),"Revisa los campos de la configuración.");
  return {...base,...s,archivo:null};
}

function leerSerie(s,claves,bloques,archivoRepetible=false){
  const origen=s && Object.hasOwn(s,"captura")?["captura"]:[];
  exigir(!origen.length || (s.archivo===null && ["chatgpt","gemini","simulada"].includes(s.captura)),"Origen inválido.");
  exigir(camposExactos(s,[...campos,...origen,"vuelta","archivo","formularios","medidas","entregas"]),"Campos de ejecución inválidos.");
  const meta={};
  for(const k of campos){
    exigir(typeof s[k]==="string" && s[k].trim() && [...s[k].trim()].length<=100,"Revisa el campo "+k+".");
    meta[k]=s[k].trim();
  }
  const fecha=new Date(meta.fecha+"T00:00:00Z");
  exigir(!isNaN(fecha)&&fecha.toISOString().slice(0,10)===meta.fecha&&fecha.getUTCFullYear()>0,"Fecha inválida.");
  exigir(Number.isSafeInteger(s.vuelta)&&s.vuelta>0,"Usa una vuelta entera positiva.");
  exigir(s.archivo===null || (typeof s.archivo==="string" && s.archivo.trim() &&
    [...s.archivo].length<=100 && (archivoRepetible||s.vuelta===1)),"Identificador de archivo inválido.");
  exigir(camposExactos(s.formularios,bloques) && Object.values(s.formularios).every(
    v=>typeof v==="string"&&Object.hasOwn(situaciones,v)),"Estado de formulario inválido.");
  exigir(camposExactos(s.medidas,medidas),"Medidas inválidas.");
  for(const [k,v] of Object.entries(s.medidas)){
    if(v===null)continue;
    exigir(k==="coste_usd"?typeof v==="string"&&/^[0-9]+(?:\.[0-9]+)?$/.test(v):
      Number.isSafeInteger(v)&&v>=0,"Revisa la medida "+k+".");
  }
  const disponibles=claves.filter(k=>s.formularios[k[0]]==="recibido");
  exigir(Array.isArray(s.entregas) && (disponibles.length?s.entregas.length>=1&&s.entregas.length<=2:s.entregas.length===0),
    disponibles.length?"Añade la entrega recibida. Si el formulario falló, indica su estado.":"Retira las respuestas de los formularios fallidos.");
  const respuestas=Object.create(null);
  const pedidos=bloques.length===1 && bloques[0]==="O" && s.archivo===null;
  for(const texto of s.entregas){
    for(const [k,v] of Object.entries(objeto(texto,pedidos))){
      exigir(disponibles.includes(k),"Identificador ajeno a la prueba o de un formulario fallido: "+k);
      exigir(!Object.hasOwn(respuestas,k),"Identificador repetido: "+k);
      exigir(pedidos||valorValido(v),k+" debe contener enteros seguros, textos, listas o null.");
      respuestas[k]=v;
    }
  }
  return {meta,disponibles,respuestas};
}

function desglosar(s){
  const {meta,disponibles,respuestas}=leerSerie(s,ids,["X","Y"]);
  const estados={};
  for(const k of ids){
    const v=respuestas[k];
    estados[k]=!disponibles.includes(k)?"sin_evaluar":v===undefined?"ausente":
      JSON.stringify(v)===JSON.stringify(preguntas[k][2])?"acierto":v===null?"nulo":"error";
  }
  const formularios_sin_claves=["X","Y"].filter(letra=>s.formularios[letra]==="recibido" &&
    !Object.keys(respuestas).some(k=>k.startsWith(letra)));
  const criterio_vacios=s.archivo===null?"por_estado":"historico_codex";
  return {...s,...meta,origen:s.archivo===null?(s.captura||"manual"):"archivo",
    estados,respuestas,criterio_vacios,formularios_sin_claves};
}
function respondida(estado){return estado==="acierto"||estado==="error"}
function omite(e){return e==="ausente"||e==="nulo"}
function resumen(f,lista){
  const estados=lista.map(k=>f.estados[k]).filter(e=>e!=="sin_evaluar");
  const aciertos=estados.filter(e=>e==="acierto").length;
  const omisiones=estados.filter(omite).length;
  return {aciertos,omisiones,errores:estados.length-aciertos-omisiones,evaluadas:estados.length};
}
function evaluar(datos){
  exigir([formato,actual].includes(datos.formato)&&datos.version===version,"El estudio no corresponde a esta versión de Reto.");
  exigir(Array.isArray(datos.series)&&datos.series.length>=2,"Añade una segunda opción para poder comparar.");
  const usadas=new Set();
  const filas=datos.series.map((s,i)=>{
    try{
      const f=desglosar(datos.formato===formato?migrar(s):s);
      const clave=JSON.stringify([...campos,"vuelta"].map(k=>f[k]));
      exigir(!usadas.has(clave),"Ya elegiste ese modelo con el mismo esfuerzo. Elige otro nivel o cambia el número de intento si has repetido la prueba.");
      usadas.add(clave);
      return {...f,...resumen(f,ids)};
    }catch(error){throw new Error("Opción "+(i+1)+" · "+error.message)}
  });
  const comparables=ids.filter(k=>filas.filter(f=>f.estados[k]!=="sin_evaluar").length>=2);
  const contestadas=ids.filter(k=>filas.filter(f=>respondida(f.estados[k])).length>=2);
  const cambiosContestados=contestadas.filter(k=>{
    const estados=filas.map(f=>f.estados[k]);
    return estados.includes("acierto")&&estados.includes("error");
  });
  const omisiones=filas.reduce((a,f)=>a+f.omisiones,0);
  const sinEvaluar=filas.reduce((a,f)=>a+ids.length-f.evaluadas,0);
  return {filas,comparables,contestadas,cambiosContestados,omisiones,sinEvaluar};
}

// Preparación local. Ningún texto importado se interpreta como HTML o código.
function descargar(nombre,texto){
  const url=URL.createObjectURL(new Blob([texto],{type:nombre.endsWith(".json")?"application/json":"text/plain;charset=utf-8"}));
  const link=document.createElement("a");
  link.download=nombre;link.href=url;link.click();
  setTimeout(()=>URL.revokeObjectURL(url),2000);
}
function cuestionario(form){
  return reglas+"\n\n"+ids.filter(k=>k.startsWith(form)).map(k=>k+"\n"+preguntas[k][1]).join("\n\n")+"\n";
}
for(const [id,[nombre]] of Object.entries(tareas).sort()){
  $("taskPreview").add(new Option(nombre,id));
}
$("taskPreview").value="11";
$("taskPreview").onchange=()=>{
  const id=$("taskPreview").value;
  $("taskSummary").textContent=tareas[id][1];
  $("invoiceExample").hidden=id!=="11";
  for(const letra of ["X","Y"])$("sample"+letra).textContent=preguntas[letra+id][1];
};
$("taskPreview").onchange();

const chats={ChatGPT:"OpenAI",Gemini:"Google",Claude:"Anthropic",Otro:"Desconocida"};
const parte=l=>l==="X"?"primera":"segunda";
function prepararParte(f,l){
  const paso=$("step").content.firstElementChild.cloneNode(true);
  const q=sel=>paso.querySelector(sel);
  q("h3").textContent=l==="X"?"1. Primera conversación":"2. Segunda conversación";
  q(".instruction").textContent=l==="X"?"Abre un chat nuevo. Pega las 12 preguntas y envíalas sin activar herramientas.":"Abre otro chat con el mismo modelo. Envía las otras 12 preguntas.";
  q(".paste span").textContent="Pega aquí la respuesta del chat";
  const boton=q(".copyPart");
  boton.textContent=l==="X"?"Copiar primer mensaje":"Copiar segundo mensaje";
  boton.onclick=async()=>{
    try{
      await navigator.clipboard.writeText(cuestionario(l));
      q(".copyState").textContent="Listo. Pégalas en un chat nuevo.";
    }catch{q(".copyState").textContent="El navegador impidió copiar. Descarga el texto y copia su contenido."}
  };
  q(".downloadPart").onclick=()=>descargar(l+".txt",cuestionario(l));
  q("textarea").name="respuesta"+l;
  const select=q("select");
  select.name=l;
  for(const [k,v] of Object.entries(situaciones))select.add(new Option(v,k));
  f.querySelector(".steps").append(paso);
}
function comprobarPartes(f,exigirAmbas=false){
  const pasos=[...f.querySelectorAll(".step")];
  const entradas=pasos.map(p=>p.querySelector("textarea").value.trim());
  const claves=new Set();
  const vacias=new Set();
  let error="";
  pasos.forEach((p,i)=>{
    const info=p.querySelector(".check");
    info.textContent="";
    if(!entradas[i])return;
    try{
      const valores=objeto(entradas[i]);
      if(!Object.keys(valores).length)vacias.add(i);
      for(const k of Object.keys(valores)){
        exigir(ids.includes(k),"No encuentro "+k+" entre las preguntas. Copia la respuesta del chat, sin explicaciones.");
        exigir(!claves.has(k),"La respuesta "+k+" aparece dos veces. Si ya pegaste las dos partes juntas, deja el otro cuadro vacío.");
        claves.add(k);
      }
    }catch(e){
      info.textContent=e.message;
      info.className="check incident";
      error||=e.message;
    }
  });
  const unidas=entradas.filter(Boolean).length===1 && ["X","Y"].every(l=>[...claves].some(k=>k[0]===l));
  const guardadas=pasos.every(p=>{
    const t=p.querySelector("textarea"),sel=p.querySelector("select");
    return t.value===t.original.replace(/\r\n?/g,"\n") && sel.original===sel.value;
  }) && entradas.some(Boolean);
  pasos.forEach((p,i)=>{
    const info=p.querySelector(".check"),selector=p.querySelector("select"),l=selector.name;
    if(info.textContent)return;
    const n=[...claves].filter(k=>k.startsWith(l)).length;
    const recibida=selector.value==="recibido";
    // Los identificadores distinguen X de Y aunque se inviertan las casillas.
    // Solo un objeto vacío explícito puede declarar una parte entera en blanco.
    const enBlanco=vacias.has(i)||(vacias.size>0&&entradas.every(Boolean));
    const falta=recibida&&!n&&!enBlanco&&!guardadas;
    const mensaje="Falta la "+parte(l)+" respuesta. Pégala o abre «¿Falta esta respuesta?» y elige el motivo.";
    info.className="check";
    if(!recibida){
      info.textContent=n?"Hay respuestas para esta parte. Revisa el motivo indicado.":"Esta parte queda fuera de la nota.";
      if(n)error||=info.textContent;
    }else if(!falta){
      info.textContent=(unidas?"Ambas partes en un solo texto. ":"")+n+" de 12 preguntas identificadas."+(n<12?" Las que falten suman cero.":"");
    }else if(exigirAmbas){info.textContent=mensaje;info.className="check incident";error||=mensaje}
  });
  if(exigirAmbas)exigir(!error,error);
}

function numerar(){
  mostrarOrigen();
  const lista=[...$("entries").children];
  $("repeats").replaceChildren();
  lista.forEach((f,i)=>{
    avanzada.cobertura(f);
    f.querySelector("legend").textContent="Opción "+(i+1);
    const b=f.querySelector(".del");
    b.hidden=lista.length<=1;
    b.disabled=b.hidden;
    const repetir=nodo("button","Opción "+(i+1));
    repetir.onclick=()=>f.querySelector(".repeat").click();
    $("repeats").append(repetir);
    b.setAttribute("aria-label","Quitar configuración "+(i+1));
  });
}
// Solo en memoria. Detecta cambios incluso si se oculta la opción manual.
function estadoManual(f){
  const campos=f.querySelectorAll(".custom input:not([type=file]),.custom select,.custom textarea");
  return JSON.stringify(Array.from(campos,c=>c.value));
}

function agregar(s={}){
  const f=$("entry").content.firstElementChild.cloneNode(true);
  const q=sel=>f.querySelector(sel);
  const modelo=q(".model"),nivel=q(".level");
  for(const l of ["X","Y"])prepararParte(f,l);
  const copia=(s.archivo || s.captura) && s.entregas;
  const historico=copia?null:archivos.get(s.archivo);
  if(copia){
    f.registro=s;
    modelo.add(new Option("Guardada · "+s.modelo+" · "+s.esfuerzo,"copia"));
  }
  for(const m of Object.keys(modelos))modelo.add(new Option(m,m));
  function niveles(){
    const anterior=nivel.value;
    nivel.replaceChildren();
    for(const n of Object.keys(modelos[modelo.value]))nivel.add(new Option(n,n));
    if(Object.hasOwn(modelos[modelo.value],anterior))nivel.value=anterior;
  }
  modelo.add(new Option("Pegar respuestas de otro chat…","manual"));
  modelo.onchange=()=>{
    const archivo=Object.hasOwn(modelos,modelo.value);
    q(".arch").hidden=!archivo;
    q(".custom").hidden=modelo.value!=="manual";
    if(archivo)niveles();
    if(f.isConnected){mostrarOrigen();avanzada.cobertura(f)}
    q(".repeat").hidden=archivo;
    $("error13").textContent="";
  };
  nivel.onchange=()=>avanzada.cobertura(f);
  modelo.value=copia?"copia":historico?historico.modelo:"manual";
  modelo.onchange();
  if(historico)nivel.value=historico.esfuerzo;
  // La copia guardada no se edita al cambiar a entrada manual.
  if(copia)s={};
  const chat=q(".chat");
  chat.value=Object.keys(chats).find(c=>s.canal===c+" · Chat")||(s.proveedor?"Otro":"ChatGPT");
  chat.onchange=()=>{
    q("[name=proveedor]").value=chats[chat.value];
    q("[name=canal]").value=chat.value==="Otro"?"Chat":chat.value+" · Chat";
  };
  chat.onchange();
  const hoy=new Date();
  for(const k of campos){
    const campo=f.querySelector("[name="+k+"]");
    if(s[k])campo.value=s[k];
    else if(k==="fecha")campo.valueAsDate=new Date(Date.UTC(hoy.getFullYear(),hoy.getMonth(),hoy.getDate()));
  }
  for(const letra of ["X","Y"]){
    const select=q("[name="+letra+"]");
    select.value=s.formularios?.[letra]||"recibido";
    select.original=s.formularios?.[letra];
    select.closest("details").open=select.value!=="recibido";
    select.onchange=()=>comprobarPartes(f);
  }
  q("[name=vuelta]").value=s.vuelta??1;
  for(const k of medidas)q("[name="+k+"]").value=s.medidas?.[k]??"";
  q(".tracking").open=s.vuelta>1;
  q(".repeat").onclick=()=>{
    try{
      const base=recoger(f,true);
      const vueltas=[...$("entries").children].map(el=>{
        try{return recoger(el,true)}catch{return null}
      }).filter(r=>r && campos.every(k=>r[k]===base[k])).map(r=>r.vuelta);
      const datos=Object.fromEntries(campos.map(k=>[k,base[k]]));
      const nuevo=agregar({...datos,vuelta:Math.max(...vueltas)+1});
      numerar();
      nuevo.querySelector("[name=modelo]").focus({preventScroll:true});
      nuevo.scrollIntoView({block:"start"});
      $("error13").textContent="";
    }catch(error){avisar(error)}
  };
  const boxes=f.querySelectorAll("textarea");
  for(const box of boxes)box.oninput=()=>comprobarPartes(f);
  function rellenar(textos){
    boxes.forEach((box,i)=>{
      box.original=textos[i]||"";
      box.value=box.original;
    });
    comprobarPartes(f);
  }
  rellenar(s.entregas||[]);
  f.manualInicial=estadoManual(f);
  q(".del").onclick=()=>{f.remove();numerar();$("error13").textContent=""};
  q(".upload").onclick=()=>q(".files13").click();
  q(".files13").onchange=async e=>{
    const files=[...e.target.files];
    e.target.value="";
    if(!files.length)return;
    try{
      exigir(files.length<=2,"Selecciona uno o dos archivos.");
      f.setAttribute("aria-busy","true");
      const textos=await Promise.all(files.map(file=>file.text()));
      textos.forEach(t=>objeto(t));
      for(const select of f.querySelectorAll(".step select"))select.original=undefined;
      rellenar(textos);
      q(".notice").textContent=files.map(x=>x.name).join(" · ");
    }catch(err){q(".notice").textContent=err.message+" Se conservan las entradas anteriores."}
    finally{f.removeAttribute("aria-busy")}
  };
  $("entries").append(f);
  return f;
}
function recoger(f,soloAjustes=false){
  const val=sel=>f.querySelector(sel).value.trim();
  if(val(".model")==="copia")return f.registro;
  if(val(".model")!=="manual"){
    return migrar({archivo:modelos[val(".model")][val(".level")].carpeta});
  }
  const s=Object.fromEntries(campos.map(k=>[k,val("[name="+k+"]")]));
  if(!soloAjustes)comprobarPartes(f,true);
  s.modelo||=(val(".chat")==="Otro"?"Chat":val(".chat"))+" · Versión desconocida";
  s.esfuerzo||="Sin especificar";
  s.archivo=null;
  const campo=k=>val("[name="+k+"]");
  s.vuelta=Number(campo("vuelta"));
  s.formularios={X:campo("X"),Y:campo("Y")};
  s.medidas={};
  for(const k of medidas){
    const v=campo(k);
    if(k!=="coste_usd" && v)exigir(/^[0-9]+$/.test(v),"Usa enteros no negativos para el tiempo y los tokens.");
    s.medidas[k]=!v?null:k==="coste_usd"?v.replace(",","."):Number(v);
  }
  // El navegador normaliza los saltos de línea de los controles de texto.
  s.entregas=[...f.querySelectorAll("textarea")].map(b=>
    b.value===b.original.replace(/\r\n?/g,"\n")?b.original:b.value).filter(t=>t.trim());
  return s;
}
agregar({archivo:modelos["GPT-6.2 Sol"].Medio.carpeta});
agregar({archivo:modelos["GPT-6.2 Sol"].Alto.carpeta});
numerar();
avanzada.inicio();
$("addRun").onclick=()=>{
  const usados=[...$("entries").children].map(el=>{
    try{return recoger(el,true).archivo}catch{return null}
  });
  const libre=[...archivos.keys()].find(id=>!usados.includes(id));
  if(!libre)return avisar(new Error("Ya tienes los 27 ejemplos guardados. Puedes añadir otro chat al final de la página."));
  const f=agregar({archivo:libre});
  numerar();
  f.querySelector(".model").focus();
};
for(const [id,chat] of [["GPT","ChatGPT"],["Gemini","Gemini"],["Claude","Claude"],["Other","Otro"]]){
  $("add"+id).onclick=()=>{
    const f=agregar({proveedor:chats[chat],canal:chat==="Otro"?"Chat":chat+" · Chat"});
    numerar();
    $("protocol").open=false;
    f.querySelector(".chat").focus({preventScroll:true});
    f.scrollIntoView({block:"start"});
  };
}

function mostrarOrigen(){
  const locales=[...$("entries").children].every(f=>f.querySelector(".model").value!=="manual");
  $("optionsTitle").textContent=locales?"Respuestas guardadas":"Respuestas que vas a comparar";
  $("modeHint").textContent=locales?"Informe instantáneo · Sin envíos":"Corrección local · Sin envíos";
}
function prepararServicios(){
  const box=$("serviceBox");
  if(!box)return; // En un informe portátil solo se navega dentro del informe.
  let lista=menuLab.leer();
  const chat={chatgpt:"GPT",gemini:"Gemini",claude:"Claude"};
  const barra=nodo("div","","serviciosBar");
  const texto=nodo("div","","formas");
  const cambiar=nodo("button","");
  cambiar.type="button";
  cambiar.id="cambiarServicios";
  const editor=nodo("fieldset","","serviceChoices");
  editor.id="elegirServicios";
  editor.hidden=true;
  cambiar.setAttribute("aria-controls",editor.id);
  editor.append(nodo("legend","¿Qué servicios quieres tener a mano?"));
  for(const [id,nombre] of Object.entries(menuLab.nombres)){
    const etiqueta=nodo("label","");
    const opcion=document.createElement("input");
    opcion.type="checkbox";
    opcion.name="servicios";
    opcion.value=id;
    etiqueta.append(opcion," "+nombre);
    editor.append(etiqueta);
  }
  const aplicar=nodo("button","Aplicar");
  aplicar.id="aplicarServicios";
  aplicar.type="button";
  editor.append(aplicar,nodo("p","Elige uno, varios o ninguno. Solo cambian los accesos. Tu estudio sigue abierto y no se envían preguntas."));
  function editar(abierto){
    editor.hidden=!abierto;
    cambiar.setAttribute("aria-expanded",abierto);
    cambiar.textContent=abierto?"Cancelar":lista.length?"Cambiar servicios":"Traer respuestas de mis chats";
    if(abierto){
      ver("");
      for(const op of editor.querySelectorAll("input"))op.checked=lista.includes(op.value);
      editor.querySelector("input").focus();
    }
  }
  cambiar.onclick=()=>editar(editor.hidden);
  aplicar.onclick=()=>{
    lista=Array.from(editor.querySelectorAll("input:checked"),op=>op.value);
    menuLab.elegir(lista);
    poblar();
    editar(false);
    cambiar.focus();
  };
  box.append(barra,editor,texto);
  editar(false);
  box.hidden=false;
  let actualServicio="";
  function ver(id){
    actualServicio=id;
    for(const b of barra.querySelectorAll("button[data-id]"))b.setAttribute("aria-expanded",id===b.dataset.id);
    texto.replaceChildren();
    texto.hidden=!id;
    if(!id)return;
    const nombre=menuLab.nombres[id];
    texto.append(nodo("p","Copia los dos mensajes en chats nuevos de "+nombre+" y pega cada respuesta en su casilla. Este acceso no inicia sesión."));
    const manual=nodo("button","Añadir respuestas de "+nombre,"link13");
    manual.onclick=()=>{$("add"+chat[id]).click();ver("")};
    texto.append(manual);
  }
  function poblar(){
    barra.replaceChildren();
    if(lista.length)barra.append(nodo("span","Prueba nueva"));
    for(const id of lista){
      const b=nodo("button",menuLab.nombres[id]);
      b.dataset.id=id;
      b.onclick=()=>{editar(false);ver(actualServicio===id?"":id)};
      barra.append(b);
    }
    barra.append(cambiar);
    ver(actualServicio);
  }
  poblar();

}
prepararServicios();

// El informe se deriva de las entregas. Nunca se cargan marcadores proporcionados por el usuario.
let documento,informe;
const titulos={resumen:"Resumen del estudio",historial:"Historial",nuevo:"Nueva comparación",inicio:"Mi estudio",metodo:"Método",
  resultados:"Resultados",diferencias:"Análisis de errores",omisiones:"Preguntas sin respuesta",
  pedidos:"¿Tramitar o revisar?",sql:"Laboratorio SQL"};
let par=[0,1];
let filtroPar="cambios";
function etiqueta(f,i){
  return (i+1)+" · "+f.modelo+(f.esfuerzo==="Sin especificar"?"":" · "+f.esfuerzo)+(f.vuelta>1?" · Intento "+f.vuelta:"");
}
function identificar(f,i,conDatos=true){
  const bloque=nodo("div","");
  bloque.append(nodo("b",etiqueta(f,i)));
  if(!conDatos)bloque.append(nodo("small",({archivo:"Respuesta guardada · Codex",manual:"Respuesta importada",chatgpt:"Prueba con ChatGPT",gemini:"Prueba con Gemini API",simulada:"Simulación"})[f.origen]));
  if(conDatos)bloque.append(
    nodo("small",[f.proveedor,f.canal,f.fecha,({archivo:"Protocolo histórico",manual:"Manual",chatgpt:"Envío desde el laboratorio",gemini:"Envío desde el laboratorio",simulada:"Simulación"})[f.origen]].join(" · ")));
  const fallos=Object.entries(f.formularios).filter(([,v])=>v!=="recibido");
  for(const [letra,v] of fallos)bloque.append(nodo("small","Sin evaluar la "+parte(letra)+" parte · "+situaciones[v],"incident"));
  for(const letra of f.formularios_sin_claves){
    bloque.append(nodo("small","La "+parte(letra)+" parte quedó en blanco. Suma cero de 12.","incident"));
  }
  const m=f.medidas;
  if(conDatos && medidas.some(k=>m[k]!==null)){
    bloque.append(nodo("small",[(m.duracion_ms??"—")+" ms","Tokens de entrada "+(m.tokens_entrada??"—"),
      "Salida "+(m.tokens_salida??"—"),(m.coste_usd??"—")+" USD"].join(" · ")));
  }
  return bloque;
}
// Dos vueltas con orden A → B, B → A. La primera fija el nombre de cada serie.
function parejas(filas){
  if(filas.length!==4 || filas.some(f=>f.evaluadas!==ids.length))return null;
  const [a,b,c,d]=filas;
  const misma=(x,y)=>["proveedor","modelo","esfuerzo"].every(k=>x[k]===y[k]);
  if(filas.some(f=>f.origen!==a.origen || f.canal!==a.canal) ||
     a.vuelta!==b.vuelta || c.vuelta!==d.vuelta || a.vuelta>=c.vuelta ||
     misma(a,b) || !misma(a,d) || !misma(b,c))return null;
  return [[a,d],[b,c]];
}

function cambiosEntreVueltas(vista,lista){
  const caja=$("rounds"),pares=parejas(informe.filas);
  caja.replaceChildren();
  caja.hidden=!pares || vista!=="resultados";
  if(caja.hidden)return;
  caja.append(nodo("h2","¿Qué cambia al repetir la prueba?"));
  caja.append(nodo("p","El archivo declara el orden A → B en la primera vuelta y B → A en la segunda. No se verificó la secuencia de envío."));
  const fechas=informe.filas.map(f=>f.fecha);
  if(fechas.some((fecha,i)=>i>0&&fecha<fechas[i-1]))
    caja.append(nodo("p","Las fechas contradicen el orden declarado. Revisa las fechas y los intentos antes de interpretar los cambios.","incident"));
  caja.append(nodo("p","Pulsa una pregunta para ver las respuestas y la referencia."));
  for(const [antes,despues] of pares){
    const fila=nodo("div","","roundLine");
    const a=resumen(antes,lista),b=resumen(despues,lista);
    const gana=lista.filter(k=>antes.estados[k]!=="acierto" && despues.estados[k]==="acierto");
    const pierde=lista.filter(k=>antes.estados[k]==="acierto" && despues.estados[k]!=="acierto");
    fila.append(nodo("strong",antes.modelo+" · "+antes.esfuerzo+" · "+a.aciertos+" → "+b.aciertos+" de "+lista.length));
    for(const [nombre,grupo] of [["Gana",gana],["Pierde",pierde]]){
      const linea=nodo("div",nombre+" "+grupo.length);
      for(const k of grupo){
        const boton=nodo("button",k);
        boton.onclick=()=>{
          caso(k);
          $("caseBox").scrollIntoView({block:"center"});
          $("caseName").focus({preventScroll:true});
        };
        linea.append(boton);
      }
      fila.append(linea);
    }
    caja.append(fila);
  }
}

function cantidad(n,singular,plural){
  return n+" "+(n===1?singular:plural);
}

// Los ensayos se hicieron por separado. Solo se emparejan ajustes del mismo canal.
function mismoAjuste(a,b){
  return ["proveedor","canal","modelo","esfuerzo","vuelta"].every(k=>a[k]===b[k]) &&
    Boolean(a.archivo)===Boolean(b.archivo) && a.captura===b.captura;
}
function esDelBanco(f){
  const original=archivos.get(f.archivo);
  return original && f.vuelta===1 && campos.every(k=>original[k]===f[k]);
}
function combinarArchivo(nombre,seleccion,previo){
  const {protocolo,version,corrector}=estudio.modulos[nombre];
  // Cada módulo usa un solo cuestionario. No mezclar pruebas cortas con el piloto.
  if(previo && previo.protocolo!==protocolo)return previo;
  const banco=estudio.historicos[nombre];
  const elegidas=seleccion.filter(avanzada.autentica).map(f=>banco.find(s=>mismoAjuste(s,f))).filter(Boolean);
  // Solo se retiran las copias exactas del catálogo. Conservar aportaciones propias
  // y cualquier otra ejecución importada (incluidas las segundas vueltas).
  const otras=(previo?.series||[]).filter(s=>!banco.some(b=>
    s.archivo===b.archivo && mismoAjuste(b,s) && s.fecha===b.fecha &&
    JSON.stringify(s.entregas)===JSON.stringify(b.entregas) &&
    Object.values(s.medidas).every(v=>v===null) &&
    Object.values(s.formularios).every(v=>v==="recibido")));
  const series=elegidas.filter(b=>!otras.some(s=>mismoAjuste(b,s)&&b.fecha===s.fecha)).concat(otras);
  if(!series.length)return null;
  const bloque={protocolo,version,corrector,series};
  revisarModulo(nombre,bloque);
  return bloque;
}
function coberturaAplicada(nombre){
  const filas=informe?.filas||[];
  const serie=documento?.[nombre]?.series||[];
  const faltan=filas.filter(f=>!serie.some(s=>mismoAjuste(s,f)));
  return {faltan,total:filas.length};
}
function explicarCobertura(nombre){
  const bloque=documento?.[nombre];
  const {faltan}=coberturaAplicada(nombre);
  const mensajes=[];
  if(bloque?.series.some(s=>s.archivo)){
    mensajes.push("Incluye respuestas de una prueba previa en Codex.");
  }
  if(faltan.length){
    const lista=faltan.map(f=>[f.modelo,f.esfuerzo,f.canal,f.vuelta>1?"Intento "+f.vuelta:""]
      .filter(Boolean).join(" · ")).join(" / ");
    mensajes.push("No hay resultados de esta prueba para "+lista+".");
    if(bloque && bloque.protocolo!==estudio.modulos[nombre].protocolo &&
       faltan.some(f=>esDelBanco(f)&&estudio.historicos[nombre].some(s=>mismoAjuste(s,f)))){
      mensajes.push("El archivo usa otro cuestionario. Conservamos las respuestas de este estudio por separado.");
    }
  }
  return mensajes.join(" ");
}
function estadoModulo(nombre){
  const {faltan,total}=coberturaAplicada(nombre);
  if(faltan.length && !documento[nombre])return "Sin resultados. Puedes añadir respuestas.";
  if(faltan.length && faltan.length<total)return (total-faltan.length)+" de "+total+" opciones con datos.";

  const bloque=documento[nombre];
  if(!bloque)return "Sin resultados en este estudio.";
  const n=bloque.series.length;
  const enviadas=bloque.series.filter(s=>Object.values(s.formularios).some(v=>v!=="no_enviado"));
  if(!enviadas.length)return "Sin enviar. No se ha evaluado esta prueba.";
  const completas=enviadas.filter(s=>Object.values(s.formularios).every(v=>v==="recibido")).length;
  if(completas<n)return completas+" de "+n+" con respuesta completa.";
  if(total && !faltan.length && n===total && bloque.series.every(s=>s.archivo))
    return total+" de "+total+" opciones con datos.";
  return cantidad(n,"ejecución guardada.","ejecuciones guardadas.");
}


function portada(){
  const aviso=$("avisoTanda");
  if(aviso)aviso.hidden=aviso.dataset.estudio!==documento.sha256;
  const filas=informe?.filas||[];
  const completas=filas.filter(f=>f.evaluadas===ids.length);
  const muestras=filas.some(f=>f.origen==="simulada"||f.canal==="Simulado")||
    [documento.pedidos,documento.sql].some(m=>m?.series.some(f=>f.captura==="simulada"));
  const pendientes=filas.length-completas.length;
  const evaluadas=filas.filter(f=>f.evaluadas>0).length;
  const comunes=informe?.contestadas.length??0;
  const conRespuestas=filas.filter(f=>f.aciertos+f.errores>0).length;
  const puntuadas=informe?.comparables.length??0;
  const general=$("findings"),pedidos=$("how"),diferencias=$("tie"),sql=$("sql");
  const aplicaciones=[documento.pedidos&&"pedidos",documento.sql&&"SQL"].filter(Boolean).join(" y ");
  $("narrative").textContent=(filas.length?
    (pendientes?evaluadas+" de "+filas.length+" ejecuciones con datos."+
      (evaluadas>completas.length?" Hay respuestas parciales.":""):
      cantidad(filas.length,"ejecución","ejecuciones")+" en la prueba general de 24 preguntas."):
    "Este estudio incluye "+aplicaciones+". Puedes añadir la comparación general cuando quieras.")+
    (muestras?" Incluye respuestas simuladas.":"");
  general.href=filas.length?"#resultados":"#nuevo";
  general.querySelector("strong").textContent=filas.length&&!conRespuestas?"Sin respuestas":
    completas.length&&!pendientes?
    Math.max(...completas.map(f=>f.aciertos))+" / "+ids.length:
    filas.length?"Ver notas":"Añadir";
  general.querySelector(".explain").textContent=filas.length?
    !conRespuestas?"Consulta las omisiones y el estado de cada envío.":
    conRespuestas===1?"Solo una opción respondió.":
    pendientes?"Consulta cuántas preguntas se corrigieron.":"Mejor nota de la comparación.":
    "Sin resultados en este estudio.";
  diferencias.href=filas.length?"#diferencias":"#nuevo";
  diferencias.querySelector("strong").textContent=!filas.length?"Pendiente":!comunes?"Sin comparación":
    cantidad(informe.cambiosContestados.length,"diferencia","diferencias");
  const alcance=comunes+" de "+ids.length+" preguntas con respuesta de "+(filas.length>2?"al menos dos opciones.":"ambas opciones.");
  diferencias.querySelector(".explain").textContent=!filas.length?"Añade una comparación general.":
    !comunes?"No hay preguntas contestadas por "+(filas.length>2?"al menos dos opciones.":"ambas opciones."):
    (filas.length>2?"Entre las "+filas.length+" opciones · ":"")+alcance+(comunes<puntuadas?" Se puntuaron "+puntuadas+(filas.length>2?" en al menos dos.":" en ambas."):"");
  $("alcanceGuardado").hidden=!avanzada.hayReferencia(documento);
  pedidos.querySelector(".explain").textContent=avanzada.textoMenu("pedidos");
  sql.querySelector("strong").textContent="Facturación y cobros";
  sql.querySelector(".explain").textContent=avanzada.textoMenu("sql");
  menuLab.volver($("volverComparador"),true);
  $("editarEstudio").textContent=filas.length?"Editar selección":"Añadir comparación";
  $("sources").replaceChildren();
  if(!informe)return;
  if(documento.formato===formatoEstudio){
    const otros=[documento.pedidos&&"pedidos",documento.sql&&"SQL"].filter(Boolean);
    if(otros.length)$("sources").append(nodo("p","Aquí ves la prueba general. Al guardar conservarás también los datos de "+otros.join(" y ")+"."));
  }
  filas.forEach((f,i)=>{
    const row=identificar(f,i);
    row.className="dataLine";
    $("sources").append(row);
  });
  $("version").textContent="Banco e instrucciones · "+version+" · Corrector · "+corrector+
    " · SHA-256 del estudio · "+documento.sha256;
}

function caso(k,seleccion=informe.filas.map((_,i)=>i)){
  $("caseName").textContent=nombrePregunta(k);
  $("caseTask").textContent=tarea(k)[1];
  $("prompt13").textContent=preguntas[k][1];
  const respuesta=(label,valor,tipo)=>{
    const row=nodo("div","","dataLine "+tipo);
    row.append(nodo("b",label),nodo("samp",valor));
    return row;
  };
  const correcta=preguntas[k][2];
  $("answers").replaceChildren();
  $("rawAnswers").replaceChildren(respuesta("Solución",leerRespuesta(k,correcta),""));
  seleccion.forEach((i,posicion)=>{
    const f=informe.filas[i];
    const estado=f.estados[k],v=f.respuestas[k];
    const label=($("review").dataset.vista==="diferencias"?["A · ","B · "][posicion]:"")+etiqueta(f,i);
    const veredicto=estado==="sin_evaluar"?"Sin evaluar · "+situaciones[f.formularios[k[0]]]:
      omite(estado)?"En blanco · 0 puntos":estado==="acierto"?"Acertó · 1 punto":"0 puntos · "+explicarFallo(k,v,correcta);
    $("answers").append(respuesta(label,veredicto,estado));
    $("rawAnswers").append(respuesta(label,estado==="sin_evaluar"?"Sin evaluar":leerRespuesta(k,v),estado));
  });
  for(const b of $("cases").children)b.setAttribute("aria-pressed",b.dataset.id===k);
}
for(const [k,v] of Object.entries(areas))$("skill").add(new Option(v,k));
$("skill").add(new Option("Todas las áreas",""),0);
$("skill").selectedIndex=0;
function separarAciertos(lista,a,b){
  const grupos={ambos:[],soloA:[],soloB:[],ninguno:[],enBlanco:[],sinEvaluar:[]};
  for(const k of lista){
    if(a[k]==="sin_evaluar"||b[k]==="sin_evaluar"){
      grupos.sinEvaluar.push(k);
      continue;
    }
    if(!respondida(a[k])||!respondida(b[k])){
      grupos.enBlanco.push(k);
      continue;
    }
    const aciertaA=a[k]==="acierto",aciertaB=b[k]==="acierto";
    if(aciertaA&&aciertaB)grupos.ambos.push(k);
    else if(aciertaA)grupos.soloA.push(k);
    else if(aciertaB)grupos.soloB.push(k);
    else grupos.ninguno.push(k);
  }
  return grupos;
}

function opcionesPar(){
  for(const [lado,id] of ["opcionA","opcionB"].entries()){
    const select=$(id);
    const options=informe.filas.map((f,i)=>{
      const opcion=new Option(etiqueta(f,i),i);
      opcion.disabled=i===par[1-lado];
      return opcion;
    });
    select.replaceChildren(...options);
    select.value=String(par[lado]);
    select.onchange=()=>{
      par[lado]=Number(select.value);
      filtroPar="cambios";
      opcionesPar();
      revisar("diferencias");
    };
  }
}

function analizarPar(lista){
  const [a,b]=par.map(i=>informe.filas[i]);
  const grupos=separarAciertos(lista,a.estados,b.estados);
  const puntuadas=lista.length-grupos.sinEvaluar.length;
  const comun=puntuadas-grupos.enBlanco.length;
  const aciertosA=grupos.ambos.length+grupos.soloA.length;
  const aciertosB=grupos.ambos.length+grupos.soloB.length;
  const cambios=grupos.soloA.length+grupos.soloB.length;
  $("pageTitle").textContent=comun===0?"Sin respuestas que comparar":
    cambios===0?"Coinciden los aciertos":aciertosA===aciertosB?"Misma nota, distintos errores":"Dónde cambian los aciertos";
  $("scope").textContent="Elige dos opciones y pulsa una pregunta para comparar sus respuestas con la solución.";
  const balance=comun?"Ambas opciones respondieron a "+comun+" de "+lista.length+
    " preguntas. En esas respuestas, A acertó "+aciertosA+" y B, "+aciertosB+".":
    "Ninguna pregunta de esta selección tiene respuesta de ambas opciones.";
  const excluidas=grupos.sinEvaluar.length;
  const alcance=informe.filas.length>2 && comun?
    cantidad(cambios,"diferencia","diferencias")+" entre A y B. ":"";
  $("balancePar").textContent=alcance+balance+
    (grupos.enBlanco.length?" Se puntuaron "+puntuadas+" preguntas en las dos opciones. En "+
      grupos.enBlanco.length+" faltó contenido en al menos una respuesta. Cada blanco suma cero en la nota.":"")+
    (excluidas?" "+cantidad(excluidas,"pregunta quedó sin evaluar en alguna opción.","preguntas quedaron sin evaluar en alguna opción."):"")+
    (a.canal!==b.canal||a.fecha!==b.fecha?" Las respuestas se recogieron en aplicaciones o fechas distintas.":"")+
    ([a,b].some(f=>f.origen==="simulada"||f.canal==="Simulado")?" Incluye respuestas simuladas.":"");
  const nombres={cambios:"Solo acertó una",soloA:"Solo A",soloB:"Solo B",
    ambos:"Ambas acertaron",ninguno:"Ambas fallaron",enBlanco:"En blanco en alguna",sinEvaluar:"Sin evaluar en alguna"};
  const listas={cambios:lista.filter(k=>grupos.soloA.includes(k)||grupos.soloB.includes(k)),...grupos};
  $("gruposPar").replaceChildren(...Object.entries(nombres).map(([k,titulo])=>{
    const boton=nodo("button","");
    boton.type="button";
    boton.append(nodo("strong",String(listas[k].length)),nodo("span",titulo));
    boton.dataset.grupo=k;
    boton.setAttribute("aria-pressed",k===filtroPar);
    boton.onclick=()=>{
      filtroPar=k;
      revisar("diferencias");
      $("gruposPar").querySelector('[data-grupo="'+k+'"]').focus();
    };
    return boton;
  }));
  return listas[filtroPar];
}

function revisar(vista){
  const {filas}=informe;
  const lista=ids.filter(k=>!$("skill").value||preguntas[k][0]===$("skill").value);
  const elegidas=lista.filter(k=>{
    if(vista==="omisiones")return filas.some(f=>omite(f.estados[k]));
    return true;
  });
  $("pageTitle").textContent=titulos[vista];
  $("scope").textContent=vista==="omisiones"?"Aquí aparecen las preguntas que al menos una opción dejó en blanco. Cada omisión suma cero.":
    "Cada acierto vale un punto. Elige un área o una pregunta para saber dónde se equivocó cada modelo.";
  $("results").hidden=vista!=="resultados";
  $("compararPar").hidden=vista!=="diferencias";
  $("verOmisiones").hidden=vista==="omisiones";
  const aviso=$("protocolNotice");
  const mezcla=new Set(filas.map(f=>f.criterio_vacios)).size>1;
  const vacioHistorico=filas.some(f=>f.origen==="archivo" && f.formularios_sin_claves.length);
  aviso.hidden=!vacioHistorico && !(mezcla && filas.some(f=>f.formularios_sin_claves.length||f.evaluadas<ids.length));
  aviso.textContent=aviso.hidden?"":"En los ejemplos antiguos, una parte sin texto contaba como 12 preguntas en blanco. Ahora esa parte queda sin evaluar. Comprueba sobre cuántas preguntas se calculó cada nota.";
  cambiosEntreVueltas(vista,lista);
  $("results").replaceChildren();
  filas.forEach((f,i)=>{
    const {aciertos,errores,omisiones,evaluadas}=resumen(f,lista);
    const fila=nodo("div","","resultLine");
    const detalle=identificar(f,i,false);
    if(evaluadas<lista.length)detalle.append(nodo("small",evaluadas+" de "+lista.length+" preguntas evaluadas","incident"));
    detalle.append(nodo("small","Errores "+errores+" · En blanco "+omisiones+(lista.length>evaluadas?" · Sin evaluar "+(lista.length-evaluadas):"")));
    const barra=nodo("div","","meter"),pista=nodo("i",""),relleno=nodo("em","");
    relleno.style.width=(evaluadas?100*aciertos/evaluadas:0)+"%";
    pista.append(relleno);
    barra.append(pista,nodo("b",evaluadas?aciertos+" / "+evaluadas:"Sin datos"));
    fila.append(detalle,barra);
    $("results").append(fila);
  });
  const visibles=vista==="diferencias"?analizarPar(lista):elegidas;
  const seleccion=vista==="diferencias"?par:undefined;
  $("casesLabel").textContent=visibles.length?"Elige una pregunta ("+visibles.length+")":
    vista==="omisiones"?"No hay respuestas en blanco en esta selección.":"No hay preguntas en este grupo.";
  $("cases").replaceChildren();
  for(const k of visibles){
    const boton=nodo("button",nombrePregunta(k));
    boton.dataset.id=k;
    boton.onclick=()=>caso(k,seleccion);
    $("cases").append(boton);
  }
  $("caseBox").hidden=!visibles.length;
  if(visibles.length){
    caso(visibles[0],seleccion);
    $("cases").scrollTop=0;
  }
}
// Estos borradores solo viven en la pestaña, fuera de los JSON y del almacenamiento persistente.
let porRestaurar={};
function cambiarBorradores(siguiente){
  if(documento?.sha256===siguiente.sha256)return;
  const anterior=documento&&cuaderno.registrar(documento);
  const borradores={...porRestaurar};
  for(const id of ["Pedidos","SQL"]){
    const form=$("form"+id), panel=$("nuevaPrueba"+id);
    const campos=Object.fromEntries(new FormData(form));
    if(!borradores[id] && (campos.modelo||campos.esfuerzo||campos.chat!=="ChatGPT"||
       [...form.querySelectorAll("textarea")].some(t=>t.value))){
      borradores[id]={campos,abierto:panel.open};
    }
  }
  if(anterior)anterior.borradores=borradores;
  else if(Object.keys(borradores).length && !confirm("Hay un borrador sin estudio. ¿Descartarlo para abrir el archivo?"))
    throw new Error("Se mantiene el borrador sin evaluar.");
  const entrada=cuaderno.registrar(siguiente);
  porRestaurar=entrada.borradores||{};
  delete entrada.borradores;
  for(const id of ["Pedidos","SQL"]){
    $("form"+id).reset();
    $("nuevaPrueba"+id).open=id==="SQL"&&!siguiente.sql;
  }
}
function restaurarBorrador(id){
  // SQL crea campos distintos según el cuestionario. Esperar a que existan.
  const pendiente=porRestaurar[id];
  if(!pendiente)return;
  const form=$("form"+id);
  for(const [k,v] of Object.entries(pendiente.campos)){
    if(form.elements.namedItem(k))form.elements.namedItem(k).value=v;
  }
  $("nuevaPrueba"+id).open=pendiente.abierto;
  delete porRestaurar[id];
}
function navegar(){
  const hash=location.hash.slice(1);
  const revision=["resultados","diferencias","omisiones"].includes(hash)&&Boolean(informe);
  let vista="nuevo";
  if(documento&&hash==="inicio")vista=hash;
  if(hash==="historial" || (documento&&hash==="resumen")){
    vista=hash;
    cuaderno.mostrar(vista);
  }
  if(hash==="pedidos"||hash==="sql")vista=hash;
  if(informe&&(hash==="metodo"||revision))vista=hash;
  $("review").dataset.vista=revision?vista:"resultados";
  $("volverResultados").hidden=vista!=="omisiones";
  if(vista==="sql")sqlEstudio.mostrar(documento?.sql??null,Boolean(documento));
  if(vista==="pedidos")pedidosEstudio.mostrar(documento?.pedidos??null,Boolean(documento));
  if(vista==="pedidos"||vista==="sql")restaurarBorrador(vista==="sql"?"SQL":"Pedidos");
  if(vista==="pedidos"||vista==="sql")avanzada.mostrar(vista);
  for(const sec of document.querySelectorAll("main section"))sec.hidden=sec.dataset.vista!==vista;
  if(revision){
    if(vista==="diferencias")opcionesPar();
    $("skill").onchange=()=>revisar(vista);
    revisar(vista);
  }
  $("main").focus({preventScroll:true});
  const destino=document.querySelector('.anterior[data-solicitado="si"]');
  if(destino && !destino.closest("section").hidden){
    delete destino.dataset.solicitado;
    destino.querySelector("summary").focus({preventScroll:true});
    destino.scrollIntoView({block:"start"});
  }else window.scrollTo(0,0);
}
// Al editar la comparación general se conservan los módulos de pedidos y SQL.
const formatoEstudio="inference-lab/estudio-1";
function revisarModulo(nombre,datos){
  if(datos===null)return;
  let banco=estudio.modulos[nombre];
  if(nombre==="pedidos"&&datos?.protocolo==="pedidos-18")banco=estudio.modulos.pedidos18;
  if(nombre==="sql"&&datos?.protocolo==="sql-2")banco=estudio.modulos.sql2;
  exigir(camposExactos(datos,["protocolo","corrector","version","series"]) &&
    ["protocolo","corrector","version"].every(k=>datos[k]===banco[k]),
    "El módulo de "+nombre+" corresponde a otra versión.");
  exigir(Array.isArray(datos.series)&&datos.series.length,"Faltan las respuestas de "+nombre+".");
  const vistas=new Set();
  for(const s of datos.series){
    const {meta}=leerSerie(s,Object.values(banco.bloques).flat(),Object.keys(banco.bloques),nombre==="sql");
    if(datos.protocolo==="sql-2"){
      exigir(s.formularios.P===s.formularios.Q&&s.entregas.length<=1,"Las dos consultas SQL comparten un único envío.");
    }
    const clave=JSON.stringify([...campos.map(k=>meta[k]),s.vuelta]);
    exigir(!vistas.has(clave),"Ejecución repetida en "+nombre+".");
    vistas.add(clave);
  }
}
// Validar archivos del historial sin cambiar la selección ni el informe en pantalla.
async function prepararEstudio(datos,abrir){
  exigir(datos && typeof datos==="object","Selecciona un archivo de estudio válido.");
  let conjunto=abrir?null:documento?.formato===formatoEstudio?documento:null;
  if(abrir && datos.formato===formatoEstudio){
    exigir(camposExactos(datos,["formato","general","pedidos","sql","sha256"]),"Campos de estudio inválidos.");
    const {sha256:sello,...contenido}=datos;
    exigir(sello===await huella(contenido),"La huella del estudio unificado no coincide.");
    exigir(datos.general===null || datos.general?.formato===actual,"La parte general debe estar en formato Reto v2.");
    exigir([datos.general,datos.pedidos,datos.sql].some(b=>b!==null),"El estudio está vacío.");
    revisarModulo("pedidos",datos.pedidos);
    revisarModulo("sql",datos.sql);
    conjunto=datos;
    datos=datos.general;
  }
  let resultado=null;
  let salida=null;
  let series=null;
  if(datos!==null || !conjunto){
    resultado=evaluar(datos);
    series=datos.formato===formato?datos.series.map(migrar):datos.series;
    const base={formato:actual,version,corrector,series};
    const sha256=await huella(base);
    if(abrir && datos.formato===actual){
      exigir(camposExactos(datos,[...Object.keys(base),"sha256"]),"Campos de estudio inválidos.");
      exigir(datos.corrector===corrector,"La versión del corrector no coincide.");
      exigir(datos.sha256===sha256,"La huella del estudio no coincide. Revisa el archivo original.");
    }
    salida={...base,sha256};
  }
  if(!abrir){
    const pedidos=combinarArchivo("pedidos",series,conjunto?.pedidos);
    const sql=combinarArchivo("sql",series,conjunto?.sql);
    conjunto=pedidos||sql?{pedidos,sql}:null;
  }
  if(conjunto){
    const completo={formato:formatoEstudio,general:salida,pedidos:conjunto.pedidos,sql:conjunto.sql};
    salida={...completo,sha256:await huella(completo)};
  }
  return {salida,resultado,series,conjunto};
}

async function generar(datos,abrir=false){
  const entradas=[...$("entries").children];
  const enviadas=abrir?[]:entradas.filter(f=>f.querySelector(".model").value==="manual")
    .map(f=>[f,estadoManual(f)]);
  const {salida,resultado,series}=await prepararEstudio(datos,abrir);
  if(!abrir){
    for(const id of ["Pedidos","SQL"]){
      const k=id.toLowerCase(), protocolo=estudio.modulos[k].protocolo;
      if((documento?.[k]?.protocolo===protocolo)===(salida[k]?.protocolo===protocolo))continue;
      const form=$("form"+id);
      exigir(!porRestaurar[id]&&![...form.querySelectorAll("textarea")].some(t=>t.value.trim()),
        "Hay respuestas sin evaluar en "+id+". Evalúalas o borra el borrador antes de cambiar de cuestionario.");
    }
  }
  if(abrir){
    const actuales=[...$("entries").children];
    exigir(!actuales.some(f=>f.hasAttribute("aria-busy")),"Espera a que se carguen las respuestas.");
    if(actuales.some(f=>estadoManual(f)!==f.manualInicial) &&
       !confirm("Hay cambios sin evaluar en la comparación general. ¿Descartarlos y abrir el otro estudio?"))
      throw new Error("Se conserva el borrador de la comparación general.");
    cambiarBorradores(salida);
    $("entries").replaceChildren();
    const entradas=series||[{archivo:modelos["GPT-6.2 Sol"].Medio.carpeta},{archivo:modelos["GPT-6.2 Sol"].Alto.carpeta}];
    entradas.forEach(agregar);
    numerar();
  }
  if(!abrir && salida.sql && !documento?.sql)$("nuevaPruebaSQL").open=false;
  documento=salida;
  cuaderno.registrar(documento);
  for(const [f,estado] of enviadas)f.manualInicial=estado;
  informe=resultado;
  $("skill").selectedIndex=0;
  par=[0,1];
  filtroPar="cambios";
  $("error13").textContent="";
  portada();
  if(location.hash==="#inicio")window.dispatchEvent(new Event("hashchange"));
  else location.hash="inicio";
}
function serieManual(form,anteriores,formularios,entregas){
  const datos=new FormData(form);
  const modelo=datos.get("modelo").trim();
  const esfuerzo=datos.get("esfuerzo").trim()||"Sin especificar";
  const chat=datos.get("chat");
  const proveedor=chats[chat];
  const canal=chat+" · Chat";
  const ahora=new Date();
  const fecha=new Date(ahora.getTime()-ahora.getTimezoneOffset()*60000).toISOString().slice(0,10);
  const vueltas=anteriores.filter(s=>s.modelo===modelo&&s.esfuerzo===esfuerzo&&
    s.proveedor===proveedor&&s.canal===canal&&s.fecha===fecha).map(s=>s.vuelta);
  exigir(modelo,"Indica el nombre del modelo.");
  return {proveedor,modelo,esfuerzo,canal,fecha,vuelta:Math.max(0,...vueltas)+1,
    archivo:null,formularios,medidas:Object.fromEntries(medidas.map(k=>[k,null])),entregas};
}

async function guardarBloque(nombre,bloque){
  revisarModulo(nombre,bloque);
  const anterior=documento;
  const conjunto=documento?.formato===formatoEstudio?documento:null;
  const base={formato:formatoEstudio,general:conjunto?conjunto.general:documento??null,
    pedidos:conjunto?.pedidos??null,sql:conjunto?.sql??null};
  base[nombre]=bloque;
  const sha256=await huella(base);
  exigir(documento===anterior,"El estudio ha cambiado. Revisa la selección y vuelve a intentarlo.");
  documento={...base,sha256};
  cuaderno.registrar(documento);
  portada();
}
function avisar(err){
  $("error13").textContent=err.message;
  $("error13").focus();
}
$("study").onsubmit=async e=>{
  e.preventDefault();
  try{
    exigir(!$("entries").querySelector("[aria-busy]"),"Espera a que terminen de cargarse los archivos.");
    await generar({formato:actual,version,series:[...$("entries").children].map((f,i)=>{try{return recoger(f)}catch(err){throw new Error("Opción "+(i+1)+" · "+err.message)}})});
  }catch(err){avisar(err)}
};
$("save").onclick=()=>descargar("estudio.json",JSON.stringify(documento,null,2));
$("load").onclick=()=>$("studyFile").click();
$("studyFile").onchange=async e=>{
  const file=e.target.files[0];
  e.target.value="";
  if(!file)return;
  try{await generar(objeto(await file.text()),true)}catch(err){avisar(err)}
};

for(let i=0;i<55;i++){
  const p=document.createElementNS("http://www.w3.org/2000/svg","path");
  p.setAttribute("d","M2 122 C220 "+(i*5-80)+" 210 "+(250-i*4)+" 346 111 S524 "+(i*5-54)+" 598 52");
  p.setAttribute("stroke","hsl("+(166+i*1.8)+" 89% 74% / .36)");
  p.setAttribute("stroke-width",".65");
  p.setAttribute("fill","none");
  $("threads").append(p);
}
window.addEventListener("hashchange",navegar);
navegar();
filamentos(titulos);
