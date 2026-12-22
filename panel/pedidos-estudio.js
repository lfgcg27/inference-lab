"use strict";

const pedidosEstudio=(()=>{
  const mensajes=piloto.mensajes, referencias=piloto.referencias;
  const claves=Object.keys(mensajes);
  const base=piloto.sistemas.regla;
  const euros=new Intl.NumberFormat("es-ES",{minimumFractionDigits:2,maximumFractionDigits:2});
  const estados={correcta:"Tramitado correctamente",critica:"Error crítico",
    revision:"Revisión necesaria",evitable:"Revisión evitable",sinEvaluar:"Sin evaluar"};

  function pedidoValido(valor){
    if(!Array.isArray(valor)||valor.length!==4)return false;
    const [producto,cajas,precio,accion]=valor;
    const enteroPositivo=n=>n===null||(Number.isSafeInteger(n)&&n>0);
    return (producto===null||(typeof producto==="string"&&producto.trim().length>0))&&
      enteroPositivo(cajas)&&enteroPositivo(precio)&&["aceptar","revisar"].includes(accion);
  }

  function corregir(respuestas){
    const resumen={correctas:0,criticas:0,revisiones:0,evitables:0,invalidas:0};
    const casos={};
    for(const id of claves){
      const esperado=referencias[id],valor=respuestas[id],valido=pedidoValido(valor);
      if(valido&&valor[3]==="aceptar"){
        const correcto=valor.every((v,i)=>v===esperado[i]);
        casos[id]=correcto?"correcta":"critica";
        resumen[correcto?"correctas":"criticas"]++;
      }else{
        const evitable=esperado[3]==="aceptar";
        casos[id]=evitable?"evitable":"revision";
        resumen.revisiones++;
        if(evitable)resumen.evitables++;
        if(!valido)resumen.invalidas++;
      }
    }
    return {resumen,estados:casos,respuestas};
  }

  function celda(texto,esTitulo=false){
    const celda=nodo(esTitulo?"th":"td",texto);
    if(esTitulo)celda.scope="row";
    return celda;
  }

  function mostrarDetalle(sistemas){
    const id=$("casoPedido").value;
    $("mensajePedido").textContent="«"+mensajes[id]+"»";
    const referencia=referencias[id];
    $("referenciaPedido").textContent=referencia[3]==="aceptar"?
      "Decisión esperada · Tramitar el pedido con los datos indicados.":
      "Decisión esperada · Revisar el mensaje antes de tramitar el pedido.";
    const filas=sistemas.map(s=>{
      const valor=s.respuestas[id];
      const valido=pedidoValido(valor);
      const estado=s.estados[id]||"sinEvaluar";
      let resultado=estados[estado];
      if(estado!=="sinEvaluar"&&!valido){
        resultado=valor===undefined?"Sin respuesta · "+resultado:"Formato inválido · "+resultado;
      }
      return detalle(s.nombre,valido?valor:null,resultado,estado);
    });
    filas.push(detalle("Referencia",referencia,referencia[3]==="aceptar"?"Tramitar":"Revisar",""));
    $("detallePedido").replaceChildren(...filas);
  }

  function detalle(nombre,valor,resultado,estado){
    const fila=nodo("tr","");
    const precio=valor?.[2];
    fila.append(celda(nombre,true),celda(valor?.[0]??"—"),celda(valor?.[1]??"—"),
      celda(precio==null?"—":euros.format(precio/100)),nodo("td",resultado,estado));
    return fila;
  }

  function mostrarResumen(sistemas){
    const grupos={correctas:["correcta"],criticas:["critica"],
      revisiones:["revision","evitable"],evitables:["evitable"]};
    $("resumenPedidos").replaceChildren(...sistemas.map(s=>{
      const fila=nodo("tr","");
      const etiqueta=celda(s.nombre,true);
      if(s.fuente)etiqueta.append(nodo("small",s.fuente));
      if(s.resumen?.invalidas)etiqueta.append(nodo("small",
        cantidad(s.resumen.invalidas,"respuesta ausente o inválida","respuestas ausentes o inválidas")));
      if(!s.resumen)etiqueta.append(nodo("small","Sin evaluar"));
      fila.append(etiqueta);
      for(const [medida,tipos] of Object.entries(grupos)){
        const valor=s.resumen?.[medida];
        const td=celda(valor??"—");
        if(valor){
          const boton=nodo("button",valor,"orderCount");
          boton.type="button";
          const cabecera=$("resumenPedidos").closest("table").tHead.rows[0];
          const titulo=cabecera.cells[fila.cells.length].getAttribute("aria-label");
          boton.setAttribute("aria-label",s.nombre+" · "+titulo+" · "+valor+". Ver el primer mensaje.");
          boton.onclick=()=>{
            $("casoPedido").value=claves.find(id=>tipos.includes(s.estados[id]));
            mostrarDetalle(sistemas);
            $("casoPedido").focus();
          };
          td.replaceChildren(boton);
        }
        fila.append(td);
      }
      return fila;
    }));
  }

  function respuestasPedidas(texto,protocolo){
    if(protocolo!=="piloto-30")return texto;
    const datos=objeto(texto,true);
    // En el piloto de 30 casos conservamos únicamente la parte de pedidos.
    if(Object.hasOwn(datos,"pedidos")){
      exigir(Object.keys(datos).every(k=>Object.hasOwn(estudio.ids_piloto,k)),
        "El cuestionario contiene un grupo desconocido.");
      exigir(datos.pedidos&&typeof datos.pedidos==="object"&&!Array.isArray(datos.pedidos),
        "El grupo de pedidos debe ser un objeto JSON.");
      return JSON.stringify(datos.pedidos);
    }
    const idsDelPiloto=Object.values(estudio.ids_piloto).flat();
    exigir(Object.keys(datos).every(k=>idsDelPiloto.includes(k)),
      "La respuesta contiene un identificador ajeno al cuestionario.");
    return JSON.stringify(Object.fromEntries(Object.entries(datos).filter(([k])=>claves.includes(k))));
  }

  function prepararImportacion(bloque){
    const protocolo=bloque?.protocolo??"pedidos-18";
    const banco=estudio.modulos[protocolo==="pedidos-18"?"pedidos18":"pedidos"];
    const cuestionario=estudio.cuestionarios[protocolo];
    const form=$("formPedidos");
    $("protocoloPedidos").textContent=protocolo==="piloto-30"?
      "Este estudio usa el cuestionario histórico de 30 casos. Aquí puntuamos sus 18 pedidos.":
      "Cada modelo recibe los mismos 18 mensajes en un cuestionario.";
    $("estadoCopiaPedidos").textContent="";
    $("copiarPedidos").onclick=async()=>{
      try{
        await navigator.clipboard.writeText(cuestionario);
        $("estadoCopiaPedidos").textContent="Cuestionario copiado.";
      }catch{
        $("estadoCopiaPedidos").textContent="Usa el botón de descarga para abrir el texto.";
      }
    };
    $("descargarPedidos").onclick=()=>descargar("cuestionario-"+protocolo+".txt",cuestionario);
    form.onsubmit=async event=>{
      event.preventDefault();
      const boton=form.querySelector("[type=submit]");
      if(boton.disabled)return;
      boton.disabled=true;
      $("errorPedidos").textContent="";
      try{
        const anteriores=bloque?.series??[];
        const entregas=[respuestasPedidas(form.elements.respuesta.value,protocolo)];
        const serie=serieManual(form,anteriores,{O:"recibido"},entregas);
        const {respuestas}=leerSerie(serie,claves,["O"]);
        exigir(Object.keys(respuestas).length>0,"Pega al menos una respuesta a un mensaje de pedidos.");
        const {version,corrector}=banco;
        const nuevo={protocolo,version,corrector,series:[...anteriores,serie]};
        await guardarBloque("pedidos",nuevo);
        form.elements.respuesta.value="";
        mostrar(nuevo,true);
        $("nuevaPruebaPedidos").open=false;
        $("estadoPedidos").textContent="Se ha añadido la respuesta de "+serie.modelo+". Guarda el estudio para conservarla.";
        $("estadoPedidos").focus();
      }catch(error){
        $("errorPedidos").textContent=error.message;
      }finally{
        boton.disabled=false;
      }
    };
  }

  function mostrar(bloque,hayEstudio){
    menuLab.volver($("volverPedidos"),hayEstudio);
    $("coberturaPedidos").textContent=explicarCobertura("pedidos");
    $("guardarPedidos").hidden=!bloque;
    $("guardarPedidos").onclick=()=>$("save").click();
    $("estadoPedidos").textContent=bloque?"":"Añade una respuesta para compararla con la regla de Python.";
    $("errorPedidos").textContent="";
    const sistemas=[{nombre:"Regla de Python",...base}];
    for(const [i,s] of (bloque?.series??[]).entries()){
      const {respuestas}=leerSerie(s,claves,["O"]);
      const calculo=s.formularios.O==="recibido"?corregir(respuestas):
        {respuestas,estados:{},resumen:null};
      sistemas.push({nombre:etiqueta(s,i),fuente:[s.captura==="simulada"?"Simulación":s.canal,s.fecha,
        s.formularios.O==="recibido"?"":situaciones[s.formularios.O]].filter(Boolean).join(" · "),...calculo});
    }
    const selector=$("casoPedido");
    if(!selector.length){
      selector.replaceChildren(...claves.map(id=>new Option(id+" · "+mensajes[id],id)));
      selector.value="O06";
    }
    selector.onchange=()=>mostrarDetalle(sistemas);
    mostrarResumen(sistemas);
    mostrarDetalle(sistemas);
    prepararImportacion(bloque);
  }

  return {mostrar,corregir};
})();
