"""Exporta un dataset desnormalizado listo para Power BI."""
from pathlib import Path
import sqlite3
import pandas as pd

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "powerbi" / "datos_powerbi.csv"


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(BASE / "data" / "olist.db")
    df = pd.read_sql("""
        SELECT p.anio, p.mes, d.estado, d.region, c.categoria, p.estado_vendedor,
               p.dias_entrega_real, p.dias_entrega_prometidos, p.dias_retraso,
               p.entrega_tarde, p.dias_aprobacion, p.dias_despacho, p.dias_transporte,
               p.valor_pedido, p.valor_flete, p.review_score, p.resena_negativa,
               p.tipo_pago, p.cuotas
        FROM pedidos p
        JOIN dim_estado d ON p.estado_id = d.estado_id
        JOIN dim_categoria c ON p.categoria_id = c.categoria_id""", con)
    con.close()
    df.to_csv(OUT, index=False, encoding="utf-8-sig")
    print(f"[ok] {OUT.name}: {len(df)} filas")


if __name__ == "__main__":
    main()
