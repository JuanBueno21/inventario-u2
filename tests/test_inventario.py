import pytest
from legacy.inventario_legacy import obtener_inventario as legado
from inventario_refactor import obtener_inventario as nuevo
from inventario_refactor.reglas import calcular_estado, UMBRAL_BAJO_STOCK
from inventario_refactor.servicio import armar_inventario
from inventario_refactor.repositorio import listar_productos
from db import conectar_db


def test_refactor_mantiene_el_comportamiento_del_legado(db):
    assert nuevo() == legado()


def test_resultado_esperado(db):
    estados = {p["nombre"]: p["estado"] for p in nuevo()}
    assert estados == {"A": "Bajo stock", "B": "Bajo stock", "C": "OK", "D": "OK"}


@pytest.mark.parametrize("cantidad,esperado", [
    (0, "Bajo stock"), (UMBRAL_BAJO_STOCK - 1, "Bajo stock"),
    (UMBRAL_BAJO_STOCK, "OK"), (999, "OK")])
def test_regla_de_estado(cantidad, esperado):
    assert calcular_estado(cantidad) == esperado


def test_armar_inventario_sin_base_de_datos():
    r = armar_inventario([{"id": 1, "nombre": "X", "cantidad": 2}])
    assert r == [{"id": 1, "nombre": "X", "cantidad": 2, "estado": "Bajo stock"}]


def test_repositorio_solo_trae_columnas_necesarias(db):
    c = conectar_db()
    try:
        assert set(listar_productos(c)[0]) == {"id", "nombre", "cantidad"}
    finally:
        c.close()


def test_inventario_vacio(db):
    c = conectar_db(); c._c.execute("DELETE FROM productos"); c._c.commit(); c.close()
    assert nuevo() == []
