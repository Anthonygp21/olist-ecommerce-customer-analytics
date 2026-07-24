import importlib.util
import pathlib

spec = importlib.util.spec_from_file_location(
    "descarga", pathlib.Path("scripts/01_descargar_datos.py"))
descarga = importlib.util.module_from_spec(spec)
spec.loader.exec_module(descarga)


def test_dataset_y_archivos_esperados():
    assert descarga.DATASET == "olistbr/brazilian-ecommerce"
    assert len(descarga.ARCHIVOS_ESPERADOS) == 9
    assert "olist_orders_dataset.csv" in descarga.ARCHIVOS_ESPERADOS
    assert "olist_order_reviews_dataset.csv" in descarga.ARCHIVOS_ESPERADOS


def test_archivos_presentes_en_raw():
    raw = pathlib.Path("data/raw")
    faltan = [f for f in descarga.ARCHIVOS_ESPERADOS if not (raw / f).exists()]
    assert not faltan, f"faltan CSVs: {faltan}"
