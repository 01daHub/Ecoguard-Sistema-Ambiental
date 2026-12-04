
-- =====================================================
-- ECOGUARD - SISTEMA INTEGRADO DE MONITORAMENTO AMBIENTAL
-- Arquivo: 08_queries.sql
-- Objetivo: Consultas para analise dos dados do sistema
-- SGBD: MySQL
-- =====================================================

USE ecoguard_db;

-- =====================================================
-- 1. CONSULTAR TODOS OS MODULOS
-- =====================================================

SELECT
    id_modulo,
    nome,
    descricao,
    ativo
FROM modulos
ORDER BY nome;

-- =====================================================
-- 2. CONSULTAR DISPOSITIVOS CADASTRADOS
-- =====================================================

SELECT
    d.id_dispositivo,
    d.nome AS dispositivo,
    m.nome AS modulo,
    d.tipo,
    d.localizacao,
    d.ativo,
    d.data_cadastro
FROM dispositivos d
INNER JOIN modulos m
    ON d.id_modulo = m.id_modulo
ORDER BY d.nome;

-- =====================================================
-- 3. CONSULTAR HISTORICO DE QUALIDADE DO AR
-- =====================================================

SELECT
    id_medicao,
    dispositivo,
    localizacao,
    poluente,
    unidade,
    valor,
    classificacao,
    data_medicao
FROM vw_historico_ar
ORDER BY data_medicao DESC;

-- =====================================================
-- 4. CONTABILIZAR MEDICOES POR CLASSIFICACAO
-- =====================================================

SELECT
    classificacao,
    COUNT(*) AS total_medicoes
FROM medicoes_ar
GROUP BY classificacao
ORDER BY total_medicoes DESC;

-- =====================================================
-- 5. CONSULTAR MEDICOES ACIMA DO LIMITE DE ATENCAO
-- =====================================================

SELECT
    m.id_medicao,
    d.nome AS dispositivo,
    tp.nome AS poluente,
    m.valor,
    tp.limite_atencao,
    tp.limite_critico,
    m.classificacao,
    m.data_medicao
FROM medicoes_ar m
INNER JOIN dispositivos d
    ON m.id_dispositivo = d.id_dispositivo
INNER JOIN tipos_poluentes tp
    ON m.id_tipo_poluente = tp.id_tipo_poluente
WHERE m.valor > tp.limite_atencao
ORDER BY m.valor DESC;

-- =====================================================
-- 6. CONSULTAR SIMULACOES DE TRATAMENTO DO AR
-- =====================================================

SELECT
    t.id_tratamento,
    m.id_medicao,
    d.nome AS dispositivo,
    tp.nome AS poluente,
    t.metodo,
    t.eficiencia_percentual,
    t.valor_inicial,
    t.valor_simulado,
    t.data_tratamento
FROM tratamentos_ar t
INNER JOIN medicoes_ar m
    ON t.id_medicao = m.id_medicao
INNER JOIN dispositivos d
    ON m.id_dispositivo = d.id_dispositivo
INNER JOIN tipos_poluentes tp
    ON m.id_tipo_poluente = tp.id_tipo_poluente
ORDER BY t.data_tratamento DESC;

-- =====================================================
-- 7. CONSULTAR SITUACAO DAS REDES COLETORAS
-- =====================================================

SELECT
    id_rede,
    rede,
    ponto_drenagem,
    localizacao,
    capacidade_maxima_kg,
    peso_atual_kg,
    ocupacao_percentual,
    obstrucao_percentual,
    status
FROM vw_situacao_redes
ORDER BY ocupacao_percentual DESC;

-- =====================================================
-- 8. CONSULTAR REDES COM OCUPACAO IGUAL OU SUPERIOR A 80%
-- =====================================================

SELECT
    id_rede,
    rede,
    capacidade_maxima_kg,
    peso_atual_kg,
    ocupacao_percentual,
    status
FROM vw_situacao_redes
WHERE ocupacao_percentual >= 80
ORDER BY ocupacao_percentual DESC;

-- =====================================================
-- 9. CONSULTAR HISTORICO DE RESIDUOS
-- =====================================================

SELECT
    id_registro,
    rede,
    categoria_residuo,
    peso_kg,
    observacao,
    data_registro
FROM vw_historico_residuos
ORDER BY data_registro DESC;

-- =====================================================
-- 10. SOMAR RESIDUOS POR CATEGORIA
-- =====================================================

SELECT
    res.categoria,
    COUNT(rr.id_registro) AS quantidade_registros,
    COALESCE(SUM(rr.peso_kg), 0) AS peso_total_kg
FROM residuos res
LEFT JOIN registros_residuos rr
    ON res.id_residuo = rr.id_residuo
GROUP BY res.id_residuo, res.categoria
ORDER BY peso_total_kg DESC;

-- =====================================================
-- 11. CONSULTAR ALERTAS EM ABERTO
-- =====================================================

SELECT
    id_alerta,
    tipo_alerta,
    mensagem,
    nivel,
    dispositivo,
    rede,
    data_alerta
FROM vw_alertas_abertos
ORDER BY data_alerta DESC;

-- =====================================================
-- 12. CONTABILIZAR ALERTAS POR NIVEL
-- =====================================================

SELECT
    nivel,
    COUNT(*) AS total_alertas
FROM alertas
WHERE status = 'ABERTO'
GROUP BY nivel
ORDER BY total_alertas DESC;

-- =====================================================
-- 13. CONSULTAR HISTORICO DE MANUTENCOES
-- =====================================================

SELECT
    id_manutencao,
    rede,
    tipo_manutencao,
    descricao,
    data_manutencao
FROM vw_historico_manutencoes
ORDER BY data_manutencao DESC;

-- =====================================================
-- 14. CONSULTAR PROCEDIMENTO DE HISTORICO DE MEDICOES
-- Substitua o numero 1 pelo ID desejado
-- =====================================================

CALL sp_historico_medicoes(1);

-- =====================================================
-- 15. CONSULTAR PROCEDIMENTO DE ALERTAS EM ABERTO
-- =====================================================

CALL sp_alertas_abertos();

-- =====================================================
-- FIM DAS CONSULTAS SQL
-- =====================================================
