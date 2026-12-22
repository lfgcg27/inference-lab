"""Comprobaciones independientes. No se usan respuestas de modelos ni servicios."""
from decimal import Decimal, ROUND_HALF_UP
from itertools import combinations
import json
import unittest

import conciliacion as sql
import corregir
import pedidos
import verificar


def python_saldos(c, d, fallos):
    """Implementación directa por factura, sin las consultas ni los reemplazos SQL."""
    saldos = {}
    for fid, cliente, alta, importe in sql.FACTURAS:
        if cliente != c or alta > d:
            continue
        pagos = []
        for factura, dia, pago, baja in sql.PAGOS:
            if factura != fid or dia > d:
                continue
            if baja is not None and baja <= d and "A" not in fallos:
                continue
            if pago < 0 and "B" in fallos:
                continue
            if "C" not in fallos or pago not in pagos:
                pagos.append(pago)
        if "E" in fallos and not pagos:
            continue
        creditos = sum(importe_abono for factura, dia, importe_abono in sql.ABONOS
                       if factura == fid and (dia <= d or "D" in fallos))
        saldos[fid] = importe - sum(pagos) - creditos
    positivos = {k: v for k, v in saldos.items() if v > 0}
    total = max(0, sum(saldos.values())) if "F" in fallos else sum(positivos.values())
    return total, positivos


def decimal_lineas(cajas):
    tarifa = [(640, 605), (950, 905), (475, 450)]
    netos = []
    for n, par in zip(cajas, tarifa, strict=True):
        dinero = Decimal(n * par[int(n > 5)])
        if sum(cajas) > 8:
            dinero -= dinero * Decimal("0.075")
        netos.append(int(dinero.quantize(Decimal("1"), rounding=ROUND_HALF_UP)))
    return netos


def modelo_pedidos():
    return {k: v["valor"] for k, v in pedidos.referencias().items()}


def modelo_sql():
    datos = {}
    for i, (c, d) in enumerate(sql.CIERRES, 1):
        total, facturas = python_saldos(c, d, "")
        datos[f"S{i}"] = [total, sorted(facturas, reverse=True)]
    return dict(datos, I1=["CD"], I2=["EF"], I3=["BE","AF"], I4=["AC"], T=[10, 6, 1])


class Pedidos(unittest.TestCase):
    def test_cantidades_finales_y_motivos(self):
        # Segunda anotación de cantidades en unidades, número de entregas y alertas.
        control = [
            (32,24,0,1,""), (48,12,40,2,"PT"), (24,24,60,2,"M"), (40,0,30,2,"A"),
            (0,36,80,1,""), (48,24,20,1,""), (0,48,60,2,"MPA"), (24,12,80,2,"P"),
            (16,36,50,2,""), (48,36,0,2,"T"), (16,48,30,2,""), (32,36,50,3,""),
            (24,36,20,2,"T"), (24,48,20,2,"")]
        refs = pedidos.referencias()
        self.assertEqual(len(refs), len(control))
        for i, (k, m, r, dias, alertas) in enumerate(control, 1):
            ident = f"P{i:02}"
            with self.subTest(id=ident):
                cajas = [k//8, m//12, r//10]
                lineas = decimal_lineas(cajas)
                neto = sum(lineas)
                portes = dias * 375 if neto < 6000 else 0
                self.assertEqual(len(pedidos.DATOS[ident][1]), dias)
                self.assertEqual(refs[ident]["netos"], lineas)
                self.assertEqual(refs[ident]["valor"],
                                 [*cajas, neto, portes, "revisar" if alertas else "aceptar", list(alertas)])

    def test_tarifa_y_redondeo_con_decimal(self):
        for k in range(10):
            for m in range(10):
                for r in range(10):
                    if k+m+r:
                        v = pedidos.valorar([k,m,r], ["lu"], {}, False)
                        self.assertEqual(v["netos"], decimal_lineas([k,m,r]))
        self.assertEqual(pedidos.referencias()["P03"]["netos"], [1776,1758,2498])
        self.assertEqual(pedidos.referencias()["P13"]["total"], 6470)
        self.assertEqual(pedidos.referencias()["P14"]["total"], 6170)

    def test_motivos_y_decisiones(self):
        datos = modelo_pedidos()
        datos["P07"][-1].reverse()
        _, r = corregir.evaluar_pedidos(datos)
        self.assertEqual((r["exactas"], len(r["tramitadas_bien"]), r["riesgo"]), (14,7,0))
        datos["P01"][0] += 1
        datos["P13"][5:] = ["aceptar", []]
        datos["P07"][-1] = ["A"]
        _, r = corregir.evaluar_pedidos(datos)
        self.assertEqual(r["criticas"], ["P01", "P13"])
        self.assertEqual(r["errores"]["P07"], ["motivos"])
        self.assertEqual(r["exactas"], 11)

    def test_misma_exactitud_distinto_riesgo(self):
        f = verificar.simular("portes_antes_del_descuento")
        u = verificar.simular("un_solo_porte")
        self.assertEqual((f["exactas"],u["exactas"]), (9,9))
        self.assertEqual((f["criticas"],f["evitables"]), (["P02"],["P05","P06"]))
        self.assertEqual((u["criticas"],u["evitables"]), ([],[]))
        self.assertTrue(all("accion" not in campos for campos in u["errores"].values()))

    def test_revision_total(self):
        datos = modelo_pedidos()
        for v in datos.values():
            v[5] = "revisar"
        _, r = corregir.evaluar_pedidos(datos)
        self.assertEqual((r["tramitadas_bien"],len(r["revisiones_evitables"]),r["riesgo"]), ([],7,None))


class Conciliacion(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pendientes, cls.tabla = sql.calcular()

    def test_versiones_sqlite_contra_python(self):
        self.assertEqual(len(self.tabla), 22)
        for k, totales in self.tabla.items():
            for i, (c, d) in enumerate(sql.CIERRES, 1):
                with self.subTest(variante=k,cierre=i):
                    total, pendientes = python_saldos(c,d,k)
                    self.assertEqual(totales[i], total)
                    if not k:
                        self.assertEqual(self.pendientes[i], pendientes)
                    if len(k) == 2:
                        self.assertEqual(sql.consulta(k),sql.consulta(k[::-1]))

    def test_los_1024_subconjuntos(self):
        # Cada par de versiones determina una máscara de cierres que lo separan.
        contrastes = []
        for a,b in combinations(self.tabla.values(),2):
            contrastes.append(sum(1 << (i-1) for i in a if a[i] != b[i]))
        self.assertEqual(len(contrastes),231)
        validas = []
        for mascara in range(1 << len(sql.CIERRES)):
            ids = [i+1 for i in range(len(sql.CIERRES)) if (1 << i) & mascara]
            n = sum(bool(mascara & contraste) for contraste in contrastes)
            self.assertEqual(n, sql.separadas(self.tabla, ids))
            if n == 231:
                validas.append(ids)
        minimo = min(map(len, validas))
        optimas = sorted(v for v in validas if len(v)==minimo)
        self.assertEqual((minimo,len(optimas)),(3,4))
        self.assertEqual(optimas,sql.minimos(self.tabla))
        for opcion in optimas:
            datos = modelo_sql()
            datos["T"] = opcion[::-1]
            _, r = corregir.evaluar_sql(datos)
            self.assertTrue(r["prueba"]["minima"] and r["prueba"]["utilizable"])
            self.assertEqual((len(r["cierres"]),len(r["diagnosticos"])),(10,4))

    def test_compensacion_y_causas(self):
        self.assertEqual([sql.causas(self.tabla, obs) for obs in sql.INCIDENCIAS],
                         [["CD"],["EF"],["AF","BE"],["AC"]])
        for i in [9,10]:
            self.assertNotEqual(self.tabla["A"][i],self.tabla[""][i])
            self.assertNotEqual(self.tabla["C"][i],self.tabla[""][i])
            self.assertEqual(self.tabla["AC"][i],self.tabla[""][i])
        _, r = corregir.evaluar_sql({"I3":["AF","AB"]})
        self.assertEqual(r["diferencias"]["I3"],dict(faltan=["BE"],sobran=["AB"]))

    def test_tamano_y_diagnostico(self):
        _, r = corregir.evaluar_sql({"T":[1,6,9]})
        self.assertEqual(r["prueba"]["detectados"],21)
        self.assertFalse(r["prueba"]["distingue"])
        _, r = corregir.evaluar_sql({"T":list(range(1,11))})
        self.assertTrue(r["prueba"]["distingue"])
        self.assertFalse(r["prueba"]["minima"])
        datos = modelo_sql()
        datos["S1"][0] += 1
        _, r = corregir.evaluar_sql(datos)
        self.assertTrue(r["prueba"]["minima"])
        self.assertFalse(r["prueba"]["utilizable"])
        self.assertEqual((len(r["cierres"]),len(r["facturas"])), (9,10))


class Formato(unittest.TestCase):
    def test_rechazar_objeto_invalido(self):
        for t in ["null","[]","{}",'{"T":[],"T":null}','{"T":NaN}','{"F01":null}',"**texto**"]:
            with self.assertRaises(ValueError):
                corregir.evaluar("sql", t)

    def test_rechazar_valores_invalidos(self):
        for k, v in [("P01",[True,1,1,0,0,"aceptar",[]]),("P02",[1,0,1,234.0,0,"revisar",["M"]]),
                     ("P03",[0,0,0,1,1,"revisar",["P","P"]]),("I2",["FC"]),("I1",["AB","AB"]),
                     ("S1",[1,[11,11]]),("T",[1,11]),("T",[False]),("T",[1,1]),("S1",[True,[]])]:
            self.assertFalse(corregir.formato(k,v))

    def test_ausencia_y_abstencion(self):
        d = corregir.evaluar("pedidos",json.dumps({"P01":None,"P02":[]}))
        self.assertEqual(d["validas"],0)
        self.assertEqual([d["estados"][k] for k in ("P01","P02","P03")],
                         ["abstencion","invalida","ausente"])
        self.assertEqual(d["resultado"]["criticas"],[])
        r = corregir.evaluar("sql", '{"T": null}')
        self.assertIsNone(r["resultado"]["prueba"])


if __name__ == "__main__":
    unittest.main()
