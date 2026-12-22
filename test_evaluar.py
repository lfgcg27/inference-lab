"""Pruebas del banco ampliado con sesiones ficticias y archivos temporales."""

from collections import Counter
from itertools import combinations, permutations, product
import json
from pathlib import Path
import tempfile
import unittest

from evaluar import leer, MODOS, NIVELES, REGLAS, coincide, construir, enunciado, huella, preparar, puntuar


class BancoAmpliado(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.banco = construir()
        cls.control = leer(Path(__file__).with_name("control-2c.json"))
        cls.version = huella([REGLAS, cls.banco])
        cls.quick = dict(list(cls.banco.items())[:2])
        cls.casos = {(c["area"], c["indice"]): c for bloque in cls.banco.values()
                     for c in bloque.values()}

    def setUp(self):
        temporal = tempfile.TemporaryDirectory()
        self.addCleanup(temporal.cleanup)
        self.ruta = Path(temporal.name) / "ensayo"

    def simular(self, seleccion):
        preparar(self.ruta, seleccion, self.version)
        ficha = self.ruta / "ficha.json"
        datos = json.loads(ficha.read_text())
        datos.update(modelo_solicitado="simulado", esfuerzo="prueba", fecha="2026-12-17")
        ficha.write_text(json.dumps(datos), encoding="utf-8")
        for n, bloque in seleccion.items():
            respuestas = {k: self.control[k] for k in bloque}
            (self.ruta / f"{n}.json").write_text(json.dumps(respuestas), encoding="utf-8")

    def test_version_congelada(self):
        # Actualizar solo tras revisar cambios en reglas, textos, orden o claves.
        self.assertEqual(self.version, "eecf3038626ea298594112eb35ce9a50e56e29c78aa13779a21568aab8972916")

    def test_control_independiente(self):
        # Se cargan las respuestas del control ciego, sin generarlas desde el corrector.
        ids = {k for bloque in self.banco.values() for k in bloque}
        self.assertEqual(ids, set(self.control))
        for bloque in self.banco.values():
            for k, caso in bloque.items():
                with self.subTest(id=k):
                    self.assertTrue(coincide(self.control[k], caso["respuesta"]))

    def test_distancia_exacta_en_circulo(self):
        # Fijamos a 0 y asignamos asiento a las personas 1 a 7. Los reflejos cuentan.
        cuentas = Counter()
        for a, b, c, d, e, f, g in permutations(range(1, 8)):
            if 4 not in (a, c, e, g) or abs(a-b) == 1:
                continue
            if abs(d-f) != 1 and abs(d-g) != 1:
                continue
            cuentas[min(abs(c-e), 8-abs(c-e))] += 1
        self.assertEqual(cuentas[2], self.casos["razonamiento", 17]["respuesta"])
        self.assertEqual(sum(cuentas[n] for n in (2, 3, 4)), 680)

    def test_giro_en_cada_ronda(self):
        def simular(giro_frecuente):
            v = [1, 2, 3, 4, 5, 6]
            for ronda in range(7):
                # Para cada destino, contar lo que recibe de sus dos vecinos.
                v = [max(0, x-2) + (min(2, izq) if izq % 2 else 0)
                     + (min(2, der) if der % 2 == 0 else 0)
                     for izq, x, der in zip(v[-1:]+v[:-1], v, v[1:]+v[:1])]
                if giro_frecuente or ronda == 6:
                    inicio = v.index(min(v))
                    v = v[inicio:] + v[:inicio]
            return v
        self.assertEqual(simular(True), self.casos["instrucciones", 22]["respuesta"])
        self.assertNotEqual(simular(True), simular(False))

    def test_redondeo_de_medio_centimo(self):
        # Milésimas de euro por unidad. El redondeo bancario daría otro resultado.
        a = 3 * 1150 * 9 // 10
        b = 2 * 475
        self.assertEqual(a % 10, 5)
        total = (a + 5) // 10 + (b + 5) // 10
        self.assertEqual(total, self.casos["extraccion", 8]["respuesta"])
        self.assertNotEqual(round(a / 10) + round(b / 10), total)

    def test_limpiezas_entre_retratos(self):
        cantidad = self.casos["planificacion", 7]["respuesta"]
        self.assertEqual(22*cantidad + 5*(cantidad-1), 184)
        self.assertGreater((22+5)*cantidad, 184)

    def test_cobertura_con_bonos(self):
        # Buscar desde cada día de demanda, sin reutilizar la recurrencia del banco.
        dias = {1, 3, 4, 7, 8, 10}
        opciones = [(set(range(d, d+n)), precio) for d in dias
                    for n, precio in ((1, 12), (3, 21), (7, 44))]
        costes = {frozenset(): 0}
        for cubiertos, precio in opciones:
            for previos, coste in list(costes.items()):
                nuevos = previos | (cubiertos & dias)
                costes[nuevos] = min(costes.get(nuevos, 10**6), coste + precio)
        optimo = costes[frozenset(dias)]
        self.assertEqual(optimo, self.casos["planificacion", 13]["respuesta"])
        self.assertLess(optimo, 12*len(dias))

    def test_coste_de_activar_segundo_centro(self):
        # Centro 1 solo frente a la mejor combinación mixta factible.
        uno = 4*2 + 5*6 + 3*3
        ambos = 4*2 + 5*2 + 3*3
        self.assertLess(ambos, uno)
        self.assertGreater(ambos + 23, uno)
        self.assertEqual(uno, self.casos["planificacion", 16]["respuesta"])

    def test_sustitucion_cambia_la_decision(self):
        # Márgenes netos por proyecto, tras deducir costes de ejecución.
        pares = ["".join(p) for p in combinations("ABCDE", 2)]
        mercados = [dict(zip("ABCDE", m)) for m in ((9, 5, 3, 4, 7), (1, 4, 7, 5, 1))]

        def mejor(sustituir):
            garantia = {}
            for par in pares:
                beneficios = []
                for mercado in mercados:
                    base = sum(mercado[k] for k in par)
                    if sustituir:
                        mejora = max(mercado[k] for k in mercado if k not in par)
                        mejora -= min(mercado[k] for k in par) + 4
                        base += max(0, mejora)
                    beneficios.append(base)
                garantia[par] = min(beneficios)
            return max(pares, key=garantia.get)

        self.assertEqual(mejor(False), "BD")
        self.assertEqual(mejor(True), self.casos["planificacion", 23]["respuesta"])
        self.assertNotEqual(mejor(False), mejor(True))

    def test_cobertura(self):
        self.assertEqual(len(self.casos), 144)
        self.assertEqual(len({c["pregunta"] for c in self.casos.values()}), 144)
        for bloque in self.banco.values():
            self.assertEqual(sorted(Counter(c["area"] for c in bloque.values()).values()), [2]*6)
            self.assertEqual(len(bloque), 12)
            texto = enunciado(bloque)
            for k, c in bloque.items():
                self.assertIn(k + "\n" + c["pregunta"], texto)
                self.assertNotIn('"respuesta":', texto)

    def test_dificultad_prevista(self):
        for modo, cantidades in (("quick", [2,5,7,6,4]), ("standard", [7,15,21,18,11]),
                                 ("deep", [14,29,43,36,22])):
            seleccion = list(self.banco.values())[:MODOS[modo]]
            total = Counter(c["nivel"] for grupo in seleccion for c in grupo.values())
            self.assertEqual([total[n] for n in NIVELES], cantidades)

    def test_posicion_equilibrada(self):
        for i in range(12):
            apariciones = Counter(list(b.values())[i]["area"] for b in self.banco.values())
            self.assertEqual(sorted(apariciones.values()), [2]*6)

    def test_ampliacion_sin_perder_respuestas(self):
        self.simular(self.quick)
        archivos = {p: p.read_bytes() for p in self.ruta.iterdir()}
        preparar(self.ruta, self.banco, self.version)
        self.assertEqual(len(list(self.ruta.glob("*.txt"))), 12)
        self.assertTrue(all(p.read_bytes() == datos for p, datos in archivos.items()))
        self.assertEqual(puntuar(self.ruta, self.quick, self.version)["aciertos"], 24)
        with self.assertRaises(FileNotFoundError):
            puntuar(self.ruta, self.banco, self.version)

    def test_simulacion_y_error_localizado(self):
        self.simular(self.banco)
        self.assertEqual(puntuar(self.ruta, self.banco, self.version)["aciertos"], 144)
        archivo = self.ruta / "01.json"
        respuestas = json.loads(archivo.read_text())
        respuestas["F01_01"] = None
        archivo.write_text(json.dumps(respuestas), encoding="utf-8")
        informe = puntuar(self.ruta, self.banco, self.version)
        self.assertEqual(informe["errores"], ["F01_01"])
        self.assertEqual(informe["areas"]["razonamiento"]["aciertos"], 23)
        self.assertEqual(informe["niveles"]["extrema"]["aciertos"], 21)

    def test_impide_mezclar_versiones_y_ediciones(self):
        self.simular(self.quick)
        with self.assertRaises(ValueError):
            puntuar(self.ruta, self.quick, "otra")
        texto = self.ruta / "01.txt"
        texto.write_text("editado", encoding="utf-8")
        with self.assertRaises(ValueError):
            preparar(self.ruta, self.quick, self.version)
        self.assertEqual(texto.read_text(), "editado")
        with self.assertRaises(ValueError):
            puntuar(self.ruta, self.quick, self.version)

    def test_incompleto_duplicado_y_no_finito(self):
        self.simular(self.quick)
        for bruto in ('{}', '{"x":1,"x":2}', '{"x":NaN}'):
            (self.ruta / "01.json").write_text(bruto, encoding="utf-8")
            with self.assertRaises(ValueError):
                puntuar(self.ruta, self.quick, self.version)

    def test_tipos_estrictos(self):
        for respuesta in ([True], [1.0], ["1"], 1, [1, 0]):
            self.assertFalse(coincide(respuesta, [1]))
        self.assertTrue(coincide([None, 0, "Río"], [None, 0, "Río"]))
        self.assertFalse(coincide("Rio", "Río"))

    def test_binarios_por_combinaciones(self):
        total = 0
        for indices in combinations(range(16), 7):
            n = sum(2**i for i in indices)
            total += n % 7 == 3 and "111" not in bin(n)
        self.assertEqual(total, self.casos["razonamiento", 21]["respuesta"])

    def test_abonos_solucion_unica(self):
        valores = dict(zip("ABCDEFGHIJ", range(14, 4, -1)))
        pares = ["".join(p) for p in combinations(valores, 2)]
        opciones = [[p for p in pares if sum(valores[k] for k in p) == importe]
                    for importe in range(17, 22)]
        validas = [list(p) for p in product(*opciones) if len(set("".join(p))) == 10
                   and "A" in p[1]+p[3] and "J" not in p[0] and "E" not in p[4]]
        self.assertEqual(validas, [self.casos["extraccion", 23]["respuesta"]])

    def test_mayor_solucion_unica(self):
        soluciones = []
        ordenes = list(permutations((9, 11, 14, 16)))
        for (mar, luz, sol, paz), (sur, rio, valle, faro), (p, q, r, s) in product(ordenes, repeat=3):
            if (valle == q+2 and sur == mar+5 and valle < paz < p and faro > luz
                    and s != sur and sur < p):
                nombres = {mar:"Mar", luz:"Luz", sol:"Sol", paz:"Paz"}
                sedes = {sur:"Sur", rio:"Río", valle:"Valle", faro:"Faro"}
                codigos = {p:"P", q:"Q", r:"R", s:"S"}
                soluciones.append([f"{nombres[n]} {sedes[n]} {codigos[n]}" for n in sorted(nombres)])
        self.assertEqual(soluciones, [self.casos["extraccion", 24]["respuesta"]])
