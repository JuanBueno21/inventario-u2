# Taller U2 - Intervención técnica (Refactorización) - Inventario V1

## Cómo correrlo
```bash
pip install pytest pytest-cov radon
python -m pytest -q --cov=inventario_refactor --cov-report=term-missing
radon cc -s legacy/inventario_legacy.py          # complejidad ANTES
radon cc -s inventario_refactor/                 # complejidad DESPUÉS
python benchmark.py                              # tiempo de respuesta (50.000 registros)
```

## Trazabilidad (haz TÚ estos pasos en Git, con tu fecha real)
```bash
git init && git add legacy db.py seed.py && git commit -m "chore: agrega modulo legado original (Anexo U2)"
# crea un issue en GitHub: "Refactorizar obtener_inventario (SRP, duplicacion, sin pruebas)" -> #1
git checkout -b refactor/obtener-inventario-#1
git add tests && git commit -m "test: pruebas de caracterizacion del comportamiento original (#1)"
git add inventario_refactor/reglas.py && git commit -m "refactor: extrae regla de estado a reglas.py (#1)"
git add inventario_refactor/repositorio.py && git commit -m "refactor: extrae acceso a datos y reemplaza SELECT * (#1)"
git add inventario_refactor && git commit -m "refactor: agrega capa de servicio y cierra la conexion (#1)"
git add benchmark.py LEEME_EVIDENCIAS.md && git commit -m "docs: benchmark y evidencias (#1)"
git checkout main && git merge --no-ff refactor/obtener-inventario-#1
git log --oneline --graph      # captura para el video
```
Lead time = fecha del merge - fecha de creación del issue. MTTR = tiempo desde que detectas el problema hasta que queda corregido (aquí, el mismo lapso de la intervención).

## Tabla comparativa (valores medidos en este proyecto)
| Métrica | Antes | Después | Lectura |
|---|---|---|---|
| Tiempo de respuesta (50.000 registros, mediana de 15) | ~160 ms | ~82 ms | ~49% menos, por quitar `SELECT *` |
| Cobertura de pruebas | 0% (no había pruebas) | 100% (9 pruebas) | Ahora hay red de seguridad |
| Complejidad ciclomática (radon) | 3 (A), en una sola función | máx. 3 (A); funciones de 1 a 3 | Casi igual: el fragmento es pequeño |
| Responsabilidades por función | 4 (conexión, consulta, regla, formato) | 1 por función | Cumple SRP |
| Copias de la regla "< 5" | 4 (1 + 3 módulos duplicados) | 1 (`reglas.py`) | Un solo punto de cambio |
| Defectos/problemas del diagnóstico | 6 (los del anexo) + conexión sin cerrar | 0 de estos pendientes en el módulo; falta migrar los otros 3 módulos | |
| Índice de mantenibilidad (radon mi) | 84.6 | 65.8 a 100 según archivo | Sin cambio relevante; todos en A |

Sé honesto en el video: la complejidad ciclomática casi no baja porque la función original ya era corta. La mejora real está en estructura, duplicación, pruebas y rendimiento.

## Guion del video (5 a 8 min)
1. (0:00-1:00) Diagnóstico: muestra el código y los 6 problemas; explica impacto de cada uno.
2. (1:00-2:00) Técnica: refactorización; por qué sí, y por qué no ingeniería inversa, reingeniería ni migración.
3. (2:00-4:00) Intervención: AS-IS, la nueva estructura (repositorio, reglas, servicio), el issue, la rama y `git log`.
4. (4:00-5:30) Pruebas y métricas: corre pytest con cobertura, radon y benchmark; muestra la tabla.
5. (5:30-7:00) Postmortem: ver abajo.

## Postmortem (borrador, ajústalo con tus palabras)
- Funcionó bien: escribir pruebas de caracterización primero permitió refactorizar sin miedo; la salida quedó idéntica.
- Dificultades: el módulo es un fragmento simulado, así que hubo que crear una BD SQLite de apoyo; la complejidad no bajó mucho.
- Riesgos que persisten: los otros 3 módulos aún tienen la regla duplicada; la regla `< 5` sigue fija (UMBRAL_BAJO_STOCK = 5) en vez de ser configurable; no hay paginación para tablas muy grandes.
- Recomendaciones: migrar los 3 módulos a `calcular_estado`, mover el umbral a configuración, paginar la consulta, agregar CI que corra pytest.
- Reflexión personal: (escríbela tú, 3 o 4 frases sobre qué aprendiste).
