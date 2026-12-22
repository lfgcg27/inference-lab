"use strict";

const sqlEstudio=(()=>{
  const consultas=estudio.consultas;
  const codigos=Object.keys(consultas);
  const letras=[..."ABCDEF"];
  const titulos={P02:"Facturación",Q04:"Cobros"};
  const fallos={
    P02:["Ignora una tarifa que empieza hoy","Cobra una tarifa que vence hoy",
      "Descarta tarifas sin fecha de fin","Elige la revisión más antigua en un empate",
      "Da prioridad a la tarifa más antigua","Ignora las cuotas de cero euros"],
    Q04:["Cuenta facturas en lugar de clientes","Cuenta como pendiente una factura pagada",
      "Olvida facturas sin movimientos","Suma una sola vez dos pagos iguales",
      "Incluye movimientos anulados","Omite devoluciones y otros importes negativos"]
  };

  function evaluarSerie(serie){
    const {respuestas}=leerSerie(serie,codigos,["P","Q"],true);
    return codigos.map(codigo=>{
      const estado=serie.formularios[codigo[0]];
      const pruebas=respuestas[codigo];
      const caso=consultas[codigo];
      const r=corregirSQL(caso,pruebas);
      let mensaje="";
      if(estado!=="recibido")mensaje="Sin evaluar. "+situaciones[estado]+".";
      else if(pruebas==null)mensaje="El modelo dejó este ejercicio en blanco.";
      else if(!r.valida)mensaje="Formato inválido. Se esperan pares de número de ejemplo y resultado entero, sin repetir ejemplos.";
      return {codigo,pruebas,estado,mensaje,...r};
    });
  }

  function valor(codigo,n){
    if(codigo==="P02")return n+" €";
    return cantidad(n,"cliente","clientes");
  }

  function explicar(fila,resultado,boton){
    for(const b of $("resumenSQL").querySelectorAll("button"))b.setAttribute("aria-pressed",b===boton);
    const {codigo,pruebas,mensaje,total,errores,detecciones}=resultado;
    const {minimo,filas,enunciado}=consultas[codigo];
    $("tituloSQL").textContent=titulos[codigo]+" · "+fila;
    $("enunciadoSQL").textContent=enunciado;
    $("originalSQL").textContent=pruebas===undefined?"Sin respuesta registrada":JSON.stringify(pruebas);
    $("fallosSQL").replaceChildren();
    $("escenariosSQL").replaceChildren();
    $("balanceSQL").textContent=mensaje;
    if(mensaje)return;
    const balance=["Detectó "+total+" de 6 fallos con "+cantidad(pruebas.length,"prueba","pruebas")+"."];
    if(resultado.optima)balance.push("Es una solución óptima.");
    else if(resultado.completa)balance.push("Bastaban "+minimo+" pruebas.");
    else if(errores.length)balance.push("Descartamos "+cantidad(errores.length,"cálculo incorrecto.","cálculos incorrectos."));
    $("balanceSQL").textContent=balance.join(" ");
    for(const [i,ejemplos] of detecciones.entries()){
      const linea=nodo("div","",ejemplos.length?"acierto":"error");
      const detalle=ejemplos.length?(ejemplos.length===1?"Ejemplo ":"Ejemplos ")+ejemplos.join(", "):"Sin detectar";
      linea.append(nodo("span",letras[i]+" · "+fallos[codigo][i]),nodo("strong",detalle));
      $("fallosSQL").append(linea);
    }
    $("escenariosSQL").append(nodo("h3","Cálculos del modelo"));
    for(const [id,prediccion] of pruebas){
      const esperado=filas[id-1][0];
      const texto="Ejemplo "+id+" · Predijo "+valor(codigo,prediccion);
      const resumen=prediccion===esperado?texto+" y acertó.":texto+". El resultado correcto era "+valor(codigo,esperado)+".";
      $("escenariosSQL").append(nodo("p",resumen,prediccion===esperado?"acierto":"error"));
    }
  }

  function resumen(bloque){
    $("informeSQL").hidden=!bloque;
    $("resumenSQL").replaceChildren();
    if(!bloque)return;
    let inicial;
    bloque.series.forEach((serie,i)=>{
      const nombre=etiqueta(serie,i);
      const fila=nodo("tr","");
      const etiquetaFila=nodo("th",nombre);
      etiquetaFila.scope="row";
      const origen=serie.captura==="simulada"?"Simulación":serie.canal;
      etiquetaFila.append(nodo("small",origen+" · "+serie.fecha));
      fila.append(etiquetaFila);
      for(const r of evaluarSerie(serie)){
        const celda=nodo("td","");
        const puntuacion=r.estado==="recibido"?r.total+" / 6":"Sin evaluar";
        const boton=nodo("button",puntuacion);
        boton.type="button";
        boton.setAttribute("aria-label",[nombre,titulos[r.codigo],puntuacion].join(" · "));
        boton.onclick=()=>{
          explicar(nombre,r,boton);
          $("detalleSQL").focus({preventScroll:true});
          $("detalleSQL").scrollIntoView({block:"start"});
        };
        let nota="";
        if(r.optima)nota="Óptima";
        else if(r.completa)nota="Completa";
        else if(r.estado!=="recibido")nota="Incidencia";
        else if(r.pruebas==null)nota="En blanco";
        else if(!r.valida)nota="Formato inválido";
        else if(r.errores.length)nota="Error de cálculo";
        else nota="Incompleta";
        celda.append(boton,nodo("small",nota));
        fila.append(celda);
        if(!inicial)inicial=()=>explicar(nombre,r,boton);
      }
      $("resumenSQL").append(fila);
    });
    inicial();
  }

  function mensaje(clave,texto){
    const bloque=nodo("div","","sqlMensaje");
    const botones=nodo("div","","actions13");
    const nombre=clave==="sql-2"?"cuestionario":"mensaje "+clave;
    const copiar=nodo("button","Copiar "+nombre);
    const descargarTexto=nodo("button","Descargar texto ↓");
    const estado=nodo("small","");
    estado.setAttribute("role","status");
    copiar.type=descargarTexto.type="button";
    copiar.onclick=async()=>{
      try{
        await navigator.clipboard.writeText(texto);
        estado.textContent="Copiado.";
      }catch{
        estado.textContent="Descarga el texto para copiarlo.";
      }
    };
    descargarTexto.onclick=()=>descargar("prueba-"+clave+".txt",texto);
    botones.append(copiar,descargarTexto,estado);
    const etiqueta=nodo("label",clave==="sql-2"?"Respuesta del chat":"Respuesta al mensaje "+clave);
    const campo=nodo("textarea","");
    campo.required=true;
    campo.rows=4;
    campo.spellcheck=false;
    campo.name=clave;
    etiqueta.append(campo);
    bloque.append(botones,etiqueta);
    return bloque;
  }

  function entregas(form,historico){
    if(!historico){
      const texto=form.elements["sql-2"].value;
      const respuesta=objeto(texto);
      exigir(codigos.some(k=>Object.hasOwn(respuesta,k)),"Pega la respuesta que contiene P02 o Q04.");
      return [texto];
    }
    return codigos.map(codigo=>{
      const letra=codigo[0];
      const respuesta=objeto(form.elements[letra].value);
      exigir(Object.keys(respuesta).every(k=>estudio.ids_regresion[letra].includes(k)),
        "Revisa el mensaje "+letra+". Contiene respuestas de otro cuestionario.");
      exigir(Object.hasOwn(respuesta,codigo),"Falta "+codigo+" en la respuesta "+letra+".");
      return JSON.stringify({[codigo]:respuesta[codigo]});
    });
  }

  function mostrar(bloque,hayEstudio){
    menuLab.volver($("volverSQL"),hayEstudio);
    $("coberturaSQL").textContent=explicarCobertura("sql");
    $("guardarSQL").hidden=!bloque;
    $("guardarSQL").onclick=()=>$("save").click();
    const historico=bloque?.protocolo==="regresion-pq";
    const banco=historico?estudio.modulos.sql:estudio.modulos.sql2;
    const {protocolo,version,corrector}=banco;
    const cuestionario=estudio.cuestionarios[protocolo];
    const form=$("formSQL");
    const mensajes=$("mensajesSQL");
    if(mensajes.dataset.protocolo!==protocolo){
      mensajes.dataset.protocolo=protocolo;
      $("nuevaPruebaSQL").open=!bloque;
      mensajes.replaceChildren(...(historico?Object.entries(cuestionario):[[protocolo,cuestionario]])
        .map(([k,texto])=>mensaje(k,texto)));
    }
    $("protocoloSQL").textContent=historico?
      "El estudio histórico usó dos mensajes con cuatro ejercicios cada uno. Abre un chat nuevo por mensaje con el mismo modelo. Conservaremos solo las respuestas de SQL.":
      "Copia el cuestionario en un chat nuevo. Contiene los dos ejercicios. Pega la respuesta completa en JSON para evaluarla aquí.";
    $("estadoSQL").textContent="";
    $("errorSQL").textContent="";
    resumen(bloque);
    form.onsubmit=async event=>{
      event.preventDefault();
      const evaluar=form.querySelector("[type=submit]");
      if(evaluar.disabled)return;
      evaluar.disabled=true;
      $("errorSQL").textContent="";
      try{
        const anteriores=bloque?.series??[];
        const serie=serieManual(form,anteriores,{P:"recibido",Q:"recibido"},entregas(form,historico));
        const nuevo={protocolo,version,corrector,series:[...anteriores,serie]};
        await guardarBloque("sql",nuevo);
        for(const campo of mensajes.querySelectorAll("textarea"))campo.value="";
        mostrar(nuevo,true);
        $("nuevaPruebaSQL").open=false;
        $("estadoSQL").textContent="Añadido "+serie.modelo+". Pulsa «Guardar estudio» para conservar el estudio.";
        $("resumenSQL").lastElementChild.querySelector("button").click();
      }catch(error){
        $("errorSQL").textContent=error.message;
      }finally{
        evaluar.disabled=false;
      }
    };
  }
  return {mostrar,evaluarSerie};
})();
