
-- =====================================================
-- ECOGUARD - SISTEMA INTEGRADO DE MONITORAMENTO AMBIENTAL
-- Arquivo: 03_constraints_indexes.sql
-- Objetivo: Criar indices para otimizar consultas
-- SGBD: MySQL
-- =====================================================

USE ecoguard_db;

-- =====================================================
-- 1. INDICES DE DISPOSITIVOS
-- Facilitam consultas por modulo e situacao
-- =====================================================

CREATE INDEX idx_dispositivos_modulo_ativo
ON dispositivos (id_modulo, ativo);

-- =====================================================
-- 2. INDICES DE MEDICOES DO AR
-- Facilitam consultas por dispositivo, poluente e data
-- =====================================================

CREATE INDEX idx_medicoes_dispositivo_data
ON medicoes_ar (id_dispositivo, data_medicao);

CREATE INDEX idx_medicoes_poluente_data
ON medicoes_ar (id_tipo_poluente, data_medicao);

CREATE INDEX idx_medicoes_classificacao_data
ON medicoes_ar (classificacao, data_medicao);

-- =====================================================
-- 3. INDICES DE TRATAMENTOS
-- Facilitam a consulta do historico de tratamentos
-- =====================================================

CREATE INDEX idx_tratamentos_medicao_data
ON tratamentos_ar (id_medicao, data_tratamento);

-- =====================================================
-- 4. INDICES DE PONTOS DE DRENAGEM
-- Facilitam consultas por modulo e situacao
-- =====================================================

CREATE INDEX idx_pontos_modulo_ativo
ON pontos_drenagem (id_modulo, ativo);

-- =====================================================
-- 5. INDICES DE REDES COLETORAS
-- Facilitam o monitoramento das redes
-- =====================================================

CREATE INDEX idx_redes_ponto_status
ON redes_coletoras (id_ponto_drenagem, status);

CREATE INDEX idx_redes_status_obstrucao
ON redes_coletoras (status, obstrucao_percentual);

-- =====================================================
-- 6. INDICES DE REGISTROS DE RESIDUOS
-- Facilitam consultas por rede, residuo e data
-- =====================================================

CREATE INDEX idx_registros_rede_data
ON registros_residuos (id_rede, data_registro);

CREATE INDEX idx_registros_residuo
ON registros_residuos (id_residuo);

-- =====================================================
-- 7. INDICES DE ALERTAS
-- Facilitam a consulta de alertas por status,
-- nivel de gravidade, dispositivo ou rede
-- =====================================================

CREATE INDEX idx_alertas_status_nivel_data
ON alertas (status, nivel, data_alerta);

CREATE INDEX idx_alertas_dispositivo_data
ON alertas (id_dispositivo, data_alerta);

CREATE INDEX idx_alertas_rede_data
ON alertas (id_rede, data_alerta);

-- =====================================================
-- 8. INDICES DE MANUTENCOES
-- Facilitam a consulta do historico de manutencao
-- =====================================================

CREATE INDEX idx_manutencoes_rede_data
ON manutencoes (id_rede, data_manutencao);

-- =====================================================
-- FIM DO SCRIPT DE INDICES
-- =====================================================
