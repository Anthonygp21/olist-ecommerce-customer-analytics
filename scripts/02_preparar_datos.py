"""Une las tablas de Olist y construye el dataset analitico a nivel de pedido."""
from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent.parent
RAW = BASE / "data" / "raw"
OUT = BASE / "data" / "processed" / "pedidos_analitico.csv"

REGION_BR = {
    "AC": "Norte", "AP": "Norte", "AM": "Norte", "PA": "Norte", "RO": "Norte",
    "RR": "Norte", "TO": "Norte",
    "AL": "Nordeste", "BA": "Nordeste", "CE": "Nordeste", "MA": "Nordeste",
    "PB": "Nordeste", "PE": "Nordeste", "PI": "Nordeste", "RN": "Nordeste",
    "SE": "Nordeste",
    "DF": "Centro-Oeste", "GO": "Centro-Oeste", "MT": "Centro-Oeste",
    "MS": "Centro-Oeste",
    "ES": "Sudeste", "MG": "Sudeste", "RJ": "Sudeste", "SP": "Sudeste",
    "PR": "Sul", "RS": "Sul", "SC": "Sul",
}


def preparar() -> pd.DataFrame:
    fechas = ["order_purchase_timestamp", "order_approved_at",
              "order_delivered_carrier_date", "order_delivered_customer_date",
              "order_estimated_delivery_date"]
    orders = pd.read_csv(RAW / "olist_orders_dataset.csv", parse_dates=fechas)
    customers = pd.read_csv(RAW / "olist_customers_dataset.csv")
    items = pd.read_csv(RAW / "olist_order_items_dataset.csv")
    payments = pd.read_csv(RAW / "olist_order_payments_dataset.csv")
    reviews = pd.read_csv(RAW / "olist_order_reviews_dataset.csv")
    products = pd.read_csv(RAW / "olist_products_dataset.csv")
    sellers = pd.read_csv(RAW / "olist_sellers_dataset.csv")
    traduccion = pd.read_csv(RAW / "product_category_name_translation.csv")

    # solo pedidos efectivamente entregados
    df = orders[(orders["order_status"] == "delivered")
                & orders["order_delivered_customer_date"].notna()].copy()

    # cliente y geografia
    df = df.merge(customers[["customer_id", "customer_unique_id",
                             "customer_city", "customer_state"]],
                  on="customer_id", how="left")

    # items: valor del pedido, flete, categoria principal (la de mayor precio)
    items_prod = items.merge(products[["product_id", "product_category_name"]],
                             on="product_id", how="left")
    items_prod = items_prod.merge(traduccion, on="product_category_name", how="left")
    agg = items_prod.groupby("order_id").agg(
        valor_pedido=("price", "sum"),
        valor_flete=("freight_value", "sum")).reset_index()
    principal = (items_prod.sort_values("price", ascending=False)
                 .drop_duplicates("order_id")[
                     ["order_id", "product_category_name_english", "seller_id"]])
    principal = principal.merge(sellers[["seller_id", "seller_state"]],
                                on="seller_id", how="left")
    df = df.merge(agg, on="order_id", how="left")
    df = df.merge(principal, on="order_id", how="left")

    # pago principal (el de mayor valor por pedido)
    pay = (payments.sort_values("payment_value", ascending=False)
           .drop_duplicates("order_id")[
               ["order_id", "payment_type", "payment_installments"]])
    df = df.merge(pay, on="order_id", how="left")

    # resena (si hay varias, la primera creada)
    rev = (reviews.sort_values("review_creation_date")
           .drop_duplicates("order_id")[["order_id", "review_score"]])
    df = df.merge(rev, on="order_id", how="left")

    # variables calculadas
    d = pd.DataFrame()
    d["order_id"] = df["order_id"]
    d["cliente_unico_id"] = df["customer_unique_id"]
    d["estado_cliente"] = df["customer_state"]
    d["region_cliente"] = df["customer_state"].map(REGION_BR).fillna("Sin dato")
    d["ciudad_cliente"] = df["customer_city"]
    d["estado_vendedor"] = df["seller_state"]
    d["categoria"] = df["product_category_name_english"].fillna("sin_categoria")
    d["fecha_compra"] = df["order_purchase_timestamp"]
    d["fecha_entrega"] = df["order_delivered_customer_date"]
    d["fecha_estimada"] = df["order_estimated_delivery_date"]
    d["anio"] = df["order_purchase_timestamp"].dt.year
    d["mes"] = df["order_purchase_timestamp"].dt.month
    d["dias_entrega_real"] = (df["order_delivered_customer_date"]
                              - df["order_purchase_timestamp"]).dt.days
    d["dias_entrega_prometidos"] = (df["order_estimated_delivery_date"]
                                    - df["order_purchase_timestamp"]).dt.days
    d["dias_retraso"] = (df["order_delivered_customer_date"]
                         - df["order_estimated_delivery_date"]).dt.days
    d["entrega_tarde"] = d["dias_retraso"] > 0
    d["dias_aprobacion"] = (df["order_approved_at"]
                            - df["order_purchase_timestamp"]).dt.days
    d["dias_despacho"] = (df["order_delivered_carrier_date"]
                          - df["order_approved_at"]).dt.days
    d["dias_transporte"] = (df["order_delivered_customer_date"]
                            - df["order_delivered_carrier_date"]).dt.days
    d["valor_pedido"] = df["valor_pedido"]
    d["valor_flete"] = df["valor_flete"]
    d["review_score"] = df["review_score"]
    d["resena_negativa"] = df["review_score"] <= 2
    d["tipo_pago"] = df["payment_type"]
    d["cuotas"] = df["payment_installments"]
    return d


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    df = preparar()
    df.to_csv(OUT, index=False, encoding="utf-8")
    print(f"[ok] {OUT.name}: {len(df)} pedidos, {len(df.columns)} columnas")


if __name__ == "__main__":
    main()
