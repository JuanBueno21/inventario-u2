import os, sys, sqlite3, pytest
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

@pytest.fixture
def db(tmp_path, monkeypatch):
    path = tmp_path / "t.db"
    c = sqlite3.connect(path)
    c.execute("CREATE TABLE productos(id INTEGER PRIMARY KEY, nombre TEXT, cantidad INTEGER, precio REAL)")
    c.executemany("INSERT INTO productos VALUES (?,?,?,?)",
                  [(1, "A", 0, 1.0), (2, "B", 4, 2.0), (3, "C", 5, 3.0), (4, "D", 100, 4.0)])
    c.commit(); c.close()
    monkeypatch.setenv("INVENTARIO_DB", str(path))
    return path
