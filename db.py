"""Capa de acceso simulada (SQLite) para el taller."""
import os
import sqlite3


class Conexion:
    def __init__(self, path):
        self._c = sqlite3.connect(path)
        self._c.row_factory = sqlite3.Row

    def query(self, sql, params=()):
        return [dict(r) for r in self._c.execute(sql, params).fetchall()]

    def close(self):
        self._c.close()


def conectar_db():
    return Conexion(os.environ.get("INVENTARIO_DB", "inventario.db"))
