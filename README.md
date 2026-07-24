# 📦 El costo oculto de los retrasos de entrega

### Análisis del impacto de la logística en la satisfacción del cliente — Olist (Brasil, 2016–2018)

> Proyecto de portafolio de **Data Analyst / BI** — análisis end-to-end sobre datos reales de
> e-commerce con **Python, SQL, Excel y Power BI**.

![Python](https://img.shields.io/badge/Python-3.14-blue)
![Pandas](https://img.shields.io/badge/pandas-3.0-150458)
![SQLite](https://img.shields.io/badge/SQLite-star--schema-003B57)
![Power BI](https://img.shields.io/badge/Power%20BI-dashboard-F2C811)
![Data](https://img.shields.io/badge/datos-Olist%20CC%20BY--NC--SA%204.0-green)

## 🎯 El problema de negocio

Olist es un marketplace brasileño cuya reputación depende de las reseñas de sus clientes. El
**6,6% de los pedidos llega después de la fecha prometida**. Nadie había cuantificado cuánto daña
eso la satisfacción, dónde se origina el retraso ni cuánto dinero hay en juego.

Este proyecto analiza **96.470 pedidos reales** para responderlo.

**Fuente de datos:** [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)
— publicado por la propia empresa. Licencia [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).

## 📊 Hallazgos clave

### 1. Un retraso destruye la satisfacción

La calificación cae de **4,29 ⭐ a 2,27 ⭐**, y las reseñas negativas saltan de **9,3% a 62,4%**
— casi 7 veces más. La relación es dosis-respuesta: cuanto más tarde, peor.

![Impacto del retraso](reports/figuras/01_impacto_retraso.png)

### 2. El cuello de botella es el transporte, no el pago

| Etapa | A tiempo | Con retraso | Factor |
|---|---|---|---|
| Aprobación del pago | 0,3 d | 0,3 d | sin diferencia |
| Despacho del vendedor | 2,1 d | 5,1 d | 2,4× |
| **Transporte** | **7,5 d** | **27,4 d** | **3,7×** |

![Origen del retraso](reports/figuras/03_origen_retraso.png)

### 3. El problema se concentra geográficamente

Los peores estados están en el Nordeste (Maranhão 17,4%, Ceará 13,8%), pero la mayor oportunidad
está en **Río de Janeiro**: 12,1% de retrasos sobre 12.350 pedidos, sin causa geográfica evidente.

![Estados](reports/figuras/04_estados.png)

### 4. Cerca de R$ 2 millones asociados a clientes insatisfechos

El ingreso de pedidos con reseña negativa pasó de R$ 831 mil (13,9% del total) en 2017 a
**R$ 1,13 millones (15,6%)** en 2018 — el problema se está agravando.

> 📄 Análisis completo en [`reports/resumen_ejecutivo.md`](reports/resumen_ejecutivo.md) ·
> Notebook en [`notebooks/analisis_entregas.ipynb`](notebooks/analisis_entregas.ipynb)

## 💡 Recomendaciones

1. **Auditar la operación logística en Río de Janeiro** — alto volumen y alta tasa de retraso sin
   causa geográfica: es donde una mejora rinde más.
2. **Renegociar o diversificar transportistas en el Nordeste**, donde están las peores tasas.
3. **Incentivar el despacho rápido del vendedor** (se duplica en pedidos tardíos).
4. **No acortar la promesa de entrega** — la holgura actual es lo que sostiene la satisfacción.

## 🧰 Habilidades demostradas

- **Python:** `pandas` y `numpy` para unir 6 tablas y construir variables derivadas.
- **SQL:** modelado dimensional (esquema estrella) y 6 consultas de negocio con joins y agregaciones.
- **Visualización:** `matplotlib` y `seaborn` para gráficos orientados a comunicar hallazgos.
- **Excel:** dashboard con gráficos nativos.
- **Power BI:** dataset modelado y guía de dashboard con medidas DAX.
- **Business Intelligence:** traducción de datos en recomendaciones accionables.
- **Buenas prácticas:** pipeline reproducible, pruebas automatizadas (`pytest`) y control de
  versiones con Git/GitHub.

## 🗂️ Estructura del repositorio

```
olist-ecommerce-customer-analytics/
├── data/        raw/ (descargados) · processed/ · olist.db
├── scripts/     01 descarga · 02 preparación · 03 BD · 04 Excel · 05 Power BI
├── sql/         schema.sql · consultas_negocio.sql (6 preguntas)
├── notebooks/   analisis_entregas.ipynb
├── reports/     resumen_ejecutivo.md · figuras/
├── excel/       dashboard_olist.xlsx
├── powerbi/     datos_powerbi.csv · guía del dashboard
└── tests/       pruebas automatizadas
```

## ▶️ Cómo reproducirlo

```bash
# 1. Dependencias
pip install -r requirements.txt

# 2. Descargar los datos (requiere credencial propia de Kaggle en ~/.kaggle/kaggle.json)
python scripts/01_descargar_datos.py

# 3. Pipeline
python scripts/02_preparar_datos.py      # -> data/processed/pedidos_analitico.csv
python scripts/03_construir_bd.py         # -> data/olist.db
python scripts/04_generar_excel.py        # -> excel/dashboard_olist.xlsx
python scripts/05_exportar_powerbi.py     # -> powerbi/datos_powerbi.csv

# 4. Notebook y pruebas
jupyter nbconvert --to notebook --execute --inplace notebooks/analisis_entregas.ipynb
pytest
```

## 📝 Nota metodológica

Se analizaron únicamente pedidos con estado `delivered` y fecha de entrega registrada
(96.470 de 99.441).

**Por qué no se hizo un análisis RFM / de retención:** solo el **3,1%** de los clientes realiza
más de una compra en el período. Con esa tasa de recompra, una segmentación RFM o un análisis de
cohortes produciría conclusiones poco fiables. Se optó por un análisis operativo, que es lo que
los datos sí sostienen.

Los datos crudos no se versionan en el repositorio; se reconstruyen con
`scripts/01_descargar_datos.py`. Ver [`NOTICE`](NOTICE) para la atribución completa.

## 👤 Autor

**Anthony Guerrero** — Data Analyst & Business Intelligence
LinkedIn: <https://www.linkedin.com/in/anthony-guerrero-245ab7188>
GitHub: [@Anthonygp21](https://github.com/Anthonygp21)
