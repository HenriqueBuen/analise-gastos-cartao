SELECT
    COUNT(*)                                       AS total_transacoes,
    ROUND(SUM(valor), 2)                           AS gasto_total,
    ROUND(AVG(valor), 2)                           AS ticket_medio,
    MIN(data::DATE)                                AS primeira_transacao,
    MAX(data::DATE)                                AS ultima_transacao
FROM transacoes;

SELECT
    categoria,
    COUNT(*)                                       AS qtd_transacoes,
    ROUND(SUM(valor), 2)                           AS total_gasto,
    ROUND(AVG(valor), 2)                           AS ticket_medio,
    ROUND(
        SUM(valor) * 100.0 / SUM(SUM(valor)) OVER ()
    , 1)                                           AS participacao_pct
FROM transacoes
GROUP BY categoria
ORDER BY total_gasto DESC;

SELECT
    parcelado,
    COUNT(*)                                       AS qtd_transacoes,
    ROUND(SUM(valor), 2)                           AS total_gasto,
    ROUND(AVG(valor), 2)                           AS ticket_medio,
    ROUND(MAX(valor), 2)                           AS maior_compra
FROM transacoes
GROUP BY parcelado
ORDER BY ticket_medio DESC;

SELECT
    TO_CHAR(data, 'Day')                           AS dia_semana,
    EXTRACT(DOW FROM data)                         AS num_dia,  -- 0=Dom, 6=Sáb
    COUNT(*)                                       AS qtd_transacoes,
    ROUND(SUM(valor), 2)                           AS total_gasto,
    ROUND(AVG(valor), 2)                           AS ticket_medio
FROM transacoes
GROUP BY dia_semana, num_dia
ORDER BY num_dia;

SELECT
    TO_CHAR(data, 'YYYY-MM')                       AS mes_ano,
    COUNT(*)                                       AS qtd_transacoes,
    ROUND(SUM(valor), 2)                           AS total_gasto,
    ROUND(
        SUM(valor) - LAG(SUM(valor)) OVER (ORDER BY TO_CHAR(data, 'YYYY-MM'))
    , 2)                                           AS variacao_vs_mes_anterior
FROM transacoes
GROUP BY mes_ano
ORDER BY mes_ano;

SELECT
    estabelecimento,
    categoria,
    COUNT(*)                                       AS qtd_visitas,
    ROUND(SUM(valor), 2)                           AS total_gasto,
    ROUND(AVG(valor), 2)                           AS ticket_medio
FROM transacoes
GROUP BY estabelecimento, categoria
ORDER BY total_gasto DESC
LIMIT 10;

WITH estatisticas AS (
    SELECT
        AVG(valor)    AS media,
        STDDEV(valor) AS desvio
    FROM transacoes
)
SELECT
    t.transacao_id,
    t.data,
    t.categoria,
    t.estabelecimento,
    t.valor,
    ROUND((t.valor - e.media) / e.desvio, 2)      AS z_score
FROM transacoes t, estatisticas e
WHERE (t.valor - e.media) / e.desvio > 2.5
ORDER BY z_score DESC;

SELECT
    EXTRACT(HOUR FROM data)                        AS hora,
    COUNT(*)                                       AS qtd_transacoes,
    ROUND(SUM(valor), 2)                           AS total_gasto,
    ROUND(AVG(valor), 2)                           AS ticket_medio
FROM transacoes
GROUP BY hora
ORDER BY hora;

SELECT
    categoria,
    CASE
        WHEN EXTRACT(DOW FROM data) IN (0, 6) THEN 'Fim de semana'
        ELSE 'Dias úteis'
    END                                            AS periodo,
    COUNT(*)                                       AS qtd_transacoes,
    ROUND(SUM(valor), 2)                           AS total_gasto,
    ROUND(AVG(valor), 2)                           AS ticket_medio
FROM transacoes
WHERE categoria = 'Lazer'
GROUP BY categoria, periodo
ORDER BY total_gasto DESC;
