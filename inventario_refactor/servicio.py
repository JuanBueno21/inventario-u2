"""Capa de servicio: orquesta repositorio + reglas."""
from db import conectar_db
from .repositorio import listar_productos
from .reglas import calcular_estado


def armar_inventario(productos):
    return [{**p, "estado": calcular_estado(p["cantidad"])} for p in productos]


def obtener_inventario(conexion=None):
    propia = conexion is None
    conexion = conexion or conectar_db()
    try:
        return armar_inventario(listar_productos(conexion))
    finally:
        if propia:
            conexion.close()
