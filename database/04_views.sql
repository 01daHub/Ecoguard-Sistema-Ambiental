
-- =====================================================
-- ECOGUARD - SISTEMA INTEGRADO DE MONITORAMENTO AMBIENTAL
-- Arquivo: 04_views.sql
-- Objetivo: Criar visualizacoes para consultas do sistema
-- SGBD: MySQL
-- =====================================================

USE ecoguard_db;

-- =====================================================
-- 1. VIEW: HISTORICO DE QUALIDADE DO AR
-- Reune medicoes, dispositivos e tipos de poluentes
-- =====================================================

CREATE OR REPLACE VIEW vw_historico_ar AS
SELECT
    m.id_medicao,
    d.nome AS dispositivo,
    d.localizacao,
    tp.nome AS poluente,
    tp.unidade,
    m.valor,
    m.classificacao,
    m.data_medicao
FROM medicoes_ar m
INNER JOIN dispositivos d
    ON m.id_dispositivo = d.id_dispositivo
INNER JOIN tipos_poluentes tp
    ON m.id_tipo_poluente = tp.id_tipo_poluente;

-- =====================================================
-- 2. VIEW: SITUACAO DAS REDES COLETORAS
-- Exibe capacidade, peso e percentual de obstrucao
-- =====================================================

CREATE OR REPLACE VIEW vw_situacao_redes AS
SELECT
    r.id_rede,
    r.identificacao AS rede,
    p.identificacao AS ponto_drenagem,
    p.localizacao,
    r.capacidade_maxima_kg,
    r.peso_atual_kg,
    r.obstrucao_percentual,
    ROUND(
        (r.peso_atual_kg / r.capacidade_maxima_kg) * 100,
        2
    ) AS ocupacao_percentual,
    r.status,
    r.data_instalacao
FROM redes_coletoras r
INNER JOIN pontos_drenagem p
    ON r.id_ponto_drenagem = p.id_ponto_drenagem;

-- =====================================================
-- 3. VIEW: ALERTAS EM ABERTO
-- Exibe alertas que ainda precisam de resolucao
-- =====================================================

CREATE OR REPLACE VIEW vw_alertas_abertos AS
SELECT
    a.id_alerta,
    a.tipo_alerta,
    a.mensagem,
    a.nivel,
    a.status,
    a.data_alerta,
    d.nome AS dispositivo,
    r.identificacao AS rede
FROM alertas a
LEFT JOIN dispositivos d
    ON a.id_dispositivo = d.id_dispositivo
LEFT JOIN redes_coletoras r
    ON a.id_rede = r.id_rede
WHERE a.status = 'ABERTO';

-- =====================================================
-- 4. VIEW: HISTORICO DE RESIDUOS
-- Exibe os residuos registrados em cada rede
-- =====================================================

CREATE OR REPLACE VIEW vw_historico_residuos AS
SELECT
    rr.id_registro,
    rc.identificacao AS rede,
    res.categoria AS categoria_residuo,
    rr.peso_kg,
    rr.observacao,
    rr.data_registro
FROM registros_residuos rr
INNER JOIN redes_coletoras rc
    ON rr.id_rede = rc.id_rede
INNER JOIN residuos res
    ON rr.id_residuo = res.id_residuo;

-- =====================================================
-- 5. VIEW: HISTORICO DE MANUTENCOES
-- Exibe os servicos realizados nas redes
-- =====================================================

CREATE OR REPLACE VIEW vw_historico_manutencoes AS
SELECT
    m.id_manutencao,
    r.identificacao AS rede,
    m.tipo_manutencao,
    m.descricao,
    m.data_manutencao
FROM manutencoes m
INNER JOIN redes_coletoras r
    ON m.id_rede = r.id_rede;

-- =====================================================
-- FIM DO SCRIPT DE VIEWS
-- =====================================================
