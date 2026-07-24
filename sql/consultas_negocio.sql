-- ============================================================
-- Consultas de negocio - Retrasos de entrega y satisfaccion (Olist)
-- Fuente: Brazilian E-Commerce Public Dataset by Olist (CC BY-NC-SA 4.0)
-- ============================================================

-- P1: Impacto del retraso en la satisfaccion (relacion dosis-respuesta)
SELECT CASE
         WHEN dias_retraso <= -10 THEN '1. Muy anticipado'
         WHEN dias_retraso <   0  THEN '2. Anticipado'
         WHEN dias_retraso =  0   THEN '3. A tiempo'
         WHEN dias_retraso <=  5  THEN '4. 1-5 dias tarde'
         WHEN dias_retraso <= 10  THEN '5. 6-10 dias tarde'
         WHEN dias_retraso <= 30  THEN '6. 11-30 dias tarde'
         ELSE '7. Mas de 30 dias tarde'
       END AS tramo,
       COUNT(*)                              AS num_pedidos,
       ROUND(AVG(review_score), 2)           AS score_promedio,
       ROUND(AVG(resena_negativa) * 100, 1)  AS pct_resenas_negativas
FROM pedidos WHERE review_score IS NOT NULL
GROUP BY tramo ORDER BY tramo;

-- P2: Donde se origina el retraso (descomposicion del ciclo de entrega)
SELECT entrega_tarde,
       COUNT(*)                            AS num_pedidos,
       ROUND(AVG(dias_aprobacion), 1)      AS dias_aprobacion,
       ROUND(AVG(dias_despacho), 1)        AS dias_despacho_vendedor,
       ROUND(AVG(dias_transporte), 1)      AS dias_transporte,
       ROUND(AVG(dias_entrega_real), 1)    AS dias_totales
FROM pedidos GROUP BY entrega_tarde;

-- P3: Estados con mas retrasos y peor satisfaccion (min. 500 pedidos)
SELECT d.estado, d.region,
       COUNT(*)                             AS num_pedidos,
       ROUND(AVG(p.entrega_tarde)*100, 1)   AS pct_tarde,
       ROUND(AVG(p.dias_entrega_real), 1)   AS dias_entrega_prom,
       ROUND(AVG(p.review_score), 2)        AS score_promedio
FROM pedidos p JOIN dim_estado d ON p.estado_id = d.estado_id
GROUP BY d.estado, d.region
HAVING COUNT(*) >= 500
ORDER BY pct_tarde DESC;

-- P4: Categorias mas problematicas (min. 500 pedidos)
SELECT c.categoria,
       COUNT(*)                             AS num_pedidos,
       ROUND(AVG(p.entrega_tarde)*100, 1)   AS pct_tarde,
       ROUND(AVG(p.review_score), 2)        AS score_promedio,
       ROUND(SUM(p.valor_pedido), 2)        AS ingreso_total
FROM pedidos p JOIN dim_categoria c ON p.categoria_id = c.categoria_id
GROUP BY c.categoria
HAVING COUNT(*) >= 500
ORDER BY pct_tarde DESC LIMIT 15;

-- P5: Ingreso asociado a pedidos con resena negativa (dinero en riesgo)
SELECT anio,
       COUNT(*)                                                        AS num_pedidos,
       SUM(resena_negativa)                                            AS pedidos_negativos,
       ROUND(SUM(CASE WHEN resena_negativa=1 THEN valor_pedido END), 2) AS ingreso_en_riesgo,
       ROUND(SUM(valor_pedido), 2)                                     AS ingreso_total
FROM pedidos GROUP BY anio ORDER BY anio;

-- P6: Realismo de la promesa de entrega (prometido vs real)
SELECT anio, mes,
       ROUND(AVG(dias_entrega_prometidos), 1) AS prometido,
       ROUND(AVG(dias_entrega_real), 1)       AS real,
       ROUND(AVG(dias_retraso), 1)            AS desvio,
       ROUND(AVG(entrega_tarde)*100, 1)       AS pct_tarde
FROM pedidos GROUP BY anio, mes ORDER BY anio, mes;
