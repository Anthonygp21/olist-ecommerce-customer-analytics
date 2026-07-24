"""Genera un dashboard en Excel a partir de la BD SQLite."""
from pathlib import Path
import sqlite3
import pandas as pd
from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.utils.dataframe import dataframe_to_rows

BASE = Path(__file__).resolve().parent.parent
DB = BASE / "data" / "olist.db"
OUT = BASE / "excel" / "dashboard_olist.xlsx"


def _hoja(wb, nombre, df):
    ws = wb.create_sheet(nombre)
    for r in dataframe_to_rows(df, index=False, header=True):
        ws.append(r)
    return ws


def _grafico(ws, df, titulo, col_valor, ancla="F2"):
    ch = BarChart()
    ch.title = titulo
    data = Reference(ws, min_col=col_valor, min_row=1, max_row=len(df) + 1)
    cats = Reference(ws, min_col=1, min_row=2, max_row=len(df) + 1)
    ch.add_data(data, titles_from_data=True)
    ch.set_categories(cats)
    ch.height, ch.width = 9, 18
    ws.add_chart(ch, ancla)


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(DB)
    impacto = pd.read_sql("""
        SELECT CASE WHEN dias_retraso<=-10 THEN '1. Muy anticipado'
                    WHEN dias_retraso<0 THEN '2. Anticipado'
                    WHEN dias_retraso=0 THEN '3. A tiempo'
                    WHEN dias_retraso<=5 THEN '4. 1-5 d tarde'
                    WHEN dias_retraso<=10 THEN '5. 6-10 d tarde'
                    WHEN dias_retraso<=30 THEN '6. 11-30 d tarde'
                    ELSE '7. +30 d tarde' END AS tramo,
               COUNT(*) num_pedidos, ROUND(AVG(review_score),2) score_promedio
        FROM pedidos WHERE review_score IS NOT NULL
        GROUP BY tramo ORDER BY tramo""", con)
    estados = pd.read_sql("""
        SELECT d.estado, COUNT(*) num_pedidos, ROUND(AVG(p.entrega_tarde)*100,1) pct_tarde
        FROM pedidos p JOIN dim_estado d ON p.estado_id=d.estado_id
        GROUP BY d.estado HAVING COUNT(*)>=500 ORDER BY pct_tarde DESC""", con)
    cats = pd.read_sql("""
        SELECT c.categoria, COUNT(*) num_pedidos, ROUND(AVG(p.review_score),2) score_promedio
        FROM pedidos p JOIN dim_categoria c ON p.categoria_id=c.categoria_id
        GROUP BY c.categoria HAVING COUNT(*)>=500
        ORDER BY score_promedio ASC LIMIT 15""", con)
    con.close()

    wb = Workbook()
    wb.remove(wb.active)
    _grafico(_hoja(wb, "Impacto retraso", impacto), impacto,
             "Score promedio por tramo de retraso", 3)
    _grafico(_hoja(wb, "Estados", estados), estados,
             "% de pedidos entregados tarde por estado", 3)
    _grafico(_hoja(wb, "Categorias", cats), cats,
             "Categorias con peor calificacion", 3)
    wb.save(OUT)
    print(f"[ok] Excel generado en {OUT}")


if __name__ == "__main__":
    main()
