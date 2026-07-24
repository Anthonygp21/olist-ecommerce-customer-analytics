-- Esquema estrella: pedidos entregados de Olist (2016-2018)
DROP TABLE IF EXISTS pedidos;
DROP TABLE IF EXISTS dim_estado;
DROP TABLE IF EXISTS dim_categoria;

CREATE TABLE dim_estado (
    estado_id INTEGER PRIMARY KEY,
    estado    TEXT NOT NULL,
    region    TEXT NOT NULL
);

CREATE TABLE dim_categoria (
    categoria_id INTEGER PRIMARY KEY,
    categoria    TEXT NOT NULL
);

CREATE TABLE pedidos (
    pedido_id               INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id                TEXT NOT NULL,
    cliente_unico_id        TEXT,
    estado_id               INTEGER REFERENCES dim_estado(estado_id),
    categoria_id            INTEGER REFERENCES dim_categoria(categoria_id),
    estado_vendedor         TEXT,
    fecha_compra            TEXT,
    anio                    INTEGER,
    mes                     INTEGER,
    dias_entrega_real       INTEGER,
    dias_entrega_prometidos INTEGER,
    dias_retraso            INTEGER,
    entrega_tarde           INTEGER,
    dias_aprobacion         INTEGER,
    dias_despacho           INTEGER,
    dias_transporte         INTEGER,
    valor_pedido            REAL,
    valor_flete             REAL,
    review_score            INTEGER,
    resena_negativa         INTEGER,
    tipo_pago               TEXT,
    cuotas                  INTEGER
);

CREATE INDEX idx_pedidos_estado ON pedidos(estado_id);
CREATE INDEX idx_pedidos_anio   ON pedidos(anio);
CREATE INDEX idx_pedidos_tarde  ON pedidos(entrega_tarde);
