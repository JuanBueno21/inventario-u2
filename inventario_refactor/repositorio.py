"""Acceso a datos: solo consulta, sin reglas de negocio."""


def listar_productos(conexion):
    return conexion.query("SELECT id, nombre, cantidad FROM productos")
