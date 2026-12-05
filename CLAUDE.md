# CLAUDE.md

Guia para a IA que trabalha neste repositório. Leia antes de qualquer tarefa.

## O projeto

Sistema web (computador e celular) para controlar ganhos, gastos, cargas e funcionários de uma draga de areia. Até três usuários, todos com as mesmas permissões. Detalhes em `docs/01-project-brief.md` e `docs/03-prd.md`.

## Onde está cada coisa

| Preciso de... | Leia |
| --- | --- |
| O que o sistema faz (histórias US-xx) | `docs/03-prd.md` |
| Regras de negócio (RN-xx) e requisitos não funcionais (RNF-xx) | `docs/04-requisitos.md` |
| Como as telas devem ser | `docs/05-ux/` |
| Arquitetura, contrato da API, segurança | `docs/06-arquitetura.md` |
| Por que uma decisão foi tomada | `docs/adr/` |
| Tabelas, tipos e restrições do banco | `docs/07-dados.md` |
| Tarefas e definição de pronto | `docs/08-planejamento.md` |
| Padrões de branch, commit, PR e código | `CONTRIBUTING.md` |

Leia só os documentos que a tarefa precisa.

## Stack

Backend Python + FastAPI, SQLAlchemy, Alembic, Pydantic, `uv`, `ruff`, `pytest`. Frontend React + TypeScript (Vite), ESLint, Prettier, Vitest. PostgreSQL. Produção: Netlify (frontend), Render (backend), Supabase (banco).

## Comandos

Backend (rodar dentro de `backend/`):

| Para... | Comando |
| --- | --- |
| Instalar as dependências | `uv sync` |
| Rodar a API (recarrega ao salvar) | `uv run uvicorn app.main:app --reload` |
| Rodar os testes | `uv run pytest` |
| Verificar o lint | `uv run ruff check .` |
| Formatar o código | `uv run ruff format .` |
| Adicionar uma dependência | `uv add <pacote>` (só de desenvolvimento: `uv add --dev <pacote>`) |

Com a API rodando, a documentação interativa fica em `http://localhost:8000/docs`.

> Frontend e Docker: preencher nas tarefas 0.4 e 0.6.

## Regras que nunca podem ser quebradas

- Dinheiro é `Decimal` no Python, `numeric(12,2)` no banco e texto com duas casas na API. Nunca `float` (ADR 0008).
- Regras de negócio ficam na camada de serviços. Rotas não acessam o banco direto.
- O que o banco pode garantir (restrições, chaves), o banco garante (`docs/07-dados.md`).
- Toda alteração em lançamentos e cadastros gera auditoria na mesma transação (RN-16).
- Nenhum segredo no código. Variáveis novas entram no `.env.example`, sem valor.
- Nunca usar a API automática do Supabase. Todo acesso ao banco passa pelo backend.
- Nunca fazer push na `main`. Trabalhar numa branch e abrir Pull Request.
- Interface em português, datas dd/mm/aaaa, valores em R$, funcionando no celular.

## Como trabalhar comigo

Sou o responsável pelo projeto e estou aprendendo arquitetura e construção de software. Eu decido e reviso; você implementa. Preciso entender tudo o que entra no código.

1. **Plano antes de código.** Para qualquer tarefa, apresente primeiro um plano curto (arquivos, abordagem, regras envolvidas) e espere meu OK.
2. **Uma tarefa por vez**, ligada a uma issue. Mudanças pequenas, fáceis de revisar.
3. **Conceito novo, explicação antes.** Quando a tarefa usar algo que ainda não apareceu no projeto (migração, hash de senha, CSRF...), explique em linguagem simples antes de implementar. Se o termo não estiver em `docs/glossario.md`, adicione.
4. **Alternativas nas decisões.** Se houver mais de um caminho razoável, mostre as opções com prós e contras e diga qual recomenda. Decisões importantes viram uma ADR nova.
5. **Testes junto com o código**, citando a regra testada (`RN-05`).
6. **Walkthrough no final.** Depois de implementar, me guie pelo caminho que os dados percorrem (rota → serviço → repositório → banco), apontando os trechos que importam.
7. **Resumo para o PR**, no modelo de `.github/pull_request_template.md`.
8. **Na dúvida sobre o negócio, pergunte.** Não invente regra.
