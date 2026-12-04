
-- =====================================================
-- ECOGUARD - SISTEMA INTEGRADO DE MONITORAMENTO AMBIENTAL
-- Arquivo: 02_create_tables.sql
-- Objetivo: Criar as tabelas do banco de dados
-- SGBD: MySQL
-- =====================================================

USE ecoguard_db;

-- =====================================================
-- 1. TABELA: MODULOS
-- Armazena os módulos AeroGuard e AquaGuard
-- =====================================================

CREATE TABLE IF NOT EXISTS modulos (
    id_modulo INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(50) NOT NULL UNIQUE,
    descricao VARCHAR(255),
    ativo BOOLEAN NOT NULL DEFAULT TRUE
);

-- =====================================================
-- 2. TABELA: DISPOSITIVOS
-- Armazena os dispositivos vinculados aos módulos
-- =====================================================

CREATE TABLE IF NOT EXISTS dispositivos (
    id_dispositivo INT AUTO_INCREMENT PRIMARY KEY,
    id_modulo INT NOT NULL,
    nome VARCHAR(100) NOT NULL,
    tipo VARCHAR(50) NOT NULL,
    localizacao VARCHAR(150),
    ativo BOOLEAN NOT NULL DEFAULT TRUE,
    data_cadastro DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_dispositivos_modulos
        FOREIGN KEY (id_modulo)
        REFERENCES modulos(id_modulo)
);

-- =====================================================
-- 3. TABELA: TIPOS_POLUENTES
-- Armazena os tipos de poluentes monitorados
-- =====================================================

CREATE TABLE IF NOT EXISTS tipos_poluentes (
    id_tipo_poluente INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(50) NOT NULL UNIQUE,
    unidade VARCHAR(20) NOT NULL,
    limite_atencao DECIMAL(10,2) NOT NULL,
    limite_critico DECIMAL(10,2) NOT NULL,

    CONSTRAINT chk_limites_poluentes
        CHECK (limite_critico > limite_atencao),

    CONSTRAINT chk_limites_nao_negativos
        CHECK (limite_atencao >= 0 AND limite_critico >= 0)
);

-- =====================================================
-- 4. TABELA: MEDICOES_AR
-- Armazena as medições de qualidade do ar
-- =====================================================

CREATE TABLE IF NOT EXISTS medicoes_ar (
    id_medicao INT AUTO_INCREMENT PRIMARY KEY,
    id_dispositivo INT NOT NULL,
    id_tipo_poluente INT NOT NULL,
    valor DECIMAL(10,2) NOT NULL,
    classificacao VARCHAR(20) NOT NULL DEFAULT 'PENDENTE',
    data_medicao DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_medicoes_dispositivos
        FOREIGN KEY (id_dispositivo)
        REFERENCES dispositivos(id_dispositivo),

    CONSTRAINT fk_medicoes_tipos
        FOREIGN KEY (id_tipo_poluente)
        REFERENCES tipos_poluentes(id_tipo_poluente),

    CONSTRAINT chk_valor_medicao
        CHECK (valor >= 0),

    CONSTRAINT chk_classificacao_medicao
        CHECK (classificacao IN ('PENDENTE', 'NORMAL', 'ATENCAO', 'CRITICO'))
);

-- =====================================================
-- 5. TABELA: TRATAMENTOS_AR
-- Armazena simulações de tratamento do ar
-- =====================================================

CREATE TABLE IF NOT EXISTS tratamentos_ar (
    id_tratamento INT AUTO_INCREMENT PRIMARY KEY,
    id_medicao INT NOT NULL,
    metodo VARCHAR(100) NOT NULL,
    eficiencia_percentual DECIMAL(5,2) NOT NULL,
    valor_inicial DECIMAL(10,2) NOT NULL,
    valor_simulado DECIMAL(10,2) NOT NULL,
    data_tratamento DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_tratamentos_medicoes
        FOREIGN KEY (id_medicao)
        REFERENCES medicoes_ar(id_medicao),

    CONSTRAINT chk_eficiencia
        CHECK (eficiencia_percentual BETWEEN 0 AND 100),

    CONSTRAINT chk_valores_tratamento
        CHECK (valor_inicial >= 0 AND valor_simulado >= 0)
);

-- =====================================================
-- 6. TABELA: PONTOS_DRENAGEM
-- Armazena os pontos de monitoramento da drenagem
-- =====================================================

CREATE TABLE IF NOT EXISTS pontos_drenagem (
    id_ponto_drenagem INT AUTO_INCREMENT PRIMARY KEY,
    id_modulo INT NOT NULL,
    identificacao VARCHAR(50) NOT NULL UNIQUE,
    localizacao VARCHAR(150) NOT NULL,
    ativo BOOLEAN NOT NULL DEFAULT TRUE,
    data_cadastro DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_pontos_modulos
        FOREIGN KEY (id_modulo)
        REFERENCES modulos(id_modulo)
);

-- =====================================================
-- 7. TABELA: REDES_COLETORAS
-- Armazena as redes de drenagem monitoradas
-- =====================================================

CREATE TABLE IF NOT EXISTS redes_coletoras (
    id_rede INT AUTO_INCREMENT PRIMARY KEY,
    id_ponto_drenagem INT NOT NULL,
    identificacao VARCHAR(50) NOT NULL UNIQUE,
    capacidade_maxima_kg DECIMAL(10,2) NOT NULL,
    peso_atual_kg DECIMAL(10,2) NOT NULL DEFAULT 0,
    obstrucao_percentual DECIMAL(5,2) NOT NULL DEFAULT 0,
    status VARCHAR(20) NOT NULL DEFAULT 'ATIVA',
    data_instalacao DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_redes_pontos
        FOREIGN KEY (id_ponto_drenagem)
        REFERENCES pontos_drenagem(id_ponto_drenagem),

    CONSTRAINT chk_capacidade_rede
        CHECK (capacidade_maxima_kg > 0),

    CONSTRAINT chk_peso_rede
        CHECK (peso_atual_kg >= 0 AND peso_atual_kg <= capacidade_maxima_kg),

    CONSTRAINT chk_obstrucao
        CHECK (obstrucao_percentual BETWEEN 0 AND 100),

    CONSTRAINT chk_status_rede
        CHECK (status IN ('ATIVA', 'CHEIA', 'OBSTRUIDA', 'REMOVIDA'))
);

-- =====================================================
-- 8. TABELA: RESIDUOS
-- Armazena as categorias de resíduos identificados
-- =====================================================

CREATE TABLE IF NOT EXISTS residuos (
    id_residuo INT AUTO_INCREMENT PRIMARY KEY,
    categoria VARCHAR(50) NOT NULL UNIQUE,
    descricao VARCHAR(255)
);

-- =====================================================
-- 9. TABELA: REGISTROS_RESIDUOS
-- Registra os resíduos encontrados nas redes
-- =====================================================

CREATE TABLE IF NOT EXISTS registros_residuos (
    id_registro INT AUTO_INCREMENT PRIMARY KEY,
    id_rede INT NOT NULL,
    id_residuo INT NOT NULL,
    peso_kg DECIMAL(10,2) NOT NULL,
    observacao TEXT,
    data_registro DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_registros_redes
        FOREIGN KEY (id_rede)
        REFERENCES redes_coletoras(id_rede),

    CONSTRAINT fk_registros_residuos
        FOREIGN KEY (id_residuo)
        REFERENCES residuos(id_residuo),

    CONSTRAINT chk_peso_residuo
        CHECK (peso_kg > 0)
);

-- =====================================================
-- 10. TABELA: ALERTAS
-- Armazena alertas gerados pelos módulos
-- =====================================================

CREATE TABLE IF NOT EXISTS alertas (
    id_alerta INT AUTO_INCREMENT PRIMARY KEY,
    id_dispositivo INT NULL,
    id_rede INT NULL,
    tipo_alerta VARCHAR(50) NOT NULL,
    mensagem TEXT NOT NULL,
    nivel VARCHAR(20) NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'ABERTO',
    data_alerta DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_alertas_dispositivos
        FOREIGN KEY (id_dispositivo)
        REFERENCES dispositivos(id_dispositivo),

    CONSTRAINT fk_alertas_redes
        FOREIGN KEY (id_rede)
        REFERENCES redes_coletoras(id_rede),

    CONSTRAINT chk_nivel_alerta
        CHECK (nivel IN ('BAIXO', 'MEDIO', 'ALTO', 'CRITICO')),

    CONSTRAINT chk_status_alerta
        CHECK (status IN ('ABERTO', 'RESOLVIDO')),

    CONSTRAINT chk_origem_alerta
        CHECK (
            (id_dispositivo IS NOT NULL AND id_rede IS NULL)
            OR
            (id_dispositivo IS NULL AND id_rede IS NOT NULL)
        )
);

-- =====================================================
-- 11. TABELA: MANUTENCOES
-- Armazena o histórico de manutenção das redes
-- =====================================================

CREATE TABLE IF NOT EXISTS manutencoes (
    id_manutencao INT AUTO_INCREMENT PRIMARY KEY,
    id_rede INT NOT NULL,
    tipo_manutencao VARCHAR(50) NOT NULL,
    descricao TEXT,
    data_manutencao DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_manutencoes_redes
        FOREIGN KEY (id_rede)
        REFERENCES redes_coletoras(id_rede)
);

-- =====================================================
-- FIM DO SCRIPT DE CRIACAO DAS TABELAS
-- =====================================================
