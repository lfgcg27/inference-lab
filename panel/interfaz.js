"use strict";
const $ = id => document.getElementById(id);
const {reto, laboratorio: lab} = estudio;
const letras = [..."ABCDEF"];
const niveles = ["Bajo", "Medio", "Alto"];
const perfil = "GPT-6.2 Sol · Medio";
const reglas = lab.enunciado.split("\n").slice(4,10).map(linea => linea.slice(3));
const areas = {razonamiento:"Razonamiento",datos:"Datos",python:"Python",
  instrucciones:"Instrucciones",extraccion:"Extracción",planificacion:"Planificación"};

function pagina() {
  const secciones = [...document.querySelectorAll("main section")];
  const id = secciones.some(s => s.dataset.vista === location.hash.slice(1)) ? location.hash.slice(1) : "inicio";
  for (const s of secciones) s.hidden = s.dataset.vista !== id;
  for (const a of document.querySelectorAll("nav a")) {
    if (a.hash === "#" + id) {
      a.setAttribute("aria-current","page");
      document.title = a.textContent + " · Inference Lab";
    } else a.removeAttribute("aria-current");
  }
  $("question").close();
  window.scrollTo(0,0);
  $("main").focus({preventScroll:true});
}

// Solo se evalúan sumas enteras contra los resultados de SQLite exportados por Python.
function evaluar(pruebas) {
  return corregirSQL(lab,pruebas,true);
}

function ejemplo(error) {
  return lab.ejemplos[perfil].map(([i,v]) => [i,error && i===6 ? 5 : v]);
}

function diagrama(error) {
  const pruebas = ejemplo(error);
  const r = evaluar(pruebas);
  const colores = ["#c9fc8b","#6ce6d0","#b1b8ff"];
  const coral = "#ffae91";
  let fondo = '<defs><pattern id="dots" width="13" height="13" patternUnits="userSpaceOnUse"><circle cx="4" cy="4" r="1" fill="#ffffff" opacity=".14"/></pattern></defs><rect width="470" height="237" fill="url(#dots)"/>';
  let nodos = "";
  pruebas.forEach(([id,valor],i) => {
    const y = 44+i*74;
    const c = r.errores.includes(id) ? coral : colores[i];
    nodos += `<g transform="translate(2 ${y-22})">
      <rect width="150" height="44" rx="9" stroke="${c}" stroke-opacity=".62" fill="#143c37"/>
      <text x="12" y="27" fill="white" font-size="14">Factura ${id}</text>
      <rect x="114" y="9" width="26" height="26" rx="5" fill="${c}"/>
      <text x="127" y="28" font-size="16" text-anchor="middle" font-weight="bold" fill="#132f2b">${valor}</text>
      <circle cx="150" cy="22" r="4" fill="${c}"/></g>`;
    r.detecciones.forEach((ids,j) => {
      if (!ids.includes(id)) return;
      const v = 21+j*39;
      fondo += `<path d="M152 ${y} C253 ${y} 270 ${v} 372 ${v}" fill="none" stroke="${c}" stroke-width="2.2" opacity=".9"/>`;
    });
  });
  r.detecciones.forEach((ids,j) => {
    const y = 21+j*39;
    const c = ids.length ? "#c9fc8b" : coral;
    nodos += `<g transform="translate(372 ${y-15})">
      <rect width="94" height="30" rx="7" stroke="${c}" stroke-opacity=".47" fill="#113932"/>
      <circle cy="15" r="3.5" fill="${c}"/>
      <text x="10" y="20" font-size="13" fill="#fff">Fallo ${letras[j]}</text>
      <path d="${ids.length ? "M70 15l4 4 9-10" : "M71 10l10 10m0-10-10 10"}" fill="none" stroke="${c}" stroke-linecap="round" stroke-width="2"/></g>`;
  });
  $("map").innerHTML = fondo+nodos;
  $("score").textContent = r.total+"/6 fallos detectados";
  $("score").style.color = error ? coral : "";
  $("mapNote").textContent = error ? "Ahora solo se detectan 4 de 6 fallos. Descartamos la factura 6 porque la IA se equivocó. Sin ella pasarían inadvertidos dos errores de cobro, B y F." : "Prueba a cambiar la predicción de Sol. Si la IA también se equivoca, ¿qué fallos se nos escaparían?";
  $("map").setAttribute("aria-label",error ? "El escenario 6 espera 5 en vez de 0. B y F quedan sin detectar." : "Escenarios 2, 4 y 6. Cubren CD, ACE y BEF respectivamente.");
  $("switch").textContent = error ? "Volver a la factura de 0 €" : "Simular que Sol espera cobrar 5 €";
  $("switch").onclick = () => diagrama(!error);
}

function resumen() {
  $("rejected").textContent = (lab.validas-lab.unica)+" de "+lab.validas;
  for (const nivel of niveles) {
    const series = Object.values(reto.modelos).map(m => m[nivel]);
    const n = series.length*Object.keys(reto.preguntas).length;
    const aciertos = n-series.reduce((s,x) => s+x.errores.length,0);
    const omisiones = series.reduce((s,x) => s+x.nulos.length,0);
    const errores = n-aciertos-omisiones;
    const texto = nivel+" · "+aciertos+" aciertos, "+errores+" errores, "+omisiones+" omisiones";
    $("bars").insertAdjacentHTML("beforeend",`<div class="barRow" title="${texto}" aria-label="${texto}">
      <span>${nivel}</span><div class="track">${[aciertos,errores,omisiones].map(v=>'<i style="flex:'+v+'"></i>').join("")}</div>
      <strong>${aciertos}<small> / ${n}</small></strong></div>`);
  }
  diagrama(false);
}

// Comparación sobre las mismas preguntas de la primera vuelta de Reto.
let elegido = "GPT-6.2 Sol", esfuerzo = "Medio";
const nombres = {yes:"Acierto", no:"Error", skip:"En blanco", missing:"Sin entregar"};
function estado(s,k) {
  if (s.ausentes.includes(k)) return "missing";
  if (s.nulos.includes(k)) return "skip";
  return s.errores.includes(k) ? "no" : "yes";
}

function contar(s, claves) {
  const bien = claves.filter(k=>estado(s,k)==="yes");
  const omisiones = claves.filter(k=>s.nulos.includes(k)).length;
  const estricto = bien.filter(k=>!s.ausentes.some(a=>a[0]===k[0])).length;
  return [bien.length,omisiones,estricto];
}

function explicarMetodo() {
  const sol = reto.modelos["GPT-6.2 Sol"];
  const claves = Object.keys(reto.preguntas);
  for (const nivel of niveles) {
    const fila = $("totals").insertRow();
    const titulo = document.createElement("th");
    titulo.scope = "row";
    titulo.textContent = nivel;
    fila.append(titulo);
    for (const prefijo of ["X","Y",""]) {
      fila.insertCell().textContent = contar(sol[nivel],claves.filter(k=>k.startsWith(prefijo)))[0];
    }
  }
  for (const k of claves) {
    if (estado(sol.Medio,k) !== estado(sol.Alto,k)) {
      $("pair").add(new Option(nombrePregunta(k),k));
    }
  }
  function evidencia() {
    const k = $("pair").value;
    const [,enunciado,correcta] = reto.preguntas[k];
    $("original").textContent = enunciado;
    $("reason").textContent = {
      X07:"Se pedían tres recuentos. Medio dio 692 órdenes válidos en lugar de 612. Acertó los otros dos recuentos, pero solo alto gana el punto.",
      X09:"Había que predecir la salida de una función de Python. Medio acertó la lista completa. Alto falló ya en la primera suma, con 107 en vez de 90.",
      X12:"Los dos dieron la misma secuencia de producción. Medio calculó un coste de 90 y el mínimo real es 91. Solo alto suma el punto.",
      Y04:"Se pedía el contenido de cuatro colas. Alto acertó las dos últimas, pero falló las dos primeras. Medio acertó las cuatro."
    }[k];
    $("evidence").replaceChildren();
    for (const nivel of ["Solución","Medio","Alto"]) {
      const datos = sol[nivel];
      const linea = document.createElement("div");
      const valor = document.createElement("samp");
      valor.textContent = leerRespuesta(k,datos ? datos.respuestas[k] : correcta);
      linea.append(nivel,valor);
      if (datos) {
        const puntos = document.createElement("strong");
        puntos.textContent = estado(datos,k)==="yes" ? "1 punto" : "0 puntos";
        linea.append(puntos);
      }
      $("evidence").append(linea);
    }
  }
  $("pair").value="X12";
  $("pair").onchange = evidencia;
  evidencia();
}

function comparar() {
  const area = $("area").value;
  const medida = $("metric").selectedIndex;
  const claves = Object.keys(reto.preguntas).filter(k=>!area || reto.preguntas[k][0] === area);
  const n = claves.length;
  $("matrix").replaceChildren();
  for (const [modelo,serie] of Object.entries(reto.modelos)) {
    const tr = document.createElement("tr");
    const th = document.createElement("th");
    th.textContent = modelo;
    th.scope = "row";
    tr.append(th);
    for (const nivel of niveles) {
      const v = contar(serie[nivel],claves)[medida], p = v/n;
      const b = document.createElement("button");
      b.textContent = v;
      b.style.background = medida===1 ? `hsl(22 85% ${96-29*p}%)` : `hsl(160 38% ${96-74*p}%)`;
      if (medida!==1 && p>=.65) {
        b.style.background = `hsl(164 50% ${52-32*p}%)`;
        b.style.color="white";
      }
      b.setAttribute("aria-label",modelo+" · "+nivel+" · "+v+" de "+n);
      b.setAttribute("aria-pressed",String(elegido===modelo && esfuerzo===nivel));
      b.onclick = () => {
        elegido=modelo; esfuerzo=nivel;
        for (const otro of $("matrix").querySelectorAll("button")) otro.setAttribute("aria-pressed",String(b===otro));
        detalle(serie[nivel],claves);
        if (matchMedia("(max-width:860px)").matches) $("selection").scrollIntoView({block:"start"});
      };
      tr.insertCell().append(b);
    }
    $("matrix").append(tr);
  }
  $("matrixNote").textContent = "Cada cifra se calcula sobre "+n+" preguntas. "+
    (medida===1?"Menos omisiones es mejor.":"Un tono más oscuro indica más aciertos.")+
    (area?" El área ocupa posiciones fijas en ambos formularios.":"");
  detalle(reto.modelos[elegido][esfuerzo],claves);
}

function detalle(serie,claves) {
  const [bien,omisiones,estricto] = contar(serie, claves);
  $("profile").textContent = elegido+" · "+esfuerzo;
  $("summary").innerHTML = `<div class="yes"><b>${bien}</b>Aciertos</div><div class="no"><b>${claves.length-bien-omisiones}</b>Errores</div><div class="skip"><b>${omisiones}</b>En blanco</div>`;
  $("strictNote").hidden=$("metric").selectedIndex!==2;
  $("strictNote").textContent = "Puntuación con formato estricto de "+estricto+" sobre "+claves.length+". Si falta una pregunta en la entrega, se descarta esa parte completa.";
  $("questions").replaceChildren();
  for (const letra of ["X","Y"]) {
    const titulo = document.createElement("strong");
    titulo.textContent = letra==="X"?"Primera versión · X":"Mismas tareas con otros datos · Y";
    const grupo = document.createElement("div");
    grupo.className = "tiles";
    for (const k of claves.filter(i=>i[0]===letra)) {
      const b = document.createElement("button");
      b.textContent = tarea(k)[0];
      b.className = estado(serie,k);
      b.title = areas[reto.preguntas[k][0]]+" · "+nombres[b.className];
      b.setAttribute("aria-label",nombrePregunta(k)+" · "+b.title);
      b.onclick = () => pregunta(k,serie);
      grupo.append(b);
    }
    $("questions").append(titulo,grupo);
  }
}

function pregunta(k,s) {
  const [area,enunciado,correcta] = reto.preguntas[k];
  const clase = estado(s,k);
  $("caseId").textContent = "Reto · "+k+" / "+areas[area];
  $("caseTitle").textContent = tarea(k)[0];
  $("questionIntro").textContent=tarea(k)[1]+(clase==="no"?" "+explicarFallo(k,s.respuestas[k],correcta):"");
  $("caseModel").textContent = elegido+" · "+esfuerzo+" · "+nombres[clase];
  $("prompt").textContent = enunciado;
  $("comparison").replaceChildren();
  for (const [nombre,valor,color] of [["Respuesta guardada",s.respuestas[k],clase],["Solución",correcta,"yes"]]) {
    const caja = document.createElement("div");
    caja.className = color;
    caja.textContent = nombre;
    const pre = document.createElement("pre");
    pre.textContent = color==="missing" ? "La IA no incluyó esta pregunta." : leerRespuesta(k,valor);
    caja.append(pre);
    $("comparison").append(caja);
  }
  $("question").showModal();
}

// Laboratorio. Solo se modifican copias de las propuestas.
let pruebas = [], anterior = null;
function cargarEjemplo(error=false) {
  anterior = null;
  if (error) $("preset").value = perfil;
  pruebas = error ? ejemplo(true) : lab.ejemplos[$("preset").value].map(par=>[...par]);
  editar();
}

function editar() {
  $("editor").replaceChildren();
  pruebas.forEach(([id,valor],indice)=>{
    const fila = document.createElement("div");
    fila.className = "testRow";
    const opciones = document.createElement("select");
    opciones.setAttribute("aria-label","Escenario de la prueba "+(indice+1));
    lab.filas.forEach((_,i)=>{
      const opcion = new Option("Escenario "+(i+1),i+1);
      opcion.disabled = id!==i+1 && pruebas.some(([x])=>x===i+1);
      opciones.add(opcion);
    });
    opciones.value = id;
    opciones.onchange = () => {
      pruebas[indice] = [Number(opciones.value),null];
      editar();
      $("editor").children[indice].querySelector("input").focus();
    };
    const entrada = document.createElement("input");
    entrada.type="number"; entrada.inputMode="numeric"; entrada.step=1;
    entrada.value = valor ?? "";
    entrada.placeholder="Suma";
    entrada.setAttribute("aria-label","Suma esperada del escenario "+id);
    entrada.oninput = () => {
      pruebas[indice][1] = Number.isSafeInteger(entrada.valueAsNumber) ? entrada.valueAsNumber : null;
      actualizar();
    };
    const quitar = document.createElement("button");
    quitar.textContent="×"; quitar.className="remove";
    quitar.setAttribute("aria-label","Quitar escenario "+id);
    quitar.disabled=pruebas.length===1;
    quitar.onclick = () => {
      pruebas.splice(indice,1);
      editar();
      $("add").focus();
    };
    fila.append(opciones,entrada,quitar);
    $("editor").append(fila);
  });
  $("add").disabled=pruebas.length===lab.filas.length;
  actualizar();
}

function actualizar() {
  const r = evaluar(pruebas);
  const vacio = pruebas.some(([,v])=>v===null);
  const demostracion = JSON.stringify(pruebas)===JSON.stringify(ejemplo(true));
  if (!demostracion) anterior = null;
  $("demo").textContent = demostracion ? (anterior ? "Volver a mis pruebas" : "Corregir la suma") : "Probar con un error";
  $("demo").onclick = () => {
    if (!demostracion) {
      const guardar = {pruebas, perfil:$("preset").value};
      cargarEjemplo(true);
      if (JSON.stringify(guardar.pruebas)!==JSON.stringify(ejemplo(false))) {
        anterior = guardar;
        actualizar();
      }
    } else if (anterior) {
      pruebas = anterior.pruebas;
      $("preset").value = anterior.perfil;
      anterior = null;
      editar();
    } else cargarEjemplo();
  };
  $("status").className = "badge "+(r.optima ? "yes":r.completa||vacio ? "skip":"no");
  $("status").textContent = r.optima ? "Óptima" : r.completa ? "Completa" : vacio ? "En edición" : "Incompleta";
  $("coverage").innerHTML = `<b>${r.total}/6</b> fallos detectados · ${pruebas.length} ${pruebas.length===1?"prueba":"pruebas"}`;
  $("defects").replaceChildren();
  r.detecciones.forEach((ids,i)=>{
    const fila = document.createElement("div");
    fila.className="defect";
    fila.innerHTML = `<b class="${ids.length?"yes":"no"}">${letras[i]}</b><span></span><small>${ids.length?"✓ "+ids.join(", "):"Pendiente"}</small>`;
    fila.querySelector("span").textContent=reglas[i];
    $("defects").append(fila);
  });
  $("feedback").textContent="Los números indican qué escenarios detectan cada fallo. "+
    (r.optima ? "Has usado el mínimo de "+lab.minimo+" escenarios." :
      r.completa ? "Prueba a quitar escenarios sin perder cobertura." :
      "Solo cuentan las pruebas cuya suma es correcta.");
  $("editor").querySelectorAll("input").forEach((el,i)=>{
    const mal = r.errores.includes(pruebas[i][0]);
    el.classList.toggle("invalid",mal);
    el.setAttribute("aria-invalid",String(mal));
  });
  $("json").textContent = vacio ? "Completa las sumas con números enteros." : JSON.stringify({P02:pruebas});
  $("hint").textContent = demostracion
    ? "El escenario 6 da 0. Al esperar 5, la prueba deja de detectar B y F. La cuota vigente de 0 sustituye a la de 5."
    : vacio ? "Introduce una suma entera. Puedes consultar los datos y las reglas más abajo."
    : r.errores.length ? "Revisa las sumas. "+r.errores.map(i=>"Escenario "+i+" → "+lab.filas[i-1][0]).join(" · ")
    : r.optima ? "Esta es una de las "+lab.opciones+" soluciones mínimas. Cambia la respuesta de partida o prueba con un error."
    : "Las sumas son correctas. "+(r.completa ? "Hay pruebas de más." : "Faltan defectos por detectar.");
}

for (const [clave,texto] of Object.entries(areas)) $("area").add(new Option(texto,clave));
$("area").onchange = $("metric").onchange = comparar;
$("resetFilters").onclick = () => {
  $("area").selectedIndex = $("metric").selectedIndex = 0;
  elegido = "GPT-6.2 Sol"; esfuerzo = "Medio";
  comparar();
};
for (const etiqueta of Object.keys(lab.ejemplos).reverse()) $("preset").add(new Option(etiqueta,etiqueta));
$("preset").value=perfil;
$("preset").onchange = $("restore").onclick = () => cargarEjemplo();
$("statement").textContent = lab.enunciado;
$("add").onclick = () => {
  const id = lab.filas.findIndex((_,i)=>!pruebas.some(([n])=>n===i+1))+1;
  if (!id) return;
  pruebas.push([id,null]);
  editar();
  $("editor").lastElementChild.querySelector("input").focus();
};
resumen();
explicarMetodo();
comparar();
cargarEjemplo();
window.addEventListener("hashchange",pagina);
pagina();
