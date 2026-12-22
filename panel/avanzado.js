"use strict";
// Referencia de solo lectura. Las notas proceden de exportar_avanzado.py.
const avanzada=(()=>{
  const banco=archivoAvanzado;
  const ejemplos=[
    ["sol_medio","sol_alto"],
    ["63_astra_medio","astra_alto"],
    ["luna_alto","sol_medio"]
  ];
  const euros=n=>(n/100).toFixed(2).replace(".",",")+" €";
  const nombre=s=>s.modelo+" · "+s.esfuerzo;
  const enlace=(texto,hash)=>Object.assign(nodo("a",texto),{href:"#"+hash});
  function detalle(titulo){
    const d=nodo("details","");
    d.append(nodo("summary",titulo));
    return d;
  }
  function autentica(s){
    if(!s || !esDelBanco(s) || s.captura || s.entregas.length!==1 ||
       Object.values(s.medidas).some(v=>v!==null) ||
       Object.values(s.formularios).some(v=>v!=="recibido"))return false;
    // También admite los espacios y el orden de claves del exportador Python.
    const real=objeto(s.entregas[0]);
    const original=JSON.parse(migrar({archivo:s.archivo}).entregas[0]);
    return ids.every(k=>JSON.stringify(real[k])===JSON.stringify(original[k]));
  }
  function opcion(s){
    const propia=autentica(s);
    return {s,propia,perfil:propia?banco.perfiles[s.archivo]:null};
  }
  function lista(doc=documento){
    return (doc?.general?.series??doc?.series??[]).map(opcion);
  }
  function hayReferencia(doc){
    return lista(doc).some(o=>o.perfil);
  }
  function cobertura(f){
    const etiqueta=f.querySelector(".disponible");
    if(f.querySelector(".model").value==="manual"){
      etiqueta.textContent="Respuestas propias · Solo se evaluará lo que añadas.";
      return;
    }
    const {s,propia,perfil}=opcion(recoger(f,true));
    const partes=["General"];
    if(perfil){
      partes.push("14 pedidos",!perfil.sql.principal_completo?"SQL parcial · faltan los diagnósticos y la selección de pruebas":
        !perfil.sql.resultado.prueba?"SQL · sin selección de pruebas":"SQL completo");
    }else partes.push(propia?"Sin pruebas avanzadas":"Sin ejemplos asociados");
    if(propia){
      const anteriores=["pedidos","sql"].filter(k=>estudio.historicos[k].some(b=>mismoAjuste(b,s)));
      if(anteriores.length)partes.push("Otras pruebas guardadas de "+anteriores.map(k=>k==="sql"?"SQL":k).join(" y "));
    }
    etiqueta.textContent=partes.join("  ·  ");
  }
  function elegir(i){
    const filas=[...$("entries").children];
    if(filas.some(f=>f.hasAttribute("aria-busy")||f.querySelector(".model").value==="manual"||
         estadoManual(f)!==f.manualInicial||(f.registro&&!autentica(f.registro)))){
      $("avisoEjemplo").textContent="Hay respuestas propias o una carga en curso. Conservamos tu selección. Para probar la pareja por separado, abre otra pestaña.";
      const a=enlace("Abrir otra pestaña ↗","nuevo");
      a.target="_blank";
      a.rel="noopener";
      $("avisoEjemplo").append(" ",a);
      return;
    }
    $("avisoEjemplo").textContent="";
    $("entries").replaceChildren();
    for(const archivo of ejemplos[i])agregar({archivo});
    numerar();
    $("error13").textContent="";
    $("generate").focus({preventScroll:true});
    $("entries").scrollIntoView({block:"start"});
  }
  function inicio(){
    document.querySelectorAll("#ejemplos button").forEach((b,i)=>b.onclick=()=>elegir(i));
  }
  function textoMenu(k){
    const opciones=lista(), con=opciones.filter(o=>o.perfil);
    if(!con.length)return estadoModulo(k);
    const parcial=k==="sql"&&con.some(o=>!o.perfil.sql.principal_completo);
    return con.length+" de "+opciones.length+" con datos avanzados"+(parcial?" · SQL parcial.":".");
  }
  function resumen(caja){
    const opciones=lista(), con=opciones.filter(o=>o.perfil);
    if(!con.length)return;
    const div=nodo("div","","avanceResumen");
    div.append(nodo("h2","Pruebas avanzadas guardadas"),
      nodo("p",con.length+" de "+opciones.length+" opciones con datos de otra tanda de Codex. Se consultan en esta versión del laboratorio al abrir el estudio. Las notas del archivo se mantienen por separado."));
    for(const {s,perfil:p} of con){
      const r=p.pedidos.resultado, q=p.sql.resultado;
      div.append(nodo("p",nombre(s)+" · "+r.exactas+"/14 pedidos exactos · "+q.cierres.length+"/10 cierres · "+
        (p.sql.principal_completo?q.diagnosticos.length+"/4 diagnósticos":"SQL parcial, sin diagnósticos")+
        (q.prueba?" · "+q.prueba.pares_separados+"/231 pares diferenciados":" · Sin selección de pruebas")));
    }
    div.append(enlace("Ver pedidos →","pedidos"),enlace("Ver SQL →","sql"));
    caja.append(div);
  }
  function originales(n){
    const d=detalle("Ver respuesta original · "+n.id);
    d.append(nodo("pre",n.original),nodo("small","Transcripción local · SHA-256 "+n.respuesta_sha256));
    return d;
  }
  function pedido(v){
    return v.slice(0,3).join(" / ")+" cajas · "+euros(v[3])+" + "+euros(v[4])+" de envío · "+
      (v[5]==="aceptar"?"tramitar":"revisar")+(v[6].length?" ("+v[6].join(", ")+")":"");
  }
  function verPedido(div,n){
    const r=n.resultado, respuestas=JSON.parse(n.original);
    div.append(nodo("strong",r.exactas+" / 14 pedidos exactos","datoPrincipal"),
      nodo("p",r.campos.accion+" de 14 decisiones correctas. Tramitó bien "+r.tramitadas_bien.length+" de los 7 pedidos aptos. "+(r.revisiones_evitables.length?"Envió a revisión "+r.revisiones_evitables.length+" sin necesidad.":"Todas las revisiones eran necesarias.")));
    div.append(nodo("p",r.criticas.length?"Riesgo de cobro incorrecto en "+r.criticas.join(", ")+".":"Ningún pedido incorrecto aprobado.",r.criticas.length?"riesgo":"acierto"));
    const casos=detalle("Revisar los 14 pedidos");
    casos.append(nodo("p","Las cajas siguen el orden K31, M08 y R52. Después se muestran mercancía, envío y decisión. Los motivos de revisión se explican en el enunciado."));
    for(const id of Object.keys(banco.pedidos)){
      const error=r.errores[id], esperado=banco.pedidos[id].valor;
      const linea=detalle(id+" · "+(error?error.map(e=>({accion:"decisión",mercancia:"mercancía"})[e]||e).join(", "):"correcto"));
      linea.append(nodo("p",banco.preguntas.pedidos.split("\n").find(t=>t.startsWith(id+"."))),
        nodo("p","Modelo · "+pedido(respuestas[id])),nodo("p","Referencia · "+pedido(esperado)));
      casos.append(linea);
    }
    div.append(casos);
  }
  function verSQL(div,n){
    const r=n.resultado, respuestas=JSON.parse(n.original);
    div.append(nodo("strong",r.cierres.length+" / 10 cierres correctos","datoPrincipal"),
      nodo("p",n.principal_completo?r.diagnosticos.length+" de 4 incidencias bien explicadas.":"SQL parcial · Dejó las cuatro incidencias sin responder. No se puntúan como errores."));
    for(const [id,v] of Object.entries(banco.sql.cierres)){
      if(!r.cierres.includes(id))div.append(nodo("p","Cierre "+id.slice(1)+" · Calculó "+respuestas[id][0]+" € en vez de "+v[0]+" €. Incluyó "+respuestas[id][1].join(", ")+" y se esperaban las facturas "+v[1].join(", ")+".","riesgo"));
    }
    for(const id of Object.keys(r.diferencias)){
      div.append(nodo("p","Incidencia "+id.slice(1)+" · Propuso "+respuestas[id].join(" y ")+". Solo encaja "+banco.sql.incidencias[id].join(" y ")+".","riesgo"));
    }
    const t=r.prueba;
    div.append(nodo("p",t?"Eligió los cierres "+t.elegidos.join(", ")+". Detectan "+t.detectados+" de 21 versiones defectuosas y distinguen "+t.pares_separados+" de 231 pares.":"Dejó sin responder qué cierres conservar para detectar fallos futuros."));
    const d=detalle("Ver los cálculos y los diagnósticos");
    const describir=v=>v===null?"sin respuesta":typeof v[0]==="number"?v[0]+" € · facturas "+v[1].join(", "):v.join(" y ");
    for(const [id,v] of Object.entries({...banco.sql.cierres,...banco.sql.incidencias})){
      d.append(nodo("p",(id[0]==="S"?"Cierre ":"Incidencia ")+id.slice(1)+" · "+describir(respuestas[id])+
        (n.estados[id]==="abstencion"||Object.hasOwn(r.diferencias,id)||id[0]==="S"&&!r.cierres.includes(id)?" · Referencia "+describir(v):" ✓")));
    }
    div.append(d);
  }
  function ejemploPedido(){
    const div=nodo("div","","hallazgo");
    const ref=banco.pedidos.P12;
    const v=JSON.parse(banco.perfiles.luna_alto.pedidos.original).P12;
    div.append(nodo("h2","El pedido que se habría cobrado de menos"),
      nodo("p","En el pedido 12, Luna calculó bien las cantidades finales y lo aprobó por "+euros(v[3]+v[4])+". El importe correcto era "+euros(ref.total)+". La diferencia de "+euros(ref.total-v[3]-v[4])+" habría pasado sin revisión."),
      nodo("p","Tras los cambios quedan 4, 3 y 5 cajas de cada producto. Con el descuento del 7,5 % y el redondeo por línea, la suma es "+ref.netos.map(euros).join(" + ")+" = "+euros(ref.total)+". El envío es gratis."));
    return div;
  }
  function ejemploSQL(){
    const div=nodo("div","","hallazgo");
    const v=banco.sql.totales_por_version;
    div.append(nodo("h2","Detectar un fallo y localizarlo son dos pasos distintos"),
      nodo("p","En la incidencia 4 se observaron 140 € en el cierre 9 y 95 € en el 10. Astra con esfuerzo medio admitió otra causa, BC. Esa combinación habría dado "+v.BC[8]+" € en el cierre 9. Solo AC encaja."),
      nodo("p","En otra pregunta, Astra medio eligió los cierres 1, 6 y 9 para vigilar el sistema. Detectan los 21 programas defectuosos, pero dos dan exactamente los mismos importes. Prueba a cambiar el último cierre."),
      nodo("p","BC y CF comparten un fallo al sumar pagos iguales. BC también omite las devoluciones y CF compensa deudas entre facturas."));
    const valor=nodo("p","","pruebaCierres");
    valor.setAttribute("aria-live","polite");
    const boton=nodo("button","","link13");
    boton.type="button";
    function pintar(ultimo){
      const ids=[1,6,ultimo];
      const importes=k=>ids.map(i=>v[k][i-1]+" €").join("  /  ");
      valor.textContent="Cierres "+ids.join(", ")+"\nBC   "+importes("BC")+"\nCF   "+importes("CF")+"\n"+
        (ultimo===9?"Los resultados coinciden.":"El cierre 10 permite distinguirlos.");
      boton.textContent=ultimo===9?"Cambiar el cierre 9 por el 10 →":"Volver a la selección del modelo";
      boton.onclick=()=>pintar(ultimo===9?10:9);
    }
    pintar(9);
    div.append(valor,boton);
    return div;
  }
  function mostrar(k){
    const pedidos=k==="pedidos", sufijo=pedidos?"Pedidos":"SQL";
    const caja=$("avanzado"+sufijo), anterior=$("anterior"+sufijo);
    const opciones=lista(), con=opciones.filter(o=>o.perfil), sin=opciones.filter(o=>!o.perfil);
    const guardadas=documento?.[k]?.series||[];
    caja.replaceChildren();
    caja.hidden=!opciones.length;
    anterior.open=anterior.dataset.solicitado==="si" || !con.length || guardadas.some(s=>!s.archivo) ||
      [...$("form"+sufijo).querySelectorAll("textarea")].some(t=>t.value.trim());
    anterior.querySelector("summary").textContent=(pedidos?"Otra prueba · 18 pedidos":"Otras pruebas · Agua y cobros")+
      (guardadas.length?" · "+guardadas.length+(guardadas.length===1?" respuesta guardada":" respuestas guardadas"):" · Añadir respuestas propias");
    if(!opciones.length)return;
    caja.append(nodo("div","Archivo avanzado · Codex · 22 dic 2026","kicker"));
    if(sin.length){
      const aviso=nodo("div","","sinDatos");
      aviso.append(nodo("p",con.length?"Sin prueba avanzada para estas opciones":"Ninguna de estas opciones tiene pruebas avanzadas guardadas."));
      for(const {s,propia} of sin){
        const estado=Object.values(s.formularios).find(v=>v!=="recibido");
        aviso.append(nodo("p",nombre(s)+" · "+(propia?"No participó en esta tanda.":
          estado?"Prueba general pendiente o incompleta. "+situaciones[estado]+".":"Ejecución ajena al archivo de referencia.")));
      }
      aviso.append(enlace("Elegir una pareja con datos →","nuevo"),enlace("Volver a la prueba general →","resultados"));
      caja.append(aviso);
    }
    if(!con.length)return;
    caja.append(nodo("p",pedidos?
      "Una distribuidora recibe 14 pedidos con cambios de cantidad, descuentos y portes. ¿Puede la IA calcular el cobro y decidir cuándo hace falta una revisión humana?":
      "Una empresa quiere saber cuánto le deben sus clientes. Cada cierre indica la deuda en una fecha. La IA calcula 10 cierres, investiga 4 incidencias y elige qué cierres repetir para descubrir futuros fallos."));
    if(!pedidos)caja.append(nodo("p","Comparamos el programa correcto con 21 versiones defectuosas. Hay 231 parejas posibles entre las 22 versiones. Para localizar un fallo, cada pareja debe dar importes distintos en al menos un cierre elegido."));
    const rejilla=nodo("div","","comparativa");
    for(const {s,perfil} of con){
      const n=perfil[k], fila=nodo("article","");
      fila.append(nodo("h2",nombre(s)));
      if(pedidos)verPedido(fila,n);else verSQL(fila,n);
      fila.append(originales(n));
      rejilla.append(fila);
    }
    if(pedidos&&con.some(o=>o.s.archivo==="luna_alto"))caja.append(ejemploPedido());
    if(!pedidos&&con.some(o=>o.s.archivo==="63_astra_medio"))caja.append(ejemploSQL());
    caja.append(rejilla,nodo("p","El JSON guarda el estudio. Las pruebas avanzadas se consultan en esta versión de Inference Lab.","avisoGuardado"));
    if(con.length>1&&con.every(o=>pedidos?o.perfil.pedidos.resultado.exactas===14:o.perfil.sql.resultado.prueba?.minima&&o.perfil.sql.resultado.diagnosticos.length===4)){
      caja.append(nodo("p","Todas las opciones con datos resolvieron esta prueba. Con esta muestra no podemos saber si subir el esfuerzo mejora el resultado.","acierto"));
    }
    const fuente=detalle("Cómo se hizo la prueba y qué se preguntó");
    fuente.append(nodo("p","Una respuesta por configuración y tarea, con datos ficticios. El corrector de Python aplicó las mismas reglas a todas. Una respuesta incorrecta cuenta como fallo. Una abstención queda señalada aparte. Un error de conexión no se puntúa."),
      nodo("p","Codex · "+banco.fecha+" · "+banco.version+". Modelo y esfuerzo solicitados, sin confirmación independiente del modelo efectivo. Esta tanda es distinta de la prueba general. Las respuestas avanzadas se leen del archivo local de la aplicación al reabrir el estudio y no se copian al JSON."),
      nodo("pre",banco.preguntas[k]),nodo("small","Cuestionario · SHA-256 "+con[0].perfil[k].cuestionario_sha256));
    caja.append(fuente);
  }
  return {cobertura,inicio,textoMenu,resumen,mostrar,autentica,hayReferencia};
})();
