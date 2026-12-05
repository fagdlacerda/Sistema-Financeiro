# Arquitetura — Sistema da Draga

> Fase 6 do roadmap · Rascunho de 05/12/2026
> Base: `03-prd.md`, `04-requisitos.md` e `05-ux/`. As decisões estão detalhadas uma a uma em `adr/`.

## Visão geral

O sistema é um **monolito modular**: um único backend, dividido em módulos por assunto (lançamentos, cargas, funcionários...), servindo uma aplicação web que funciona no computador e no celular. A futura análise de vídeo será um serviço separado, que conversa com o backend pela mesma API.

```mermaid
flowchart LR
  subgraph Usuario["Donos da draga"]
    PC["Navegador no computador"]
    CEL["Navegador no celular"]
  end

  subgraph Netlify["Netlify"]
    FRONT["Frontend<br/>React + TypeScript<br/>(arquivos estáticos, HTTPS)"]
  end

  subgraph Render["Render"]
    API["Backend<br/>Python + FastAPI"]
  end

  subgraph Supabase["Supabase"]
    DB[("PostgreSQL")]
  end

  subgraph GitHub["GitHub Actions"]
    BACKUP["Backup diário<br/>criptografado"]
  end

  subgraph Futuro["Futuro (v2)"]
    VIDEO["Serviço de vídeo<br/>visão computacional"]
    DVR["Gravador Intelbras<br/>na draga"]
  end

  PC --> FRONT
  CEL --> FRONT
  FRONT -->|"repassa /api"| API
  API --> DB
  BACKUP -.->|"pg_dump"| DB
  DVR -.-> VIDEO
  VIDEO -.->|"cria cargas pendentes<br/>pela API"| API
```

| Peça | Responsabilidade |
| --- | --- |
| Frontend (Netlify) | As telas. Não guarda regra de negócio: mostra dados e envia pedidos à API. É responsivo (RNF-18). O Netlify serve tudo com HTTPS (RNF-01) e repassa as chamadas a `/api` para o backend, então para o navegador frontend e API ficam no mesmo endereço. |
| Backend (Render) | Todas as regras de negócio (RN-01 a RN-16), autenticação e auditoria. É a única peça que acessa o banco. |
| PostgreSQL (Supabase) | Guarda os dados. Só o backend acessa, com um usuário de banco próprio. A API automática do Supabase fica bloqueada. |
| Backup (GitHub Actions) | Cópia diária do banco, criptografada e guardada fora do Supabase (RNF-09). |
| Serviço de vídeo (v2) | Lê os vídeos do gravador, detecta caminhões e cria cargas pendentes pela API, como se fosse mais um usuário. |

## Camadas do backend

Cada requisição atravessa as mesmas camadas, sempre na mesma ordem:

```
Requisição HTTP
   ↓
Rotas (API)        recebe o pedido, valida o formato dos dados, devolve a resposta
   ↓
Serviços           aplica as regras de negócio e registra a auditoria
   ↓
Repositórios       lê e grava no banco (SQLAlchemy)
   ↓
PostgreSQL
```

- **Rotas** não sabem regra de negócio. **Serviços** não sabem nada de HTTP. **Repositórios** não sabem regra de negócio.
- Isso permite testar as regras (serviços) sem subir servidor nem navegador (RNF-16).
- Estrutura de pastas por módulo:

```
backend/app/
  core/            configuração, banco, segurança, auditoria
  modulos/
    auth/          rotas.py  servico.py  repositorio.py  modelos.py  schemas.py
    categorias/    ...
    lancamentos/   ...
    cargas/        (fatia 5)
    ...
  main.py
```

## Contrato da API — fatias 1 e 2

Convenções que valem para toda a API:

- Tudo em JSON, sob `/api`.
- **Dinheiro trafega como texto com duas casas** (`"1234.56"`), nunca como número. Números em JSON viram ponto flutuante no navegador, e ponto flutuante erra centavos (RN-01).
- Datas no formato ISO: `"2026-12-05"`. Mês como `"2026-12"`.
- Erros sempre no mesmo formato:

```json
{ "erro": { "codigo": "CATEGORIA_EM_USO", "mensagem": "Categoria com lançamentos não pode ser excluída.", "campos": {} } }
```

| Método | Rota | O que faz | Regras |
| --- | --- | --- | --- |
| POST | `/api/auth/login` | Entra com e-mail e senha e cria a sessão | RNF-02, RNF-04 |
| POST | `/api/auth/logout` | Encerra a sessão | — |
| GET | `/api/auth/eu` | Devolve o usuário logado | — |
| GET | `/api/categorias` | Lista categorias (`?ativas=true`) | — |
| POST | `/api/categorias` | Cria categoria | — |
| PATCH | `/api/categorias/{id}` | Renomeia, ativa ou desativa | RN-16 |
| DELETE | `/api/categorias/{id}` | Exclui. Devolve `409` se tiver lançamentos | RN-05 |
| GET | `/api/lancamentos?mes=2026-12` | Lista os lançamentos do mês (`&categoria_id=` opcional) | — |
| GET | `/api/lancamentos/resumo?mes=2026-12` | Receitas, despesas e resultado do mês | RN-04 |
| POST | `/api/lancamentos` | Cria lançamento | RN-01 |
| GET | `/api/lancamentos/{id}` | Detalhe de um lançamento | — |
| PUT | `/api/lancamentos/{id}` | Corrige um lançamento | RN-02, RN-16 |
| DELETE | `/api/lancamentos/{id}` | Exclui um lançamento | RN-03, RN-16 |

Códigos de resposta usados: `200` ok, `201` criado, `204` excluído, `401` não logado, `404` não existe, `409` conflito com uma regra de negócio, `422` dados inválidos, `429` tentativas demais de login.

Exemplo de criação de lançamento:

```http
POST /api/lancamentos
{ "data": "2026-12-05", "competencia": "2026-12", "categoria_id": 3, "valor": "350.00", "descricao": "Diesel da draga" }

201 Created
{ "id": 42, "data": "2026-12-05", "competencia": "2026-12", "categoria": { "id": 3, "nome": "Combustível", "natureza": "despesa" },
  "valor": "350.00", "descricao": "Diesel da draga", "criado_por": "Ana", "criado_em": "2026-12-05T14:32:00-03:00" }
```

O contrato das fatias seguintes é escrito no começo de cada fatia.

## Autenticação e autorização

- Login com e-mail e senha. Senha guardada com **Argon2**, um hash feito para senhas (RNF-02).
- A sessão fica num **cookie** `HttpOnly`, `Secure` e `SameSite=Lax`. O JavaScript da página não consegue ler esse cookie, o que protege contra roubo de sessão por XSS.
- As sessões ficam numa tabela do banco, o que permite expirar após 8 horas sem uso (RNF-03) e encerrar a sessão no logout.
- Após 5 tentativas erradas, o e-mail fica bloqueado por 15 minutos (RNF-04).
- Autorização: todo usuário logado pode tudo (só existe um tipo de usuário). Toda rota fora de `/api/auth/login` exige sessão válida.

## Auditoria

- Feita na camada de **serviços**, na mesma transação da alteração. Se a alteração falhar, a auditoria também é desfeita, e vice-versa.
- Cada registro guarda: tabela, id do registro, ação (criar, alterar, excluir), dados antes e depois (`jsonb`), usuário e data e hora.
- A tabela de auditoria só recebe inserções: o usuário do banco usado pelo backend não tem permissão de alterar nem apagar nela (RN-16).

## Onde vai rodar

Tudo em planos gratuitos: **Netlify** para o frontend, **Render** para o backend e **Supabase** para o banco. Ver `adr/0007-hospedagem.md`.

- **Deploy:** cada push na branch principal publica o frontend no Netlify e o backend no Render automaticamente. As migrações do banco rodam antes de o backend novo subir.
- **Backup:** um robô do GitHub Actions roda `pg_dump` todo dia, criptografa o arquivo e o guarda por 30 dias (RNF-09). A restauração é testada a cada 3 meses (RNF-10).
- **Ambientes:** local (na máquina do desenvolvedor, com Docker rodando o PostgreSQL e o backend) e produção. Um ambiente de testes separado fica para quando for necessário.
- **Limitações dos planos grátis:** o backend "dorme" após 15 minutos sem uso, e a primeira abertura depois disso pode levar cerca de um minuto. O banco pausa após uma semana com pouca atividade. As duas coisas estão registradas na ADR 0007, com a saída para cada uma.

## Ameaças e como mitigar

| Ameaça | Mitigação |
| --- | --- |
| Adivinhar senha por tentativa e erro | Bloqueio após 5 tentativas (RNF-04) e senhas com hash Argon2 |
| Injeção de SQL | Todo acesso ao banco pelo ORM, com parâmetros; nunca montar SQL juntando textos |
| XSS (código malicioso injetado na página) | O React escapa o conteúdo por padrão; proibido usar HTML cru; cabeçalho Content-Security-Policy |
| CSRF (outro site agindo em nome do usuário logado) | Cookie `SameSite=Lax` e token anti-CSRF nas requisições que alteram dados |
| Roubo de sessão | Cookie `HttpOnly` e `Secure`, só HTTPS, expiração por inatividade |
| Vazamento de segredos | Segredos em `.env` fora do Git e verificação automática no CI (RNF-05) |
| Banco acessado de fora | O Supabase cria uma API automática para as tabelas. Ela fica bloqueada: RLS (Row Level Security) ligado em todas as tabelas, sem nenhuma política, e as chaves públicas do Supabase nunca são usadas. Só o backend acessa, com senha forte e conexão criptografada |
| Vazamento de backup | Backup criptografado antes de ser guardado |
| Gravador da draga invadido (v2) | Trocar a senha de fábrica e não expor o gravador direto na internet |

## Decisões registradas (ADRs)

| ADR | Decisão | Status |
| --- | --- | --- |
| [0001](adr/0001-monolito-modular.md) | Monolito modular, não microsserviços | Aceita |
| [0002](adr/0002-backend-python-fastapi.md) | Backend em Python com FastAPI | Aceita |
| [0003](adr/0003-banco-postgresql.md) | Banco PostgreSQL | Aceita |
| [0004](adr/0004-frontend-react-typescript.md) | Frontend em React com TypeScript, responsivo | Aceita |
| [0005](adr/0005-sessao-em-cookie.md) | Sessão em cookie HttpOnly guardada no banco | Aceita |
| [0006](adr/0006-correcao-com-auditoria.md) | Lançamentos podem ser corrigidos, com auditoria | Aceita |
| [0007](adr/0007-hospedagem.md) | Planos gratuitos: Netlify, Render e Supabase | Aceita |
| [0008](adr/0008-dinheiro-como-decimal.md) | Dinheiro como decimal no banco e texto na API | Aceita |
