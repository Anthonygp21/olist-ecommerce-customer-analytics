# 📦 The Hidden Cost of Delivery Delays

### Analysis of logistics impact on customer satisfaction — Olist (Brazil, 2016-2018)

> **Data Analyst / BI** portfolio project — end-to-end analysis on real e-commerce data with
> **Python, SQL, Excel, and Power BI**.

![Python](https://img.shields.io/badge/Python-3.14-blue)
![Pandas](https://img.shields.io/badge/pandas-3.0-150458)
![SQLite](https://img.shields.io/badge/SQLite-star--schema-003B57)
![Power BI](https://img.shields.io/badge/Power%20BI-dashboard-F2C811)
![Data](https://img.shields.io/badge/data-Olist%20CC%20BY--NC--SA%204.0-green)

## 🎯 The business problem

Olist is a Brazilian marketplace whose reputation depends on customer reviews. **6.6% of orders
arrive after the promised date**. No one had quantified how much that damages satisfaction,
where the delay originates, or how much money is at stake.

This project analyzes **96,470 real orders** to answer that.

**Data source:** [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)
— published by the company itself. License [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).

## 📊 Key findings

### 1. A delay destroys satisfaction

The rating drops from **4.29 ⭐ to 2.27 ⭐**, and negative reviews jump from **9.3% to 62.4%**
— almost 7x more. The relationship is dose-response: the later, the worse.

![Delay impact](reports/figuras/01_impacto_retraso.png)

### 2. The bottleneck is shipping, not payment

| Stage | On time | Delayed | Factor |
|---|---|---|---|
| Payment approval | 0.3 d | 0.3 d | no difference |
| Seller dispatch | 2.1 d | 5.1 d | 2.4x |
| **Shipping** | **7.5 d** | **27.4 d** | **3.7x** |

![Delay origin](reports/figuras/03_origen_retraso.png)

### 3. The problem is geographically concentrated

The worst-performing states are in the Northeast (Maranhão 17.4%, Ceará 13.8%), but the biggest
opportunity is in **Rio de Janeiro**: 12.1% delay rate over 12,350 orders, with no obvious
geographic cause.

![States](reports/figuras/04_estados.png)

### 4. Nearly R$ 2 million tied to dissatisfied customers

Revenue from orders with negative reviews went from R$ 831K (13.9% of total) in 2017 to
**R$ 1.13 million (15.6%)** in 2018 — the problem is worsening.

> 📄 Full analysis in [`reports/resumen_ejecutivo.md`](reports/resumen_ejecutivo.md) ·
> Notebook at [`notebooks/analisis_entregas.ipynb`](notebooks/analisis_entregas.ipynb)

## 💡 Recommendations

1. **Audit the logistics operation in Rio de Janeiro** — high volume and a high delay rate with
   no geographic cause: this is where an improvement pays off the most.
2. **Renegotiate or diversify carriers in the Northeast**, where the worst rates are.
3. **Incentivize faster seller dispatch** (it doubles on late orders).
4. **Don't shorten the delivery promise** — the current buffer is what sustains satisfaction.

## 🧰 Skills demonstrated

- **Python:** `pandas` and `numpy` to join 6 tables and build derived variables.
- **SQL:** dimensional modeling (star schema) and 6 business queries with joins and aggregations.
- **Visualization:** `matplotlib` and `seaborn` for charts oriented to communicate findings.
- **Excel:** dashboard with native charts.
- **Power BI:** modeled dataset and dashboard guide with DAX measures.
- **Business Intelligence:** translating data into actionable recommendations.
- **Best practices:** reproducible pipeline, automated tests (`pytest`), and version control
  with Git/GitHub.

## 🗂️ Repository structure

```
olist-ecommerce-customer-analytics/
├── data/        raw/ (downloaded) · processed/ · olist.db
├── scripts/     01 download · 02 preparation · 03 DB · 04 Excel · 05 Power BI
├── sql/         schema.sql · consultas_negocio.sql (6 questions)
├── notebooks/   analisis_entregas.ipynb
├── reports/     resumen_ejecutivo.md · figuras/
├── excel/       dashboard_olist.xlsx
├── powerbi/     datos_powerbi.csv · dashboard guide
└── tests/       automated tests
```

## ▶️ How to reproduce it

```bash
# 1. Dependencies
pip install -r requirements.txt

# 2. Download the data (requires your own Kaggle credential in ~/.kaggle/kaggle.json)
python scripts/01_descargar_datos.py

# 3. Pipeline
python scripts/02_preparar_datos.py      # -> data/processed/pedidos_analitico.csv
python scripts/03_construir_bd.py         # -> data/olist.db
python scripts/04_generar_excel.py        # -> excel/dashboard_olist.xlsx
python scripts/05_exportar_powerbi.py     # -> powerbi/datos_powerbi.csv

# 4. Notebook and tests
jupyter nbconvert --to notebook --execute --inplace notebooks/analisis_entregas.ipynb
pytest
```

## 📝 Methodological note

Only orders with `delivered` status and a recorded delivery date were analyzed
(96,470 of 99,441).

**Why no RFM / retention analysis was done:** only **3.1%** of customers make more than one
purchase in the period. With that repurchase rate, an RFM segmentation or cohort analysis would
produce unreliable conclusions. An operational analysis was chosen instead, since that's what
the data actually supports.

Raw data is not versioned in the repository; it's rebuilt with `scripts/01_descargar_datos.py`.
See [`NOTICE`](NOTICE) for full attribution.

## 👤 Author

**Anthony Guerrero** — Data Analyst & Business Intelligence
LinkedIn: <https://www.linkedin.com/in/anthony-guerrero-245ab7188>
GitHub: [@Anthonygp21](https://github.com/Anthonygp21)
