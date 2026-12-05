# Como contribuir

Padrões de trabalho do projeto. Valem para pessoas e para a IA.

## Fluxo de trabalho (GitHub Flow)

1. Toda mudança começa numa **issue** do quadro, com critérios de aceitação.
2. Crie uma **branch** a partir da `main` atualizada.
3. Faça **commits** pequenos.
4. Abra um **Pull Request** ligado à issue.
5. O CI precisa ficar verde. Revise o PR com a [definição de pronto](docs/08-planejamento.md#definição-de-pronto).
6. Faça o **merge** e apague a branch. A issue fecha sozinha.

A `main` é protegida: ninguém faz push direto nela (RNF-17). Tudo o que entra na `main` vai para produção.

> Por que GitHub Flow e não Git Flow? Git Flow tem várias branches de longa duração (`develop`, `release`, `hotfix`), feitas para times grandes com versões agendadas. Com deploy contínuo e um desenvolvedor, uma `main` sempre pronta e branches curtas são suficientes.

## Branches

Formato: `tipo/numero-da-issue-descricao-curta`

```
feat/12-rotas-de-login
fix/31-arredondamento-no-resumo
docs/8-contrato-da-api
```

## Commits (Conventional Commits)

Formato: `tipo: descrição no imperativo, em português`. Referencie a issue quando fizer sentido.

| Tipo | Quando usar | Exemplo |
| --- | --- | --- |
| `feat` | Funcionalidade nova | `feat: bloqueia login após 5 tentativas (#14)` |
| `fix` | Correção de bug | `fix: corrige soma do resumo com centavos (#31)` |
| `test` | Só testes | `test: cobre RN-05 na exclusão de categoria` |
| `docs` | Só documentação | `docs: adiciona rotas de categorias ao contrato` |
| `refactor` | Muda o código sem mudar o comportamento | `refactor: extrai validação de competência` |
| `chore` | Configuração, dependências, ferramentas | `chore: configura ruff no CI` |

## Pull Requests

- Um PR resolve uma issue. Se crescer demais, divida.
- O título segue o padrão dos commits.
- A descrição segue o modelo em `.github/pull_request_template.md`.
- Cite as regras atendidas (`RN-05`, `RNF-04`) para ligar o código ao requisito.

## Estrutura de pastas

```
draga/
├── backend/
│   ├── app/
│   │   ├── core/            configuração, banco, segurança, auditoria
│   │   ├── modulos/         um módulo por assunto (auth, categorias, lancamentos...)
│   │   │   └── <modulo>/    rotas.py  servico.py  repositorio.py  modelos.py  schemas.py
│   │   └── main.py
│   ├── migracoes/           migrações do Alembic
│   ├── testes/
│   ├── pyproject.toml
│   └── Dockerfile
├── frontend/
│   ├── src/
│   └── package.json
├── docs/                    documentação do projeto
├── .github/                 CI, modelos de issue e de PR
├── docker-compose.yml
├── .env.example
├── CLAUDE.md
├── CONTRIBUTING.md
└── README.md
```

## Padrões de código

### Nomes

- Termos do negócio em **português, sem acento**: `lancamento`, `categoria`, `valor_cobrado`. São os mesmos nomes das tabelas do banco.
- Termos técnicos consagrados podem ficar em inglês: `router`, `schema`, `token`.

### Backend (Python)

- Python 3.12 ou mais novo. Dependências gerenciadas com `uv`.
- Formatação e lint com `ruff`. Testes com `pytest`.
- Dinheiro sempre com `Decimal`, nunca `float` (ADR 0008).
- Regras de negócio ficam nos serviços. Rotas não acessam o banco direto (ver `docs/06-arquitetura.md`).
- Toda regra de negócio (RN) tem pelo menos um teste (RNF-16).

### Frontend (TypeScript)

- Node na versão LTS. Lint com ESLint, formatação com Prettier, testes com Vitest.
- Nada de cálculo de dinheiro no frontend: só formatação para exibir (ADR 0008).
- Proibido inserir HTML cru vindo de dados (proteção contra XSS).
- Toda tela é testada no modo celular do navegador (RNF-18).

## Segredos

- Senhas, chaves e dados de conexão ficam no `.env`, que nunca vai para o Git.
- O `.env.example` lista todas as variáveis, sem os valores reais.
- O CI verifica se algum segredo escapou para o código (RNF-05).
