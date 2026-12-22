"use strict";

// La demostración permite dejar una casilla sin completar durante la edición.
function corregirSQL(caso, pruebas, enEdicion=false) {
  const {filas,minimo}=caso;
  const detecciones=Array.from({length:6},()=>[]);
  const errores=[];
  const seleccionados=new Set();
  const valida=Array.isArray(pruebas) && pruebas.length>0 && pruebas.length<=filas.length &&
    pruebas.every(par=>{
      if(!Array.isArray(par)||par.length!==2)return false;
      const [id,valor]=par;
      if(!Number.isSafeInteger(id)||id<1||id>filas.length||seleccionados.has(id))return false;
      seleccionados.add(id);
      return Number.isSafeInteger(valor)||(enEdicion&&valor===null);
    });
  if(valida){
    for(const [id,valor] of pruebas){
      const [referencia,...variantes]=filas[id-1];
      if(valor!==referencia)errores.push(id);
      else variantes.forEach((v,i)=>{if(v!==referencia)detecciones[i].push(id)});
    }
  }
  const total=detecciones.filter(grupo=>grupo.length).length;
  const completa=total===6 && !errores.length;
  return {valida,detecciones,errores,total,completa,optima:completa&&pruebas.length===minimo};
}
