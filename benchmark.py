import os, statistics, time
import seed
os.environ["INVENTARIO_DB"] = "bench.db"
seed.crear("bench.db", 50000)
from legacy.inventario_legacy import obtener_inventario as legado
from inventario_refactor import obtener_inventario as nuevo

assert legado() == nuevo(), "Las salidas deben ser identicas"

def medir(f, n=15):
    t = []
    for _ in range(n):
        a = time.perf_counter(); f(); t.append((time.perf_counter() - a) * 1000)
    return statistics.median(t)

print(f"Registros: 50000 | salidas identicas: True")
print(f"Legado    (mediana de 15): {medir(legado):8.1f} ms")
print(f"Refactor  (mediana de 15): {medir(nuevo):8.1f} ms")
os.remove("bench.db")
