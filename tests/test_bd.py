import importlib.util
import pathlib
import sqlite3

spec = importlib.util.spec_from_file_location(
    "bd", pathlib.Path("scripts/03_construir_bd.py"))
bd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bd)


def test_construir_bd(tmp_path):
    db = tmp_path / "test.db"
    bd.construir(str(db), "data/processed/pedidos_analitico.csv")
    con = sqlite3.connect(db)
    cur = con.cursor()
    assert cur.execute("SELECT COUNT(*) FROM pedidos").fetchone()[0] > 90_000
    assert cur.execute("SELECT COUNT(*) FROM dim_estado").fetchone()[0] >= 25
    assert cur.execute("SELECT COUNT(*) FROM dim_categoria").fetchone()[0] > 50
    huerfanos = cur.execute(
        "SELECT COUNT(*) FROM pedidos p LEFT JOIN dim_estado d "
        "ON p.estado_id=d.estado_id WHERE d.estado_id IS NULL").fetchone()[0]
    assert huerfanos == 0
    con.close()
