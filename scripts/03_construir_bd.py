"""Construye la base SQLite con esquema estrella desde el dataset analitico."""
from pathlib import Path
import sqlite3
import pandas as pd

BASE = Path(__file__).resolve().parent.parent
SCHEMA = BASE / "sql" / "schema.sql"
DB = BASE / "data" / "olist.db"
CSV = BASE / "data" / "processed" / "pedidos_analitico.csv"


def construir(db_path: str, csv_path: str) -> None:
    df = pd.read_csv(csv_path)
    con = sqlite3.connect(db_path)
    con.executescript(SCHEMA.read_text(encoding="utf-8"))

    est = (df[["estado_cliente", "region_cliente"]].dropna()
           .drop_duplicates().sort_values("estado_cliente").reset_index(drop=True))
    est.columns = ["estado", "region"]
    est.insert(0, "estado_id", range(1, len(est) + 1))
    est.to_sql("dim_estado", con, if_exists="append", index=False)
    mapa_est = dict(zip(est["estado"], est["estado_id"]))

    cats = sorted(df["categoria"].dropna().unique())
    dim_cat = pd.DataFrame({"categoria_id": range(1, len(cats) + 1),
                            "categoria": cats})
    dim_cat.to_sql("dim_categoria", con, if_exists="append", index=False)
    mapa_cat = dict(zip(dim_cat["categoria"], dim_cat["categoria_id"]))

    h = df.copy()
    h["estado_id"] = h["estado_cliente"].map(mapa_est)
    h["categoria_id"] = h["categoria"].map(mapa_cat)
    h["entrega_tarde"] = h["entrega_tarde"].astype(int)
    h["resena_negativa"] = h["resena_negativa"].astype(int)
    cols = ["order_id", "cliente_unico_id", "estado_id", "categoria_id",
            "estado_vendedor", "fecha_compra", "anio", "mes",
            "dias_entrega_real", "dias_entrega_prometidos", "dias_retraso",
            "entrega_tarde", "dias_aprobacion", "dias_despacho", "dias_transporte",
            "valor_pedido", "valor_flete", "review_score", "resena_negativa",
            "tipo_pago", "cuotas"]
    h = h[h["estado_id"].notna()]
    h[cols].to_sql("pedidos", con, if_exists="append", index=False)

    con.commit()
    con.close()
    print(f"[ok] BD creada en {db_path}")


def main() -> None:
    construir(str(DB), str(CSV))


if __name__ == "__main__":
    main()
