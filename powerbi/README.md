# Dashboard de Power BI — Retrasos de entrega y satisfacción (Olist)

Esta carpeta contiene el dataset limpio y la guía para construir un dashboard interactivo en
**Power BI Desktop** con los datos ya procesados del proyecto.

> El archivo `.pbix` no se incluye porque Power BI Desktop no se ejecutó en este entorno. Se
> entrega el dataset listo para importar y las instrucciones exactas para reconstruir el
> dashboard en minutos.

## Archivo de datos

`datos_powerbi.csv` — un registro por pedido entregado, ya desnormalizado (unido con las
dimensiones de estado y categoría). Se genera con `python scripts/05_exportar_powerbi.py`.

**Columnas:**

| Columna | Tipo | Descripción |
|---|---|---|
| `anio`, `mes` | entero | Período de la compra |
| `estado` | texto | Estado del cliente (sigla, ej. SP, RJ) |
| `region` | texto | Norte / Nordeste / Centro-Oeste / Sudeste / Sul |
| `categoria` | texto | Categoría del producto principal del pedido |
| `estado_vendedor` | texto | Estado del vendedor |
| `dias_entrega_real` | entero | Días desde la compra hasta la entrega |
| `dias_entrega_prometidos` | entero | Días prometidos al cliente |
| `dias_retraso` | entero | Desvío vs. la promesa (>0 = tarde) |
| `entrega_tarde` | 0/1 | Indicador de entrega tardía |
| `dias_aprobacion` | entero | Compra → aprobación del pago |
| `dias_despacho` | entero | Aprobación → entrega al transportista |
| `dias_transporte` | entero | Transportista → cliente |
| `valor_pedido` | decimal | Ingreso del pedido (BRL) |
| `valor_flete` | decimal | Costo de envío (BRL) |
| `review_score` | entero | Calificación 1–5 |
| `resena_negativa` | 0/1 | Reseña de 1–2 estrellas |
| `tipo_pago`, `cuotas` | texto/entero | Medio de pago y número de cuotas |

## Pasos

1. **Instalar** Power BI Desktop (gratis) desde Microsoft Store o el sitio de Microsoft.
2. **Importar datos:** *Inicio → Obtener datos → Texto/CSV* → seleccionar `datos_powerbi.csv`.
   Confirmar separador coma y codificación 65001 (UTF-8).
3. **Crear las medidas (DAX):**
   ```DAX
   Total Pedidos = COUNTROWS('datos_powerbi')
   % Entregas Tarde = DIVIDE(SUM('datos_powerbi'[entrega_tarde]), [Total Pedidos])
   Score Promedio = AVERAGE('datos_powerbi'[review_score])
   % Resenas Negativas = DIVIDE(SUM('datos_powerbi'[resena_negativa]), [Total Pedidos])
   Ingreso Total = SUM('datos_powerbi'[valor_pedido])
   Dias Entrega Promedio = AVERAGE('datos_powerbi'[dias_entrega_real])
   Ingreso en Riesgo =
       CALCULATE([Ingreso Total], 'datos_powerbi'[resena_negativa] = 1)
   ```
4. **Visuales sugeridos:**
   - **Tarjetas KPI:** `Total Pedidos`, `% Entregas Tarde`, `Score Promedio`, `Ingreso en Riesgo`.
   - **Mapa** (o barras) por `estado`, color = `% Entregas Tarde` → muestra la concentración
     geográfica del problema.
   - **Barras:** eje = tramo de `dias_retraso`, valor = `Score Promedio` → el hallazgo principal.
   - **Barras agrupadas:** `dias_aprobacion` / `dias_despacho` / `dias_transporte` por
     `entrega_tarde` → dónde está el cuello de botella.
   - **Líneas:** eje = `anio`-`mes`, valores = `Dias Entrega Promedio` y `% Entregas Tarde`.
   - **Segmentadores:** `anio`, `region`, `categoria`.
5. **Formato:** título *"Retrasos de entrega y satisfacción del cliente — Olist (2016–2018)"* y
   nota de pie: *"Fuente: Brazilian E-Commerce Public Dataset by Olist (CC BY-NC-SA 4.0)."*

## Fuente de datos

Brazilian E-Commerce Public Dataset by Olist ·
<https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce> · Licencia CC BY-NC-SA 4.0.
