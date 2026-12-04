
-- =====================================================
-- ECOGUARD - SISTEMA INTEGRADO DE MONITORAMENTO AMBIENTAL
-- Arquivo: 06_procedures.sql
-- Objetivo: Criar procedimentos armazenados
-- SGBD: MySQL
-- =====================================================

USE ecoguard_db;

-- Remove os procedimentos anteriores, caso existam
DROP PROCEDURE IF EXISTS sp_historico_medicoes;
DROP PROCEDURE IF EXISTS sp_alertas_abertos;

DELIMITER $$

-- =====================================================
-- 1. PROCEDURE: HISTORICO DE MEDICOES
--
-- Recebe o ID de um dispositivo e retorna
-- suas medicoes de qualidade do ar.
-- =====================================================

CREATE PROCEDURE sp_historico_medicoes(
    IN p_id_dispositivo INT
)
BEGIN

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
    WHERE EXISTS (
        SELECT 1
        FROM dispositivos d
        WHERE d.id_dispositivo = p_id_dispositivo
          AND d.nome = vw_historico_ar.dispositivo
    )
    AND EXISTS (
        SELECT 1
        FROM medicoes_ar m
        WHERE m.id_medicao = vw_historico_ar.id_medicao
          AND m.id_dispositivo = p_id_dispositivo
    )
    ORDER BY data_medicao DESC;

END$$

-- =====================================================
-- 2. PROCEDURE: ALERTAS EM ABERTO
--
-- Retorna todos os alertas que ainda precisam
-- de resolucao, organizados por data.
-- =====================================================

CREATE PROCEDURE sp_alertas_abertos()
BEGIN

    SELECT
        id_alerta,
        tipo_alerta,
        mensagem,
        nivel,
        status,
        data_alerta,
        dispositivo,
        rede
    FROM vw_alertas_abertos
    ORDER BY data_alerta DESC;

END$$

DELIMITER ;

-- =====================================================
-- FIM DO SCRIPT DE PROCEDURES
-- =====================================================
CALL sp_historico_medicoes(1);
CALL sp_alertas_abertos();