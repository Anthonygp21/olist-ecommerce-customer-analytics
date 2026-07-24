# Resumen Ejecutivo — El costo oculto de los retrasos de entrega

**Empresa analizada:** Olist, marketplace de e-commerce de Brasil.
**Datos:** 96.470 pedidos entregados entre septiembre 2016 y octubre 2018.
**Fuente:** [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) · Licencia CC BY-NC-SA 4.0.

## El problema

Olist depende de las reseñas de sus clientes para sostener su reputación como marketplace. El
**6,6% de los pedidos se entrega después de la fecha prometida**. Este análisis cuantifica el
daño que ese retraso provoca, identifica dónde se origina y estima el dinero asociado.

## Hallazgos

### 1. Un retraso destruye la satisfacción del cliente

La calificación media cae de **4,29 estrellas** en pedidos puntuales a **2,27** en pedidos
tardíos. Las reseñas negativas (1–2 estrellas) pasan de **9,3% a 62,4%**: casi **7 veces más**.

La relación es dosis-respuesta — cuanto mayor el retraso, peor la calificación:

| Tramo de entrega | Calificación | Pedidos |
|---|---|---|
| Muy anticipado | 4,32 ⭐ | 61.884 |
| Anticipado | 4,23 ⭐ | 20.128 |
| A tiempo | 4,04 ⭐ | 7.932 |
| 1–5 días tarde | 2,99 ⭐ | 2.729 |
| 6–10 días tarde | 1,77 ⭐ | 1.642 |
| 11–30 días tarde | 1,65 ⭐ | 1.708 |

![Impacto del retraso](figuras/01_impacto_retraso.png)

### 2. El cuello de botella es el transporte, no el pago

Al descomponer el ciclo de entrega en sus tres etapas, el origen del problema queda claro:

| Etapa | A tiempo | Con retraso | Factor |
|---|---|---|---|
| Aprobación del pago | 0,3 días | 0,3 días | sin diferencia |
| Despacho del vendedor | 2,1 días | 5,1 días | 2,4× |
| **Transporte** | **7,5 días** | **27,4 días** | **3,7×** |
| Total | 10,5 días | 33,5 días | 3,2× |

La aprobación del pago es idéntica en ambos grupos: el problema **no está en el proceso de
compra**. El transporte explica la mayor parte del desvío.

![Origen del retraso](figuras/03_origen_retraso.png)

### 3. El problema se concentra geográficamente

Los peores estados están en el Nordeste, pero el hallazgo más accionable está en el Sudeste:

| Estado | Región | % tarde | Pedidos | Calificación |
|---|---|---|---|---|
| Maranhão (MA) | Nordeste | 17,4% | 717 | 3,83 |
| Ceará (CE) | Nordeste | 13,8% | 1.279 | 3,94 |
| Bahía (BA) | Nordeste | 12,2% | 3.256 | 3,93 |
| **Río de Janeiro (RJ)** | Sudeste | **12,1%** | **12.350** | 3,96 |

**Río de Janeiro es la mayor oportunidad**: concentra un volumen alto de pedidos (12.350) con una
tasa de retraso comparable a estados remotos, pese a ser un centro urbano bien conectado. El
retraso ahí no se explica por distancia, sino por operación.

### 4. Hay cerca de R$ 2 millones asociados a clientes insatisfechos

| Año | Pedidos con reseña negativa | Ingreso asociado | % del ingreso |
|---|---|---|---|
| 2017 | 5.212 | R$ 830.762 | 13,9% |
| 2018 | 7.006 | R$ 1.128.175 | 15,6% |

El peso relativo **creció** año a año, señal de que el problema se está agravando.

### 5. La promesa de entrega es conservadora — y conviene que siga así

En promedio se prometen ~23 días y se entrega en ~10,5. Esa holgura es precisamente lo que
mantiene alta la satisfacción: los pedidos "muy anticipados" son los más numerosos y los mejor
calificados.

## Recomendaciones

1. **Auditar la operación logística en Río de Janeiro.** Alto volumen y alta tasa de retraso sin
   causa geográfica evidente: es donde una mejora rinde más.
2. **Renegociar o diversificar transportistas en el Nordeste** (Maranhão, Ceará, Bahía), donde se
   concentran las peores tasas de puntualidad.
3. **Incentivar el despacho rápido del vendedor.** El tiempo de preparación se duplica en los
   pedidos tardíos; bonificaciones o penalizaciones por tiempo de despacho atacarían esa etapa.
4. **No acortar la promesa de entrega.** Entregar antes de lo prometido es la situación más
   frecuente y la mejor calificada; reducir el plazo prometido aumentaría el riesgo de retraso.

## Metodología y nota analítica

Se unieron 6 de las 9 tablas del dataset (pedidos, clientes, ítems, pagos, reseñas, productos,
vendedores) a nivel de pedido, restringiendo el análisis a pedidos con estado `delivered` y fecha
de entrega registrada. Se construyeron variables derivadas: días de retraso frente a la fecha
prometida y descomposición del ciclo en aprobación, despacho y transporte. Los datos se cargaron
en SQLite con esquema estrella y se analizaron con SQL y Python.

**Por qué no se hizo un análisis RFM / de retención:** solo el **3,1%** de los clientes
(`customer_unique_id`) realiza más de una compra en el período. Con esa tasa de recompra, una
segmentación RFM o un análisis de cohortes daría conclusiones poco fiables. Se optó por un
análisis operativo, que es lo que los datos sí sostienen.

---

*Datos: Brazilian E-Commerce Public Dataset by Olist, licencia CC BY-NC-SA 4.0. Uso educativo y
de portafolio.*
