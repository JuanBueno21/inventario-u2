import os, sqlite3, random, sys

def crear(path, n=50000):
    if os.path.exists(path):
        os.remove(path)
    c = sqlite3.connect(path)
    c.execute("""CREATE TABLE productos(id INTEGER PRIMARY KEY, nombre TEXT, cantidad INTEGER,
                 descripcion TEXT, proveedor TEXT, ubicacion TEXT, precio REAL)""")
    random.seed(42)
    c.executemany("INSERT INTO productos VALUES (?,?,?,?,?,?,?)",
        [(i, f"Producto {i}", random.randint(0, 50), "Descripcion larga " * 10,
          f"Proveedor {i % 40}", f"Bodega {i % 12}", round(random.random() * 100, 2))
         for i in range(1, n + 1)])
    c.commit(); c.close()

if __name__ == "__main__":
    crear(sys.argv[1] if len(sys.argv) > 1 else "inventario.db",
          int(sys.argv[2]) if len(sys.argv) > 2 else 50000)
