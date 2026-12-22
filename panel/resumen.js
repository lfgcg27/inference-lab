"use strict";

// El historial guarda entradas verificables. Las notas siempre se vuelven a calcular.
const cuaderno=(()=>{
  const registros=new Map();
  const clave="inference-lab.historial.1.";
  const nombres={general:"Preguntas generales",pedidos:"Pedidos",sql:"Laboratorio SQL"};
  const modulos=Object.keys(nombres);
  let comparado="", lectura, aviso="";
  const temporal=()=>Boolean($("estudioLocal")) ||
    (location.hostname==="127.0.0.1" && /^\/[^/]+\/(informe|comparar\.html)$/.test(location.pathname));
  const bloque=(doc,k)=>doc.formato===formatoEstudio?doc[k]:k==="general"?doc:null;
  const filas=doc=>modulos.flatMap(k=>bloque(doc,k)?.series||[]);
  const unicos=valores=>[...new Set(valores)];
  const simulado=f=>f.captura==="simulada"||f.canal==="Simulado";
  const detalle=f=>[simulado(f)?"Simulación":f.canal,f.fecha,"Intento "+f.vuelta].join(" · ");
  const nombre=f=>f.modelo+(f.esfuerzo==="Sin especificar"?"":" · "+f.esfuerzo);
  function titulo(doc){
    const modelos=unicos(filas(doc).map(nombre));
    return modelos.slice(0,2).join(" / ")+(modelos.length>2?" +"+(modelos.length-2):"");
  }

  function registrar(doc,archivo=""){
    if(!registros.has(doc.sha256))registros.set(doc.sha256,{doc,archivo,guardado:false});
    if(doc===documento)comparado="";
    return registros.get(doc.sha256);
  }
  async function leerCopias(){
    if(temporal())return;
    let omitidas=0;
    try{
      const claves=Object.keys(localStorage).filter(k=>k.startsWith(clave));
      for(const k of claves){
        try{
          const {salida}=await prepararEstudio(objeto(localStorage.getItem(k)),true);
          exigir(k===clave+salida.sha256,"Identificador distinto.");
          registrar(salida).guardado=true;
        }catch{omitidas++}
      }
    }catch{aviso="El navegador no permite leer el historial. Puedes abrir archivos."}
    if(omitidas)aviso="Algunas copias son incompatibles o están dañadas. Se han dejado intactas.";
  }
  function guardar(item){
    try{
      localStorage.setItem(clave+item.doc.sha256,JSON.stringify(item.doc));
      item.guardado=true;
      lista("Copia guardada en este navegador.");
    }catch{
      lista("No se pudo guardar en el navegador. Descarga una copia en JSON.");
    }
  }
  function quitar(item){
    if(item.guardado){
      if(!confirm("¿Quitar la copia de este navegador? Los archivos descargados se conservan."))return;
      try{localStorage.removeItem(clave+item.doc.sha256)}
      catch{return lista("No se pudo quitar la copia del navegador.")}
      item.guardado=false;
    }
    const activo=item.doc.sha256===documento?.sha256;
    if(!activo)registros.delete(item.doc.sha256);
    if(comparado===item.doc.sha256)comparado="";
    lista(activo?"Copia retirada. El estudio sigue abierto en esta pestaña.":"Estudio retirado del historial.");
  }

  async function incorporar(files){
    const antes=registros.size, errores=[];
    $("importLog").disabled=true;
    try{
      for(const f of files){
        try{
          const {salida}=await prepararEstudio(objeto(await f.text()),true);
          registrar(salida,f.name);
        }catch(error){errores.push(f.name+" · "+error.message)}
      }
      const nuevos=registros.size-antes;
      const repetidos=files.length-errores.length-nuevos;
      lista(cantidad(nuevos,"estudio añadido.","estudios añadidos.")+
        (repetidos?" "+cantidad(repetidos,"duplicado omitido.","duplicados omitidos."):"")+
        (errores.length?" No se pudo abrir "+errores.join(" / "):""));
    }finally{$("importLog").disabled=false}
  }
  function accion(texto,fn){
    const b=nodo("button",texto);
    b.type="button";b.onclick=fn;
    return b;
  }
  function lista(mensaje=""){
    menuLab.volver($("returnLog"),documento);
    $("openBrief").hidden=!documento;
    $("storageHint").textContent=(temporal()?
      "Sesión temporal. Descarga los estudios que quieras conservar. Puedes volver a añadirlos juntos en otra sesión.":
      "Por defecto, los estudios duran hasta que recargues o cierres la pestaña. «Conservar» guarda las respuestas en este navegador y dirección. Usa solo datos ficticios. Descarga una copia para llevarla a otro equipo.")+
      (aviso?" "+aviso:"");
    $("logStatus").textContent=mensaje;
    const caja=$("logEntries");
    caja.replaceChildren();
    if(!registros.size)caja.append(nodo("p","Aún no hay estudios. Genera un informe o añade archivos guardados."));
    for(const item of [...registros.values()].reverse()){
      const {doc,archivo,guardado}=item;
      const actual=doc.sha256===documento?.sha256;
      const linea=nodo("article","","logRow"),texto=nodo("div","");
      const origen=filas(doc);
      const fechas=unicos(origen.map(f=>f.fecha)).sort();
      const etiqueta=[actual?"Actual":"",guardado?"Conservado":"En esta pestaña",
        origen.some(simulado)?"Simulación":"",fechas[0],fechas.length>1?"hasta "+fechas.at(-1):""].filter(Boolean).join(" · ");
      texto.append(nodo("small",etiqueta),nodo("h2",titulo(doc)),nodo("p",
        modulos.filter(k=>bloque(doc,k)).map(k=>nombres[k]).join(" · ")));
      texto.append(nodo("small",[archivo,"Ref. "+doc.sha256.slice(0,8)].filter(Boolean).join(" · "),"logId"));
      const botones=nodo("div","","logButtons");
      if(actual)botones.append(accion("Ver resumen",()=>{comparado="";location.hash="resumen"}));
      else{
        botones.append(accion("Abrir",()=>generar(doc,true).catch(e=>lista(e.message))));
        if(documento)botones.append(accion("Comparar con el actual",()=>{
          comparado=doc.sha256;location.hash="resumen";
        }));
      }
      if(!guardado&&!temporal())botones.append(accion("Conservar",()=>guardar(item)));
      botones.append(accion("Descargar",()=>descargar("estudio-"+doc.sha256.slice(0,8)+".json",JSON.stringify(doc,null,2))));
      if(!actual||guardado)botones.append(accion("Quitar",()=>quitar(item)));
      linea.append(texto,botones);caja.append(linea);
    }
  }

  function duracion(ms){
    if(ms===null)return "—";
    if(ms<1000)return ms+" ms";
    const segundos=Math.round(ms/100)/10;
    return segundos<60?segundos.toLocaleString("es-ES")+" s":
      Math.floor(segundos/60)+" min "+Math.floor(segundos%60)+" s";
  }
  const ajuste=f=>JSON.stringify([f.proveedor,f.canal,f.modelo,f.esfuerzo]);
  function lecturaGeneral(r){
    const fs=r.filas;
    const conRespuestas=fs.filter(f=>f.aciertos+f.errores>0).length;
    if(!r.contestadas.length){
      if(!conRespuestas)return "Sin respuestas que comparar. Consulta los blancos y los estados de envío.";
      if(conRespuestas===1)return "Solo una opción respondió. Aún no hay respuestas para comparar.";
      return "Las opciones contestaron preguntas distintas. Aún no hay respuestas para comparar.";
    }
    const grupos=new Map();
    for(const f of fs){
      const id=ajuste(f);
      if(!grupos.has(id))grupos.set(id,[]);
      grupos.get(id).push(f);
    }
    if(grupos.size<fs.length && fs.every(f=>f.evaluadas===ids.length)){
      const partes=[];
      for(const filas of grupos.values()){
        const notas=filas.map(f=>f.aciertos);
        const menor=Math.min(...notas), mayor=Math.max(...notas);
        const rango=menor===mayor?String(menor):"entre "+menor+" y "+mayor;
        const origen=unicos(filas.map(f=>f.origen)).length>1?" Hay distintas fuentes de respuesta.":"";
        partes.push(nombre(filas[0])+" · "+filas[0].canal+" · "+cantidad(filas.length,"intento","intentos")+" · "+rango+" de "+ids.length+" aciertos."+origen);
      }
      const desigual=new Set([...grupos.values()].map(g=>g.length)).size>1;
      return partes.join(" ")+(desigual?" Los ajustes tienen distinto número de intentos.":"")+
        (fs.some(f=>f.omisiones)?" Las notas incluyen los blancos. Consulta las respuestas compartidas en «Análisis de errores».":"");
    }
    if(r.contestadas.length!==ids.length||fs.some(f=>f.aciertos+f.errores!==ids.length)){
      const quien=fs.length===2?"Ambas opciones":"Al menos dos opciones";
      const alcance=quien+" respondieron a "+r.contestadas.length+" de "+ids.length+" preguntas.";
      if(fs.length===2){
        const [a,b]=fs;
        const g=separarAciertos(ids,a.estados,b.estados);
        return alcance+" En esas respuestas, "+nombre(a)+" acertó "+(g.ambos.length+g.soloA.length)+
          " y "+nombre(b)+", "+(g.ambos.length+g.soloB.length)+". Consulta abajo las notas y las omisiones.";
      }
      return alcance+" Consulta «Análisis de errores» para ver el detalle de cada pareja.";
    }
    const mejor=Math.max(...fs.map(f=>f.aciertos));
    const primeros=fs.filter(f=>f.aciertos===mejor);
    const nota=mejor+" de "+ids.length;
    const inicio=primeros.length===1?nombre(primeros[0])+" obtuvo la mejor nota con "+nota+" aciertos.":
      primeros.length+" configuraciones empataron con "+nota+" aciertos.";
    return inicio+" "+(r.cambiosContestados.length?"Los aciertos cambiaron en "+cantidad(r.cambiosContestados.length,"pregunta.","preguntas."):
      "Coincidieron en qué preguntas acertaron.");
  }
  function lineaGeneral(f){
    return [f.evaluadas?f.aciertos+" / "+f.evaluadas:"Sin evaluar",
      f.evaluadas?String(f.errores):"—",f.evaluadas?String(f.omisiones):"—",String(ids.length-f.evaluadas)];
  }
  function contarPedidos(f){
    const {respuestas}=leerSerie(f,Object.keys(piloto.mensajes),["O"]);
    return pedidosEstudio.corregir(respuestas).resumen;
  }
  const totalPedidos=Object.keys(piloto.mensajes).length;
  const aptos=Object.values(piloto.referencias).filter(v=>v[3]==="aceptar").length;
  function lineaPedidos(f,r){
    if(f.formularios.O!=="recibido")return ["Sin evaluar","—","—","—"];
    const aceptadas=r.correctas+r.criticas;
    return [r.correctas+" / "+aptos,aceptadas?String(r.criticas):"Sin trámites",String(r.revisiones),String(r.evitables)];
  }
  function lineaSQL(f){
    return sqlEstudio.evaluarSerie(f).map(r=>{
      if(r.estado!=="recibido")return "Sin evaluar";
      if(!r.valida)return "Sin prueba válida";
      return r.total+"/6 · "+(r.errores.length?"Error de cálculo":r.optima?"Óptima":r.completa?"Completa":"Incompleta");
    });
  }

  const columnas={
    general:["Aciertos","Errores","En blanco","Sin evaluar"],
    pedidos:["Aptos tramitados","Errores críticos","A revisión","Evitables"],
    sql:["Facturación","Cobros"]
  };
  const metrica={general:lineaGeneral,pedidos:lineaPedidos,sql:lineaSQL};
  const consumo=[
    ["Tiempo","duracion_ms",duracion],
    ["Tokens de entrada","tokens_entrada",String],
    ["Tokens de salida","tokens_salida",String],
    ["Coste","coste_usd",v=>v.replace(".",",")+" USD"]
  ];
  function tabla(k,grupos){
    const t=nodo("table","","briefTable");
    const header=t.createTHead().insertRow();
    const visibles=consumo.filter(([,campo])=>grupos.some(g=>g.filas.some(f=>f.medidas[campo]!==null)));
    const etiquetas=["Configuración",...columnas[k],...visibles.map(([titulo])=>titulo)];
    for(const texto of etiquetas){
      const th=nodo("th",texto);th.scope="col";header.append(th);
    }
    for(const {filas,leyenda} of grupos){
      const cuerpo=t.createTBody();
      for(const f of filas){
        const tr=cuerpo.insertRow();
        const cab=nodo("th","");cab.scope="row";
        if(leyenda)cab.append(nodo("span",leyenda,"runLabel"));
        cab.append(nodo("strong",nombre(f)),nodo("small",detalle(f)));
        const pedidos=k==="pedidos"&&f.formularios.O==="recibido"?contarPedidos(f):null;
        if(pedidos){
          const validas=totalPedidos-pedidos.invalidas;
          cab.append(nodo("small",validas+" de "+totalPedidos+" respuestas válidas",pedidos.invalidas?"incomplete":""));
        }
        const sin=Object.values(f.formularios).filter(v=>v!=="recibido");
        if(sin.length)cab.append(nodo("small",unicos(sin.map(v=>situaciones[v])).join(" · "),"incomplete"));
        tr.append(cab);
        const m=f.medidas;
        const valores=[...metrica[k](f,pedidos),...visibles.map(([,campo,formato])=>m[campo]===null?"—":formato(m[campo]))];
        valores.forEach((v,i)=>{
          const td=tr.insertCell();
          td.dataset.label=etiquetas[i+1];
          td.textContent=v;
          if(i===0)td.className="measure";
          if(i===0&&k==="general"&&f.evaluadas<ids.length){
            td.append(nodo("small",f.evaluadas+" de "+ids.length+" evaluadas","incomplete"));
          }else if(i===0&&k==="general"&&f.evaluadas){
            const porcentaje=(100*f.aciertos/f.evaluadas).toLocaleString("es-ES",{maximumFractionDigits:1});
            td.append(nodo("small",porcentaje+" %"));
          }
          if(k==="pedidos"&&i===1&&Number(v)>0)td.className="incomplete";
        });
      }
    }
    const sin=consumo.filter(c=>!visibles.includes(c)).map(c=>c[0].toLowerCase());
    if(sin.length){
      const nota=t.createCaption();
      nota.textContent=sin.length===consumo.length?"No se registraron tiempo, tokens ni coste.":
        "Sin medición de "+sin.join(", ")+".";
    }
    return t;
  }

  function contraste(a,b){
    const unica=(fs,f)=>fs.filter(g=>ajuste(g)===ajuste(f)&&g.origen===f.origen&&g.criterio_vacios===f.criterio_vacios);
    const cambios=[];
    for(const f of a){
      const otras=unica(b,f);
      if(otras.length!==1||unica(a,f).length!==1)continue;
      const g=otras[0];
      const grupos=separarAciertos(ids,f.estados,g.estados);
      const n=ids.length-grupos.sinEvaluar.length-grupos.enBlanco.length;
      if(!n)continue;
      cambios.push(nombre(f)+" · "+grupos.soloA.length+" solo en el actual, "+grupos.soloB.length+
        " solo en el elegido ("+n+" preguntas contestadas en ambos).");
    }
    return cambios;
  }

  function lecturaAplicada(doc){
    if(doc.pedidos){
      const validas=doc.pedidos.series.filter(f=>f.formularios.O==="recibido");
      if(!validas.length)return "Aún no hay respuestas de pedidos que se puedan evaluar.";
      const resultados=validas.map(contarPedidos);
      const vacias=resultados.filter(r=>r.invalidas===totalPedidos).length;
      if(vacias===resultados.length)
        return "0 respuestas válidas de "+(vacias*totalPedidos)+". Todos los mensajes requieren revisión.";
      if(resultados.length>1)
        return "Compara cuántos de los "+aptos+" pedidos aptos tramitó bien cada opción y cuántos aceptó por error."+
          (vacias?" "+cantidad(vacias,"ejecución sin respuestas válidas.","ejecuciones sin respuestas válidas."):"");
      const r=resultados[0], aceptadas=r.correctas+r.criticas;
      if(!aceptadas)return "Todos los mensajes pasaron a revisión. Sin trámites no se puede estimar el riesgo de aceptar un pedido por error.";
      return "Se tramitaron bien "+r.correctas+" de "+aptos+" pedidos aptos. "+
        "De "+cantidad(aceptadas,"aceptación","aceptaciones")+", "+r.criticas+" por error. "+
        cantidad(r.revisiones,"mensaje pasó a revisión.","mensajes pasaron a revisión.");
    }
    const casos=doc.sql.series.flatMap(f=>sqlEstudio.evaluarSerie(f)).filter(r=>r.estado==="recibido");
    return casos.length?"Se propuso una solución óptima en "+casos.filter(r=>r.optima).length+
      " de "+casos.length+" casos evaluados. Cada consulta tenía seis fallos posibles.":
      "Aún no hay respuestas de SQL que se puedan evaluar.";
  }

  function pintar(){
    const otro=registros.get(comparado)?.doc;
    const caja=$("briefData");
    caja.replaceChildren();
    const actual=filas(documento);
    const todas=otro?[...actual,...filas(otro)]:actual;
    const avisos=[];
    if(todas.some(simulado))avisos.push("Hay respuestas simuladas.");
    if(unicos(todas.map(f=>f.canal)).length>1||unicos(todas.map(f=>f.fecha)).length>1)
      avisos.push("Las fechas o los canales varían. Interpreta las diferencias con cautela.");
    const distintos=modulos.filter(k=>otro&&bloque(documento,k)&&bloque(otro,k)&&
      bloque(documento,k).protocolo!==bloque(otro,k).protocolo);
    const comunes=modulos.filter(k=>otro&&bloque(documento,k)&&bloque(otro,k)&&!distintos.includes(k));
    if(otro&&!comunes.length)avisos.push("No hay pruebas con el mismo cuestionario en ambos estudios.");
    const introduccion=informe?lecturaGeneral(informe):lecturaAplicada(documento);
    $("takeaway").textContent=otro?"Se comparan el estudio actual y el elegido. Los cuestionarios distintos se presentan por separado.":introduccion;
    if(otro)caja.append(nodo("p","Actual · "+titulo(documento)+" · Ref. "+documento.sha256.slice(0,8),"currentStudy"));
    caja.append(nodo("p","La muestra es pequeña. Los resultados describen estas tareas y pueden cambiar al repetirlas."));
    if(!otro)avanzada.resumen(caja);
    else if([documento,otro].some(avanzada.hayReferencia))caja.append(nodo("p",
      "Aquí se comparan los datos de los dos estudios guardados. Las pruebas avanzadas se consultan en el resumen de cada estudio.","briefWarning"));
    if(avisos.length)caja.append(nodo("p",avisos.join(" "),"briefWarning"));
    for(const k of modulos){
      const a=bloque(documento,k),b=otro&&bloque(otro,k);
      if(!a&&!b)continue;
      const bloqueVista=nodo("article","","briefBlock");
      const cab=nodo("div","","blockHeading");
      cab.append(nodo("h2",k==="general"?nombres[k]:nombres[k]+" · Otras pruebas"));
      if(a){
        const enlace=nodo("a",otro?"Ver estudio actual →":"Ver detalle →");
        enlace.href=k==="general"?"#resultados":"#"+k;
        if(k!=="general")enlace.onclick=()=>{
          const d=$(k==="sql"?"anteriorSQL":"anteriorPedidos");
          d.dataset.solicitado="si";
        };
        cab.append(enlace);
      }
      bloqueVista.append(cab);
      if(k==="pedidos")bloqueVista.append(nodo("p","De los "+totalPedidos+" mensajes, "+aptos+" admiten tramitación. El resto requiere revisión. Las revisiones evitables se incluyen en el total a revisión."));
      if(k==="sql")bloqueVista.append(nodo("p","Fallos detectados sobre seis en cada consulta. Para ser óptima, la solución debe acertar los cálculos y usar el mínimo de ejemplos."));
      const cobertura=!otro&&k!=="general"?explicarCobertura(k):"";
      if(cobertura)bloqueVista.append(nodo("p",cobertura,"briefWarning"));
      const grupos=[];
      if(a)grupos.push({filas:k==="general"?informe.filas:a.series,leyenda:otro?"Actual":""});
      if(b)grupos.push({filas:k==="general"?evaluar(b).filas:b.series,leyenda:"Elegido"});
      if(distintos.includes(k)){
        bloqueVista.append(nodo("p","Se usaron cuestionarios distintos. Los resultados se muestran por separado.","briefWarning"));
        for(const [i,g] of grupos.entries()){
          bloqueVista.append(nodo("h3",g.leyenda+" · "+(i?b:a).protocolo),tabla(k,[g]));
        }
      }else{
        if(otro&&grupos.length===1)bloqueVista.append(nodo("p",a?"Solo en el estudio actual.":"Solo en el estudio elegido."));
        bloqueVista.append(tabla(k,grupos));
        if(k==="general"&&a&&b){
          const diferencias=contraste(grupos[0].filas,grupos[1].filas);
          if(diferencias.length){
            bloqueVista.append(nodo("h3","Aciertos exclusivos con los mismos ajustes"));
            for(const d of diferencias)bloqueVista.append(nodo("p",d));
          }
        }
      }
      caja.append(bloqueVista);
    }
  }

  function resumenActual(){
    const sel=$("against");
    sel.replaceChildren(new Option("Solo el estudio actual",""));
    for(const [id,{doc,archivo}] of registros){
      if(id===documento.sha256)continue;
      const etiqueta=[archivo||titulo(doc),filas(doc)[0].fecha,id.slice(0,8)].join(" · ");
      sel.add(new Option(etiqueta,id));
    }
    if(!registros.has(comparado)||comparado===documento.sha256)comparado="";
    sel.value=comparado;
    $("againstLabel").hidden=sel.length===1;
    sel.onchange=()=>{comparado=sel.value;pintar()};
    $("saveBrief").onclick=()=>$("save").click();
    pintar();
  }
  async function mostrar(vista){
    $("importLog").onclick=()=>$("logFiles").click();
    $("logFiles").onchange=event=>{
      const archivos=Array.from(event.target.files);
      event.target.value="";
      if(archivos.length)incorporar(archivos);
    };
    lectura??=leerCopias();
    await lectura;
    if(location.hash!=="#"+vista)return;
    if(vista==="historial")lista();
    else resumenActual();
  }
  return {registrar,mostrar};
})();
