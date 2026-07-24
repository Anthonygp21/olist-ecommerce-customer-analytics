import importlib.util
import pathlib

spec = importlib.util.spec_from_file_location(
    "prep", pathlib.Path("scripts/02_preparar_datos.py"))
prep = importlib.util.module_from_spec(spec)
spec.loader.exec_module(prep)


def test_preparar_estructura_y_calculos():
    df = prep.preparar()
    columnas = ["order_id", "cliente_unico_id", "estado_cliente", "region_cliente",
                "categoria", "fecha_compra", "dias_entrega_real", "dias_retraso",
                "entrega_tarde", "dias_aprobacion", "dias_despacho", "dias_transporte",
                "valor_pedido", "review_score", "resena_negativa"]
    for c in columnas:
        assert c in df.columns, f"falta {c}"
    # volumen esperado: ~96k pedidos entregados
    assert 90_000 < len(df) < 100_000
    # un registro por pedido
    assert df["order_id"].is_unique
    # coherencia: entrega_tarde se deriva de dias_retraso
    assert df["entrega_tarde"].equals(df["dias_retraso"] > 0)
    # el hallazgo central debe reproducirse
    a_tiempo = df.loc[~df["entrega_tarde"], "review_score"].mean()
    tarde = df.loc[df["entrega_tarde"], "review_score"].mean()
    assert a_tiempo > 4.0 and tarde < 3.0
    # todas las regiones mapeadas
    assert (df["region_cliente"] == "Sin dato").sum() == 0
