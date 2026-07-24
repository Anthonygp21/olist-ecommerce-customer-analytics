"""Descarga reproducible del dataset publico de Olist desde Kaggle.

Requiere credencial propia de Kaggle en ~/.kaggle/kaggle.json
(Kaggle -> Settings -> API -> Create New Token).
"""
from pathlib import Path
import subprocess
import sys
import zipfile

DATASET = "olistbr/brazilian-ecommerce"
RAW = Path(__file__).resolve().parent.parent / "data" / "raw"

ARCHIVOS_ESPERADOS = [
    "olist_customers_dataset.csv",
    "olist_geolocation_dataset.csv",
    "olist_order_items_dataset.csv",
    "olist_order_payments_dataset.csv",
    "olist_order_reviews_dataset.csv",
    "olist_orders_dataset.csv",
    "olist_products_dataset.csv",
    "olist_sellers_dataset.csv",
    "product_category_name_translation.csv",
]


def main() -> None:
    RAW.mkdir(parents=True, exist_ok=True)
    faltan = [f for f in ARCHIVOS_ESPERADOS if not (RAW / f).exists()]
    if not faltan:
        print("[skip] los CSV ya estan en data/raw")
        return
    print(f"[descargando] {DATASET} ...")
    subprocess.run(
        [sys.executable, "-m", "kaggle", "datasets", "download", "-d", DATASET,
         "-p", str(RAW)], check=True)
    zip_path = RAW / "brazilian-ecommerce.zip"
    with zipfile.ZipFile(zip_path) as z:
        z.extractall(RAW)
    print(f"[ok] {len(ARCHIVOS_ESPERADOS)} CSV disponibles en data/raw")


if __name__ == "__main__":
    main()
