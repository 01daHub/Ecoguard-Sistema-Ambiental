
-- =====================================================
-- ECOGUARD - SISTEMA INTEGRADO DE MONITORAMENTO AMBIENTAL
-- Arquivo: 07_test_data.sql
-- Objetivo: Inserir dados ficticios para testes
-- SGBD: MySQL
-- =====================================================

USE ecoguard_db;

-- =====================================================
-- 1. CADASTRO DOS MODULOS
-- =====================================================

INSERT IGNORE INTO modulos (nome, descricao)
VALUES
(
    'AeroGuard',
    'Modulo de monitoramento e simulacao da qualidade do ar'
),
(
    'AquaGuard',
    'Modulo de monitoramento de residuos em redes de drenagem'
);

-- =====================================================
-- 2. CADASTRO DOS TIPOS DE POLUENTES
-- Limites ilustrativos para simulacao academica
-- =====================================================

INSERT IGNORE INTO tipos_poluentes
(nome, unidade, limite_atencao, limite_critico)
VALUES
('PM2.5', 'ug/m3', 25.00, 50.00),
('PM10', 'ug/m3', 50.00, 100.00);

-- =====================================================
-- 3. CADASTRO DOS DISPOSITIVOS AEROGUARD
-- =====================================================

INSERT INTO dispositivos
(id_modulo, nome, tipo, localizacao)
SELECT
    id_modulo,
    'AeroGuard Sensor 01',
    'Monitoramento de particulas',
    'Area urbana - Ponto de teste 01'
FROM modulos
WHERE nome = 'AeroGuard'
AND NOT EXISTS (
    SELECT 1
    FROM dispositivos
    WHERE nome = 'AeroGuard Sensor 01'
);

-- =====================================================
-- 4. CADASTRO DOS PONTOS DE DRENAGEM AQUAGUARD
-- =====================================================

INSERT INTO pontos_drenagem
(id_modulo, identificacao, localizacao)
SELECT
    id_modulo,
    'AQ-PONTO-001',
    'Area urbana - Bueiro de teste 01'
FROM modulos
WHERE nome = 'AquaGuard'
AND NOT EXISTS (
    SELECT 1
    FROM pontos_drenagem
    WHERE identificacao = 'AQ-PONTO-001'
);

-- =====================================================
-- 5. CADASTRO DA REDE COLETORA
-- =====================================================

INSERT INTO redes_coletoras
(
    id_ponto_drenagem,
    identificacao,
    capacidade_maxima_kg,
    peso_atual_kg,
    obstrucao_percentual,
    status
)
SELECT
    id_ponto_drenagem,
    'AQ-REDE-001',
    50.00,
    0.00,
    0.00,
    'ATIVA'
FROM pontos_drenagem
WHERE identificacao = 'AQ-PONTO-001'
AND NOT EXISTS (
    SELECT 1
    FROM redes_coletoras
    WHERE identificacao = 'AQ-REDE-001'
);

-- =====================================================
-- 6. CADASTRO DAS CATEGORIAS DE RESIDUOS
-- =====================================================

INSERT IGNORE INTO residuos (categoria, descricao)
VALUES
(
    'Plastico',
    'Embalagens, sacolas e outros materiais plasticos'
),
(
    'Metal',
    'Latas e pequenos objetos metalicos'
),
(
    'Papel',
    'Papeis e embalagens de papelao'
),
(
    'Organico',
    'Restos de origem organica'
);

-- =====================================================
-- 7. REGISTRO DE MEDICOES DO AEROGUARD
-- O trigger classificara automaticamente os valores
-- =====================================================

INSERT INTO medicoes_ar
(
    id_dispositivo,
    id_tipo_poluente,
    valor,
    data_medicao
)
SELECT
    d.id_dispositivo,
    tp.id_tipo_poluente,
    20.00,
    '2026-12-02 10:00:00'
FROM dispositivos d
CROSS JOIN tipos_poluentes tp
WHERE d.nome = 'AeroGuard Sensor 01'
AND tp.nome = 'PM2.5'
AND NOT EXISTS (
    SELECT 1
    FROM medicoes_ar m
    WHERE m.id_dispositivo = d.id_dispositivo
      AND m.id_tipo_poluente = tp.id_tipo_poluente
      AND m.data_medicao = '2026-12-02 10:00:00'
);

INSERT INTO medicoes_ar
(
    id_dispositivo,
    id_tipo_poluente,
    valor,
    data_medicao
)
SELECT
    d.id_dispositivo,
    tp.id_tipo_poluente,
    35.00,
    '2026-12-02 10:05:00'
FROM dispositivos d
CROSS JOIN tipos_poluentes tp
WHERE d.nome = 'AeroGuard Sensor 01'
AND tp.nome = 'PM2.5'
AND NOT EXISTS (
    SELECT 1
    FROM medicoes_ar m
    WHERE m.id_dispositivo = d.id_dispositivo
      AND m.id_tipo_poluente = tp.id_tipo_poluente
      AND m.data_medicao = '2026-12-02 10:05:00'
);

INSERT INTO medicoes_ar
(
    id_dispositivo,
    id_tipo_poluente,
    valor,
    data_medicao
)
SELECT
    d.id_dispositivo,
    tp.id_tipo_poluente,
    65.00,
    '2026-12-02 10:10:00'
FROM dispositivos d
CROSS JOIN tipos_poluentes tp
WHERE d.nome = 'AeroGuard Sensor 01'
AND tp.nome = 'PM2.5'
AND NOT EXISTS (
    SELECT 1
    FROM medicoes_ar m
    WHERE m.id_dispositivo = d.id_dispositivo
      AND m.id_tipo_poluente = tp.id_tipo_poluente
      AND m.data_medicao = '2026-12-02 10:10:00'
);

-- =====================================================
-- 8. REGISTRO DE RESIDUOS NO AQUAGUARD
-- =====================================================

INSERT INTO registros_residuos
(
    id_rede,
    id_residuo,
    peso_kg,
    observacao,
    data_registro
)
SELECT
    r.id_rede,
    res.id_residuo,
    5.50,
    'Registro ficticio de residuos plasticos',
    '2026-12-02 10:15:00'
FROM redes_coletoras r
CROSS JOIN residuos res
WHERE r.identificacao = 'AQ-REDE-001'
AND res.categoria = 'Plastico'
AND NOT EXISTS (
    SELECT 1
    FROM registros_residuos rr
    WHERE rr.id_rede = r.id_rede
      AND rr.id_residuo = res.id_residuo
      AND rr.data_registro = '2026-12-02 10:15:00'
);

-- =====================================================
-- 9. ATUALIZACAO DO PESO DA REDE
-- Simula o acumulo de residuos registrados
-- =====================================================

UPDATE redes_coletoras r
SET r.peso_atual_kg = (
    SELECT COALESCE(SUM(rr.peso_kg), 0)
    FROM registros_residuos rr
    WHERE rr.id_rede = r.id_rede
)
WHERE r.identificacao = 'AQ-REDE-001';

-- =====================================================
-- 10. CADASTRO DE ALERTA DO AEROGUARD
-- =====================================================

INSERT INTO alertas
(
    id_dispositivo,
    id_rede,
    tipo_alerta,
    mensagem,
    nivel,
    status,
    data_alerta
)
SELECT
    d.id_dispositivo,
    NULL,
    'QUALIDADE_DO_AR',
    'Concentracao de PM2.5 acima do limite critico.',
    'CRITICO',
    'ABERTO',
    '2026-12-02 10:20:00'
FROM dispositivos d
WHERE d.nome = 'AeroGuard Sensor 01'
AND NOT EXISTS (
    SELECT 1
    FROM alertas a
    WHERE a.id_dispositivo = d.id_dispositivo
      AND a.id_rede IS NULL
      AND a.tipo_alerta = 'QUALIDADE_DO_AR'
      AND a.data_alerta = '2026-12-02 10:20:00'
);

-- =====================================================
-- FIM DOS DADOS DE TESTE
-- =====================================================
