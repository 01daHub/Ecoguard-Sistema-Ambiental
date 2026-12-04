
# MODELO LÓGICO — ECOGUARD

## Sistema Integrado de Monitoramento e Prevenção Ambiental

O modelo lógico apresenta a organização do banco de dados relacional do EcoGuard, identificando suas tabelas, atributos, chaves e restrições de integridade.

### Legenda

- PK: Chave Primária.
- FK: Chave Estrangeira.
- UNIQUE: Impede valores duplicados.
- NOT NULL: Campo obrigatório.
- CHECK: Valida uma condição definida.

---

## 1. MODULOS

| Campo | Restrição |
|---|---|
| id_modulo | PK |
| nome | UNIQUE, NOT NULL |
| descricao | — |
| ativo | — |

Relacionamento: um módulo pode possuir vários dispositivos e pontos de drenagem.

Cardinalidade: 1:N.

## 2. DISPOSITIVOS

| Campo | Restrição |
|---|---|
| id_dispositivo | PK |
| id_modulo | FK |
| nome | — |
| tipo | — |
| localizacao | — |
| ativo | — |
| data_cadastro | — |

Relacionamento: cada dispositivo pertence a um módulo e pode registrar várias medições.

Cardinalidades: MODULOS 1:N DISPOSITIVOS; DISPOSITIVOS 1:N MEDICOES_AR.

## 3. TIPOS_POLUENTES

| Campo | Restrição |
|---|---|
| id_tipo_poluente | PK |
| nome | UNIQUE, NOT NULL |
| unidade | — |
| limite_atencao | — |
| limite_critico | — |

CHECK: o limite crítico deve ser maior que o limite de atenção.

Relacionamento: um tipo de poluente pode estar presente em várias medições.

Cardinalidade: 1:N.

## 4. MEDICOES_AR

| Campo | Restrição |
|---|---|
| id_medicao | PK |
| id_dispositivo | FK |
| id_tipo_poluente | FK |
| valor | — |
| classificacao | CHECK |
| data_medicao | — |

Classificações permitidas: PENDENTE, NORMAL, ATENCAO e CRITICO.

Relacionamentos:
- Cada medição pertence a um dispositivo.
- Cada medição está associada a um tipo de poluente.
- Uma medição pode possuir vários registros de tratamento.

Cardinalidades: 1:N nos três relacionamentos correspondentes.

## 5. TRATAMENTOS_AR

| Campo | Restrição |
|---|---|
| id_tratamento | PK |
| id_medicao | FK |
| metodo | — |
| eficiencia_percentual | — |
| valor_inicial | — |
| valor_simulado | — |
| data_tratamento | — |

Relacionamento: cada tratamento está associado a uma medição.

Cardinalidade: MEDICOES_AR 1:N TRATAMENTOS_AR.

Observação: o tratamento é uma simulação matemática, não uma filtragem física do ar.

## 6. PONTOS_DRENAGEM

| Campo | Restrição |
|---|---|
| id_ponto_drenagem | PK |
| id_modulo | FK |
| identificacao | UNIQUE |
| localizacao | — |
| ativo | — |
| data_cadastro | — |

Relacionamento: cada ponto pertence a um módulo e pode estar relacionado a várias redes coletoras.

Cardinalidade: 1:N.

## 7. REDES_COLETORAS

| Campo | Restrição |
|---|---|
| id_rede | PK |
| id_ponto_drenagem | FK |
| identificacao | UNIQUE |
| capacidade_maxima_kg | — |
| peso_atual_kg | — |
| obstrucao_percentual | — |
| status | CHECK |
| data_instalacao | — |

Status permitidos: ATIVA, CHEIA, OBSTRUIDA e REMOVIDA.

Relacionamentos:
- Cada rede está associada a um ponto de drenagem.
- Uma rede pode possuir vários registros de resíduos.
- Uma rede pode possuir vários registros de manutenção.

## 8. RESIDUOS

| Campo | Restrição |
|---|---|
| id_residuo | PK |
| categoria | UNIQUE |
| descricao | — |

Relacionamento: uma categoria de resíduo pode aparecer em vários registros.

Cardinalidade: 1:N.

## 9. REGISTROS_RESIDUOS

| Campo | Restrição |
|---|---|
| id_registro | PK |
| id_rede | FK |
| id_residuo | FK |
| peso_kg | — |
| observacao | — |
| data_registro | — |

Relacionamentos:
- Cada registro pertence a uma rede coletora.
- Cada registro identifica um tipo de resíduo.

Cardinalidades: REDES_COLETORAS 1:N REGISTROS_RESIDUOS e RESIDUOS 1:N REGISTROS_RESIDUOS.

## 10. ALERTAS

| Campo | Restrição |
|---|---|
| id_alerta | PK |
| id_dispositivo | FK, NULL |
| id_rede | FK, NULL |
| tipo_alerta | — |
| mensagem | — |
| nivel | CHECK |
| status | CHECK |
| data_alerta | — |

Níveis permitidos: BAIXO, MEDIO, ALTO e CRITICO.

Status permitidos: ABERTO e RESOLVIDO.

Regra especial: cada alerta deve estar relacionado a exatamente uma origem: um dispositivo ou uma rede coletora.

## 11. MANUTENCOES

| Campo | Restrição |
|---|---|
| id_manutencao | PK |
| id_rede | FK |
| tipo_manutencao | — |
| descricao | — |
| data_manutencao | — |

Relacionamento: uma rede coletora pode possuir vários registros de manutenção.

Cardinalidade: 1:N.

---

## 12. RESUMO DAS CARDINALIDADES

| Origem | Destino | Cardinalidade |
|---|---|---|
| MODULOS | DISPOSITIVOS | 1:N |
| MODULOS | PONTOS_DRENAGEM | 1:N |
| DISPOSITIVOS | MEDICOES_AR | 1:N |
| TIPOS_POLUENTES | MEDICOES_AR | 1:N |
| MEDICOES_AR | TRATAMENTOS_AR | 1:N |
| PONTOS_DRENAGEM | REDES_COLETORAS | 1:N |
| REDES_COLETORAS | REGISTROS_RESIDUOS | 1:N |
| RESIDUOS | REGISTROS_RESIDUOS | 1:N |
| REDES_COLETORAS | MANUTENCOES | 1:N |
| DISPOSITIVOS | ALERTAS | 1:N |
| REDES_COLETORAS | ALERTAS | 1:N |

---

## 13. INTEGRIDADE E NORMALIZAÇÃO

O banco utiliza chaves primárias e estrangeiras para identificar os registros e estabelecer os relacionamentos.

As restrições UNIQUE evitam duplicidades em campos específicos. NOT NULL define campos obrigatórios e CHECK estabelece regras de validação.

A normalização deverá ser demonstrada por meio da análise das dependências funcionais e da aplicação das três formas normais (1FN, 2FN e 3FN), com suas respectivas justificativas.
