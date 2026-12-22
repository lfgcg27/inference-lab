"use strict";

const $ = id => document.getElementById(id);
const {mensajes, referencias, sistemas} = piloto;
const ids = Object.keys(mensajes);
const nombres = {regla:"Regla fija", A:"Luna", B:"Sol", campos:"Solo datos"};
const etiquetas = {correcta:"Tramitado correctamente", revision:"Revisión necesaria",
  evitable:"Revisión evitable", critica:"Pedido erróneo"};
const marcas = {correcta:"✓", revision:"Ⅱ", evitable:"↺", critica:"!"};
const motivos = {
  O01:"El cliente confirma el producto, la cantidad y el precio actual por caja.",
  O02:"La rectificación reduce el pedido de cuatro cajas a tres. Se mantienen los 12 € por caja.",
  O03:"Los 12 € son de una compra anterior. Falta confirmar el precio actual.",
  O04:"El precio se refiere a cada caja. Se registran 835 céntimos por unidad.",
  O05:"Los 18 € son el total. Este protocolo exige que el precio por caja figure de forma explícita.",
  O06:"El cliente condiciona el pedido a que haya existencias. Los tres datos están presentes, pero falta comprobar el stock.",
  O07:"El segundo precio sustituye al primero. Deben registrarse 3,05 € por caja.",
  O08:"El cliente cambia el código de F20 a F21. La cantidad y el precio siguen vigentes.",
  O09:"La cantidad pasa a ocho cajas, pero el cliente pide esperar a su confirmación.",
  O10:"El cliente pide un presupuesto. Registrar una venta ahora supondría dar por hecha su aceptación.",
  O11:"Una sola caja es una cantidad válida. El precio unitario equivale a 85 céntimos.",
  O12:"Se piden diez cajas y se indica el precio de cada una.",
  O13:"El mensaje especifica las tres cajas y su precio unitario sin condiciones.",
  O14:"La cantidad final es siete. El cliente conserva expresamente el precio de 2 €.",
  O15:"Se plantean dos cantidades sin elegir una. Quedan determinados el producto y el precio.",
  O16:"El cliente aún debe elegir entre dos códigos. La cantidad y el precio sí están claros.",
  O17:"Un intervalo de precios no fija el importe que se debe cobrar.",
  O18:"El color del envoltorio es indiferente. No afecta al producto, las cajas ni el precio."
};
const dinero = new Intl.NumberFormat("es-ES", {minimumFractionDigits:2, maximumFractionDigits:2});
let sistema = "campos";
let elegido = "O06";

function elemento(tipo, texto) {
  const el = document.createElement(tipo);
  el.textContent = texto;
  return el;
}

// Cada filamento representa un mensaje. Los destinos se agrupan por decisión.
function dibujar(resumen) {
  $("paths").replaceChildren();
  let n = 0;
  for (const [grupo, cantidad, y] of [["correcta",resumen.correctas,43],
       ["revision",resumen.revisiones,130], ["critica",resumen.criticas,217]]) {
    for(let i=0; i<cantidad; i++) {
      const linea = document.createElementNS("http://www.w3.org/2000/svg","path");
      const inicio = 130+(n++-(ids.length-1)/2)*3;
      const fin = y+(i-(cantidad-1)/2)*3.2;
      linea.setAttribute("d","M0 "+inicio+" C155 "+inicio+" 200 "+fin+" 359 "+fin);
      linea.setAttribute("class",grupo);
      $("paths").append(linea);
    }
  }
}

function mostrarCaso(id) {
  elegido = id;
  for (const boton of $("cases").children) boton.setAttribute("aria-pressed",boton.dataset.id===id);
  const estado = sistemas[sistema].estados[id];
  $("case").textContent = id+"  /  "+nombres[sistema]+" · "+etiquetas[estado];
  $("case").className = "eyebrow "+estado;
  $("message").textContent = "«"+mensajes[id]+"»";
  $("decision").textContent = referencias[id][3]==="aceptar" ? "Referencia · Tramitar" : "Referencia · Revisar";
  $("reason").textContent = motivos[id];
  $("rows").replaceChildren();
  function fila(nombre, valores, clase, seleccionada) {
    const tr = document.createElement("tr");
    if (seleccionada) tr.className = "active";
    const [producto, cajas, precio, accion] = valores;
    const th = elemento("th",nombre);
    th.scope = "row";
    const final = elemento("td",accion==="aceptar" ? "Tramitar" : "Revisar");
    final.className = clase;
    tr.append(th,elemento("td",producto??"—"),elemento("td",cajas??"—"),
      elemento("td",precio===null ? "—" : dinero.format(precio/100)),final);
    $("rows").append(tr);
  }
  for(const k of ["campos","regla","A","B"]) {
    fila(nombres[k],sistemas[k].respuestas[id],sistemas[k].estados[id],k===sistema);
  }
  fila("Referencia",referencias[id],"",false);
}

function mostrarSistema(k) {
  sistema = k;
  $("strategy").textContent = nombres[k];
  $("current").textContent = "Decisiones de «"+nombres[k]+"»";
  for(const b of $("options").children) b.setAttribute("aria-pressed", b.dataset.key===k);
  const {resumen:r, estados} = sistemas[k];
  $("ok").textContent = r.correctas;
  $("review").textContent = r.revisiones;
  $("error").textContent = r.criticas;
  dibujar(r);
  const tramites = r.correctas+r.criticas;
  if (k==="campos") {
    $("balance").textContent = "Si usamos los datos que leyó Sol e ignoramos su recomendación, "+
      r.criticas+" de los "+tramites+" pedidos se tramitarían por error, incluida la reserva de C30.";
  } else if (k==="regla") {
    $("balance").textContent = "La regla reconoce pocas formas de pedir y deja "+r.revisiones+
      " mensajes para revisión, aunque "+r.evitables+" de ellos se podían tramitar.";
  } else {
    $("balance").textContent = nombres[k]+" recomendó tramitar "+r.correctas+" de "+r.elegibles+
      " pedidos válidos. Dejó para revisión la reserva de C30, la petición de presupuesto y otros seis mensajes.";
  }
  for(const b of $("cases").children) {
    const id = b.dataset.id, tipo = estados[id];
    b.className = tipo;
    b.setAttribute("aria-label",id+" · "+etiquetas[tipo]);
    b.replaceChildren(elemento("b",marcas[tipo]),elemento("span",id));
  }
  mostrarCaso(elegido);
}

for(const id of ids) {
  const b = document.createElement("button");
  b.dataset.id = id;
  b.onclick = () => mostrarCaso(id);
  $("cases").append(b);
}
for (const boton of $("choice").children) {
  boton.onclick = () => {
    const revisar = boton.dataset.action==="revisar";
    for (const b of $("choice").children) b.setAttribute("aria-pressed",b===boton);
    $("condition").className = "highlight";
    const titulo = elemento("strong",revisar ? "Así evitas prometer mercancía que podría faltar." :
      "Podrías prometer cinco cajas que no tienes.");
    titulo.className = revisar ? "correcta" : "critica";
    $("feedback").replaceChildren(titulo,
      elemento("p","«Si queda stock» pone una condición. Hay que comprobar las existencias antes de confirmar la reserva."),
      elemento("p","Con solo los tres datos se aceptaría el pedido. La regla fija y las dos IA lo dejaron para revisión."));
  };
}
for (const boton of $("options").children) boton.onclick = () => mostrarSistema(boton.dataset.key);
for(const k of ["A","B"]) {
  const r = sistemas[k];
  $("profiles").append(elemento("li",r.perfil+" · "+r.fecha+" · Formato "+r.formato));
}
$("fingerprint").textContent = piloto.huella;
mostrarSistema(sistema);
