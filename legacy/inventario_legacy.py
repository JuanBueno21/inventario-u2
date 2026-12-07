# CODIGO LEGADO ORIGINAL (Anexo U2) - sin modificar
from db import conectar_db


def obtener_inventario():
    conexion = conectar_db()
    datos = conexion.query("SELECT * FROM productos")
    lista = []
    for d in datos:
        if d['cantidad'] < 5:
            alerta = "Bajo stock"
        else:
            alerta = "OK"
        lista.append({
            "id": d['id'],
            "nombre": d['nombre'],
            "cantidad": d['cantidad'],
            "estado": alerta
        })
    return lista
