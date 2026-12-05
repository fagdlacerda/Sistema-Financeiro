# Dados — Sistema da Draga

> Fase 7 do roadmap · Rascunho de 05/12/2026
> Base: `04-requisitos.md` e `06-arquitetura.md`. Este documento substitui o MER e o DER do exercício de banco de dados, já com todas as decisões tomadas depois dele.

## Modelo lógico (DER)

O sistema completo tem 14 tabelas. As que entram nas fatias 1 a 3 estão marcadas com ★ e têm o modelo físico detalhado mais abaixo. As outras ganham o modelo físico no começo da fatia delas.

```mermaid
erDiagram
  USUARIO ||--o{ SESSAO : abre
  USUARIO ||--o{ LANCAMENTO : registra
  USUARIO ||--o{ AUDITORIA : gera
  CATEGORIA ||--o{ LANCAMENTO : classifica
  CARGA |o--o{ LANCAMENTO : gera
  FUNCIONARIO |o--o{ LANCAMENTO : recebe
  PARCEIRO |o--o{ LANCAMENTO : paga
  TIPO_CAMINHAO ||--o{ PRECO : tem
  MATERIAL ||--o{ PRECO : tem
  TIPO_CAMINHAO ||--o{ CARGA : classifica
  MATERIAL ||--o{ CARGA : compoe
  PRECO |o--o{ CARGA : sugere
  PARCERIA ||--o{ CARGA : cobre
  PARCEIRO ||--o{ PARCERIA : firma
  FUNCIONARIO ||--o{ SALARIO : tem

  USUARIO {
    bigint id PK
    varchar nome
    varchar email UK
    text senha_hash
    boolean ativo
  }
  SESSAO {
    text id PK "hash do token"
    bigint usuario_id FK
    timestamptz ultimo_uso_em
    timestamptz encerrada_em "nulo"
  }
  TENTATIVA_LOGIN {
    bigint id PK
    varchar email
    boolean sucesso
    timestamptz criado_em
  }
  CATEGORIA {
    bigint id PK
    varchar nome UK
    varchar natureza
    boolean ativa
  }
  LANCAMENTO {
    bigint id PK
    date data
    date competencia
    bigint categoria_id FK
    numeric valor
    varchar descricao
    bigint carga_id FK "nulo, fatia 5"
    bigint funcionario_id FK "nulo, fatia 7"
    bigint parceiro_id FK "nulo, fatia 6"
  }
  AUDITORIA {
    bigint id PK
    varchar tabela
    bigint registro_id
    varchar acao
    jsonb dados_antes
    jsonb dados_depois
    bigint usuario_id FK
  }
  TIPO_CAMINHAO {
    bigint id PK
    varchar nome UK
    int eixos
  }
  MATERIAL {
    bigint id PK
    varchar nome UK
  }
  PRECO {
    bigint id PK
    bigint tipo_caminhao_id FK
    bigint material_id FK
    numeric valor
    date vigente_desde
    date vigente_ate "nulo"
  }
  CARGA {
    bigint id PK
    timestamptz saida_em
    bigint tipo_caminhao_id FK
    bigint material_id FK
    bigint preco_id FK "nulo"
    numeric valor_cobrado
    text motivo_ajuste "nulo"
    varchar placa "nulo"
    varchar origem
    varchar status
    bigint parceria_id FK
  }
  PARCEIRO {
    bigint id PK
    varchar nome
    varchar documento UK
    varchar telefone
    varchar email
  }
  PARCERIA {
    bigint id PK
    bigint parceiro_id FK
    varchar modelo
    date inicio
    date fim "nulo"
  }
  FUNCIONARIO {
    bigint id PK
    varchar nome
    varchar cpf UK
    varchar telefone
    varchar funcao
    date admissao
    date desligamento "nulo"
  }
  SALARIO {
    bigint id PK
    bigint funcionario_id FK
    numeric valor
    date vigente_desde
    date vigente_ate "nulo"
  }
```

| Tabela | Fatia | Observação |
| --- | --- | --- |
| ★ usuario | 1 | Criado por um comando de terminal (não há tela de cadastro na v1). |
| ★ categoria | 2 | Já nasce com as categorias iniciais. |
| ★ lancamento | 2 | As colunas que ligam a cargas, funcionários e parceiros entram nas fatias delas, por migração. |
| ★ sessao | 1 | |
| ★ tentativa_login | 1 | Separada do usuário para bloquear tentativas até de e-mails que não existem. |
| ★ auditoria | 3 | |
| tipo_caminhao, material, preco | 4 | |
| carga | 5 | |
| parceiro, parceria | 6 | |
| funcionario, salario | 7 | |

As colunas `criado_por`, `criado_em`, `atualizado_por` e `atualizado_em` existem em todas as tabelas de negócio, mas foram omitidas do diagrama para ele caber na tela.

## O que mudou desde o exercício

| Mudança | Por quê |
| --- | --- |
| Saiu a coluna `papel` do usuário | Só existe um tipo de usuário (PRD) |
| Saiu o estorno (`estorno_de_id`) | Lançamentos são corrigidos direto, com auditoria (ADR 0006) |
| Entraram `sessao` e `tentativa_login` | Login com sessão no banco e bloqueio por tentativas (ADR 0005, RNF-03, RNF-04) |
| Entraram `atualizado_por` e `atualizado_em` | Com correção direta, é útil ver na própria linha quem mexeu por último. O histórico completo continua na auditoria |

## Modelo físico — fatias 1 a 3

Script para PostgreSQL. Na prática, ele será escrito como migrações do Alembic, uma por fatia. Aqui ele aparece junto para facilitar a revisão.

```sql
-- ============ Fatia 1 ============

CREATE TABLE usuario (
  id          bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  nome        varchar(100) NOT NULL,
  email       varchar(254) NOT NULL,
  senha_hash  text         NOT NULL,
  ativo       boolean      NOT NULL DEFAULT true,
  criado_em   timestamptz  NOT NULL DEFAULT now()
);
-- E-mail único sem diferenciar maiúsculas e minúsculas
CREATE UNIQUE INDEX usuario_email_unico ON usuario (lower(email));

CREATE TABLE sessao (
  id             text         PRIMARY KEY,  -- hash do token, nunca o token em si
  usuario_id     bigint       NOT NULL REFERENCES usuario (id),
  criado_em      timestamptz  NOT NULL DEFAULT now(),
  ultimo_uso_em  timestamptz  NOT NULL DEFAULT now(),
  encerrada_em   timestamptz
);
CREATE INDEX sessao_usuario_idx ON sessao (usuario_id);

CREATE TABLE tentativa_login (
  id         bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  email      varchar(254) NOT NULL,
  sucesso    boolean      NOT NULL,
  criado_em  timestamptz  NOT NULL DEFAULT now()
);
CREATE INDEX tentativa_login_email_idx ON tentativa_login (lower(email), criado_em);

-- ============ Fatia 2 ============

CREATE TABLE categoria (
  id          bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  nome        varchar(60)  NOT NULL,
  natureza    varchar(7)   NOT NULL CHECK (natureza IN ('receita', 'despesa')),
  ativa       boolean      NOT NULL DEFAULT true,
  criado_por  bigint       NOT NULL REFERENCES usuario (id),
  criado_em   timestamptz  NOT NULL DEFAULT now()
);
CREATE UNIQUE INDEX categoria_nome_unico ON categoria (lower(nome));

CREATE TABLE lancamento (
  id              bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  data            date          NOT NULL,
  competencia     date          NOT NULL CHECK (extract(day FROM competencia) = 1),
  categoria_id    bigint        NOT NULL REFERENCES categoria (id) ON DELETE RESTRICT,
  valor           numeric(12,2) NOT NULL CHECK (valor > 0),
  descricao       varchar(200),
  criado_por      bigint        NOT NULL REFERENCES usuario (id),
  criado_em       timestamptz   NOT NULL DEFAULT now(),
  atualizado_por  bigint        REFERENCES usuario (id),
  atualizado_em   timestamptz
);
CREATE INDEX lancamento_data_idx        ON lancamento (data);
CREATE INDEX lancamento_competencia_idx ON lancamento (competencia);
CREATE INDEX lancamento_categoria_idx   ON lancamento (categoria_id);

-- ============ Fatia 3 ============

CREATE TABLE auditoria (
  id            bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  tabela        varchar(50)  NOT NULL,
  registro_id   bigint       NOT NULL,
  acao          varchar(8)   NOT NULL CHECK (acao IN ('criar', 'alterar', 'excluir')),
  dados_antes   jsonb,
  dados_depois  jsonb,
  usuario_id    bigint       NOT NULL REFERENCES usuario (id),
  alterado_em   timestamptz  NOT NULL DEFAULT now()
);
CREATE INDEX auditoria_registro_idx ON auditoria (tabela, registro_id);

-- O usuário de banco do backend só pode inserir na auditoria (RN-16)
REVOKE UPDATE, DELETE ON auditoria FROM app_draga;

-- ============ Todas as tabelas ============
-- Bloqueia a API automática do Supabase (ver 06-arquitetura.md)
ALTER TABLE usuario         ENABLE ROW LEVEL SECURITY;
ALTER TABLE categoria       ENABLE ROW LEVEL SECURITY;
ALTER TABLE lancamento      ENABLE ROW LEVEL SECURITY;
ALTER TABLE sessao          ENABLE ROW LEVEL SECURITY;
ALTER TABLE tentativa_login ENABLE ROW LEVEL SECURITY;
ALTER TABLE auditoria       ENABLE ROW LEVEL SECURITY;
```

## Decisões de modelagem

| Decisão | Por quê |
| --- | --- |
| A lista e o resumo do mês usam a **data** do lançamento. A apuração usa a **competência** | A data mostra o que entrou e saiu do caixa naquele mês, que é o que os donos querem ver no dia a dia. A competência diz a que mês o dinheiro pertence, que é o que importa para conferir os pagamentos do parceiro (RN-13). |
| Competência guardada como o dia 1 do mês (`2026-12-01`) | Um `CHECK` garante isso. É mais simples de comparar e ordenar do que guardar o mês como texto. |
| `ON DELETE RESTRICT` na categoria do lançamento | O próprio banco impede excluir uma categoria que tem lançamentos (RN-05), mesmo que o código esqueça de conferir. |
| `valor > 0` no lançamento | O sinal vem da natureza da categoria (RN-04). O banco recusa valores zero ou negativos. |
| E-mail e nome de categoria únicos com `lower()` | "Ana@x.com" e "ana@x.com" contam como o mesmo e-mail; "Diesel" e "diesel" contam como a mesma categoria. |
| A sessão guarda o hash do token, não o token | Se o banco vazar, ninguém consegue usar as sessões guardadas nele. |
| `bigint` com `GENERATED ALWAYS AS IDENTITY` nas chaves | É o jeito atual recomendado pelo PostgreSQL para ids automáticos. |
| RLS ligado e sem políticas | Bloqueia a API automática do Supabase. O backend acessa com um usuário próprio, que não passa por essa API. |

## Regras garantidas pelo banco e pelo código

| Regra | Banco | Código |
| --- | --- | --- |
| RN-01 dinheiro exato | `numeric(12,2)` | `Decimal` |
| RN-04 natureza pela categoria | Não existe coluna de natureza no lançamento | — |
| RN-05 categoria em uso | `ON DELETE RESTRICT` | Mensagem amigável (erro 409) |
| RN-16 auditoria imutável | `REVOKE UPDATE, DELETE` | Registro na mesma transação |
| RNF-04 bloqueio de login | Tabela `tentativa_login` | Contagem das tentativas dos últimos 15 minutos |

A regra é: **o que pode ser garantido pelo banco, é garantido pelo banco**. O código também confere, para mostrar uma mensagem clara ao usuário, mas o banco é a última linha de defesa.

## Dados sensíveis

| Dado | Onde | Proteção |
| --- | --- | --- |
| Senha | `usuario.senha_hash` | Só o hash Argon2 é guardado |
| Sessão | `sessao.id` | Só o hash do token é guardado |
| E-mail | `usuario.email`, `tentativa_login.email` | Acesso só pelo backend |
| CPF e salário (fatia 7) | `funcionario`, `salario` | Só para usuários logados, nunca em logs (RNF-07) |

## Backup

- **Como:** um robô do GitHub Actions roda `pg_dump` todo dia de madrugada, criptografa o arquivo e o guarda como artefato privado por 30 dias (RNF-09).
- **Teste:** a cada 3 meses, restaurar o backup mais recente num banco local e conferir se os dados batem (RNF-10).
- **Segredos:** a senha do banco e a chave de criptografia ficam nos *secrets* do GitHub, nunca no código.
