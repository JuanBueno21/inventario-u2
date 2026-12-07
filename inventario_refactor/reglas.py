"""Regla de negocio unica (antes duplicada en 4 modulos)."""

UMBRAL_BAJO_STOCK = 5


def calcular_estado(cantidad):
    return "Bajo stock" if cantidad < UMBRAL_BAJO_STOCK else "OK"
