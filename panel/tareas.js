"use strict";
// Guía de lectura. Las respuestas y la corrección siguen en el banco original.
const tareas = {
 "01":["Cargar un camión","Hay que elegir seis bultos sin superar el límite de peso y respetando varias condiciones. ¿Cuántas combinaciones sirven?",["Grupos válidos","Pesos totales distintos","Grupos con la carga máxima"]],
 "02":["Clasificar casos","Hay que elegir a partir de qué puntuación marcar un caso como positivo, equilibrando falsas alarmas y casos que se escapan.",["Puntuación de corte","Numerador de F1","Denominador de F1"]],
 "03":["Simular una caché","Un programa guarda hasta tres datos para reutilizarlos. Hay que seguir qué datos caducan, cuáles se recuperan y cuáles se eliminan.",["Aciertos de la caché","Suma de caducidades desalojadas","Primera clave","Segunda clave","Tercera clave"]],
 "04":["Mover letras","Hay cuatro filas de letras. Unas reglas indican qué letra mover, dónde ponerla y cuándo invertir una fila. ¿Cómo quedan al terminar?",["Primera fila","Segunda fila","Tercera fila","Cuarta fila"]],
 "05":["Revisar saldos","Hay movimientos que corrigen otros anteriores. Hay que aplicar la última versión de cada uno y rechazar los que dejen una cuenta en negativo.",["Saldo de A","Saldo de B","Saldo de C","Suma de números de movimientos rechazados"]],
 "06":["Programar trabajos","Una máquina debe terminar siete trabajos. Cambiar de grupo lleva tiempo y cada retraso cuesta dinero. ¿Qué orden minimiza las multas?",["Multa mínima","Orden de los trabajos","Órdenes con esa multa"]],
 "07":["Ordenar nueve letras","Algunas letras tienen que ir antes que otras y dos no pueden quedar juntas. Hay que contar los órdenes posibles y los cambios de grupo.",["Órdenes válidos","Con cuatro cambios","Con el mínimo de cambios"]],
 "08":["Sumar datos en SQL","Una consulta agrupa valores de días próximos y calcula tres totales. Hay que predecir los tres números que devolverá SQLite.",["Primer total","Segundo total","Tercer total"]],
 "09":["Seguir un programa","Una función de Python mueve y transforma números en una lista. Hay que calcular dos sumas y los tres primeros valores finales.",["Suma del registro","Suma de la lista","Primer valor","Segundo valor","Tercer valor"]],
 "10":["Decidir accesos","Varias reglas permiten o deniegan el acceso según cómo empiece cada código. Manda la coincidencia más larga. Hay que listar las posiciones permitidas.",[]],
 "11":["Cuadrar facturas","Hay tres pagos y doce facturas. Cada pago cubre exactamente tres facturas y ninguna puede usarse dos veces. ¿Qué facturas corresponden a cada pago?",["Repartos posibles","Primer pago","Segundo pago","Tercer pago"]],
 "12":["Planificar producción","Una fábrica debe cubrir seis semanas de pedidos. Producir, arrancar y almacenar tienen un coste. Hay que encontrar el plan más barato.",["Coste mínimo","Unidades por semana","Planes de coste mínimo"]]
};
function tarea(k){return tareas[k.slice(1)]}
function nombrePregunta(k){return tarea(k)[0]+" · "+k}
function leerRespuesta(k,valor){
  if(valor===undefined||valor===null)return "Sin respuesta";
  if(!Array.isArray(valor))return JSON.stringify(valor);
  if(!valor.length)return "Lista vacía";
  const etiquetas=tarea(k)[2];
  if(!etiquetas.length)return "Posiciones permitidas · "+valor.join(", ");
  return valor.map((v,i)=>{
    const etiqueta=etiquetas[i]||"Valor extra";
    const mostrar=k.endsWith("12")&&i===1&&typeof v==="string"&&/^\d{6}$/.test(v)?[...v].join(" · "):JSON.stringify(v);
    return etiqueta+" · "+mostrar;
  }).join("\n");
}
// Comparar un valor concreto evita tener que descifrar dos listas casi iguales.
function explicarFallo(k,valor,correcta){
  if(!Array.isArray(valor))return "La respuesta no tiene el formato solicitado.";
  const i=correcta.findIndex((v,j)=>JSON.stringify(v)!==JSON.stringify(valor[j]));
  if(i<0)return "Incluyó más valores de los pedidos.";
  const campo=tarea(k)[2][i]||"Posición permitida nº "+(i+1);
  return campo+" · "+(i>=valor.length?"faltó el dato":"respondió "+JSON.stringify(valor[i]))+". Se esperaba "+JSON.stringify(correcta[i])+".";
}
