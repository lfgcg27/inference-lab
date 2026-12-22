"""Problemas sintéticos de desarrollo. Las referencias nunca se envían al evaluado."""

from functools import lru_cache

from banco import load_bank


@lru_cache
def anteriores():
    grupos, soluciones, _ = load_bank()
    return {k: (texto, soluciones[k]) for grupo in grupos.values() for k, texto in grupo.items()}


def ancla(clave):
    texto, valor = anteriores()[clave]
    if clave.startswith("P"):
        texto = "¿Qué entero imprime este código de Python 3.12?\n" + texto
    return texto, valor
