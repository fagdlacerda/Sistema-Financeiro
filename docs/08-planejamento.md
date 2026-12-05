# Planejamento — Sistema da Draga

> Fase 8 do roadmap · Rascunho de 05/12/2026
> Base: `03-prd.md`, `04-requisitos.md`, `06-arquitetura.md` e `07-dados.md`.

## Ordem das fatias

Cada fatia entrega algo que funciona de ponta a ponta (banco, API e tela). Só as fatias 0, 1 e 2 estão detalhadas em tarefas. As outras são detalhadas quando chegar a vez delas, com o que se aprendeu até lá.

| Fatia | Entrega | Histórias | Depende de |
| --- | --- | --- | --- |
| 0. Esqueleto | Repositório, ambiente local, CI e um "olá" publicado na internet | — | — |
| 1. Login | Entrar e sair do sistema com segurança | US-01 | 0 |
| 2. Lançamentos | Categorias e lançamentos, com o resumo do mês | US-02, US-03, US-04 | 1 |
| 3. Auditoria | Registro de toda alteração, com o antes e o depois | US-12 | 2 |
| 4. Preços | Tipos de caminhão, materiais e preços com vigência | US-05 | 3 |
| 5. Cargas | Registrar e confirmar cargas | US-06, US-07 | 4 |
| 6. Apuração | Parceiro, parceria e o fechamento do mês | US-08, US-09 | 5 |
| 7. Funcionários | Cadastro, salários e pagamentos | US-10 | 3 |
| 8. Painel | Gráficos e comparações | US-11 | 6, 7 |

### Por que o login veio para antes dos lançamentos

Na primeira versão do plano, os lançamentos vinham antes do login. Ao detalhar as tarefas, apareceram dois problemas:

- Todo lançamento guarda **quem lançou**, e sem login não existe "quem".
- O deploy é automático: tudo o que entra na branch principal vai para a internet. Lançamentos sem login ficariam abertos para qualquer pessoa.

Com o login primeiro, nenhum dado vai para a internet sem proteção. Esse tipo de dependência só aparece quando se quebra o trabalho em tarefas concretas, e é para isso que esta fase existe.

### Quando os donos começam a usar

Os donos podem experimentar a partir da fatia 2, mas o **uso real** começa depois da fatia 3. Antes disso, correções e exclusões ainda não ficam registradas na auditoria (RN-16).

## Definição de pronto

Uma tarefa só vai para "Feito" quando cumpre todos estes itens:

- [ ] Entrou por Pull Request revisado (RNF-17).
- [ ] As regras de negócio envolvidas têm testes automatizados, e o CI está verde (RNF-16).
- [ ] Se tem tela, foi testada no computador e no modo celular do navegador (RNF-18).
- [ ] Nenhum segredo foi parar no código (RNF-05).
- [ ] A documentação mudou junto, se precisou: contrato da API, modelo de dados, glossário.
- [ ] Consigo explicar o que o código faz e por quê (walkthrough).

## Quadro de tarefas

Um quadro no GitHub Projects, ligado ao repositório.

| Coluna | O que entra |
| --- | --- |
| Backlog | Tarefas das fatias futuras, ainda sem detalhe |
| A fazer | Tarefas da fatia atual, prontas para começar |
| Fazendo | No máximo uma tarefa por vez |
| Em revisão | Pull Request aberto, esperando revisão |
| Feito | Cumpriu a definição de pronto |

- **Milestones:** uma por fatia (`Fatia 0 — Esqueleto`, `Fatia 1 — Login`...).
- **Etiquetas:** `backend`, `frontend`, `banco`, `infra`, `seguranca`, `docs`.
- **Tamanho:** P (até 2 horas), M (meio dia), G (um dia ou mais). Uma tarefa G deve ser quebrada em menores, se der.

## Modelo de issue

```markdown
## Contexto
Qual história (US-xx) e quais regras (RN-xx, RNF-xx) esta tarefa atende.

## O que fazer
Descrição curta.

## Critérios de aceitação
- [ ] ...
- [ ] ...

## Fora do escopo
O que fica para outra tarefa.
```

## Tarefas — Fatia 0: Esqueleto

O objetivo é ter o caminho completo funcionando (código → testes → internet) antes de existir qualquer funcionalidade. Isso se chama *walking skeleton*: um esqueleto que já anda.

| # | Tarefa | Etiquetas | Tam. |
| --- | --- | --- | --- |
| 0.1 | Criar o repositório com README, `.gitignore`, licença e a pasta `docs/` com estes documentos | `docs` | P |
| 0.2 | Escrever o `CLAUDE.md` | `docs` | P |
| 0.3 | Criar o backend FastAPI com a rota `GET /api/saude` e um teste | `backend` | P |
| 0.4 | Subir PostgreSQL e backend localmente com Docker Compose | `infra`, `banco` | M |
| 0.5 | Configurar o Alembic, com o backend conectando no banco | `banco` | M |
| 0.6 | Criar o frontend React + TypeScript (Vite) com uma tela que chama `/api/saude` | `frontend` | P |
| 0.7 | Configurar o CI no GitHub Actions: lint, testes do backend, build do frontend e verificação de segredos | `infra`, `seguranca` | M |
| 0.8 | Publicar o esqueleto: banco no Supabase, backend no Render, frontend no Netlify repassando `/api` | `infra` | G |

**Critérios de aceitação da fatia 0**

- [ ] `docker compose up` sobe tudo na máquina local.
- [ ] O endereço público no Netlify mostra a tela, e ela recebe a resposta de `/api/saude` vinda do Render.
- [ ] Um Pull Request com teste quebrado fica vermelho no CI.
- [ ] A API automática do Supabase está bloqueada.

## Tarefas — Fatia 1: Login

| # | Tarefa | Regras | Etiquetas | Tam. |
| --- | --- | --- | --- | --- |
| 1.1 | Migração das tabelas `usuario`, `sessao` e `tentativa_login`, com RLS | — | `banco` | P |
| 1.2 | Comando para criar usuário pelo terminal (não há tela de cadastro na v1: são até três pessoas) | RN-15 | `backend` | P |
| 1.3 | Serviço de autenticação: hash Argon2, criar, validar, renovar e encerrar sessão | RNF-02, RNF-03 | `backend`, `seguranca` | M |
| 1.4 | Bloqueio após 5 tentativas erradas por 15 minutos | RNF-04 | `backend`, `seguranca` | M |
| 1.5 | Rotas `/api/auth/login`, `/logout` e `/eu`, proteção de todas as outras rotas e token anti-CSRF | RNF-06 | `backend`, `seguranca` | M |
| 1.6 | Tela de login, no computador e no celular, e redirecionamento para o login quando a sessão expira | RNF-18 | `frontend` | M |
| 1.7 | Backup diário pelo GitHub Actions e primeiro teste de restauração | RNF-09, RNF-10 | `infra` | M |

**Critérios de aceitação da fatia 1**

- [ ] Só quem tem usuário consegue entrar.
- [ ] Sem login, qualquer rota da API responde `401`.
- [ ] Após 8 horas sem uso, a sessão expira.
- [ ] A 6ª tentativa errada seguida responde `429`.
- [ ] O banco tem a senha só em forma de hash, e a sessão só em forma de hash do token.
- [ ] O backup da noite anterior existe e foi restaurado com sucesso pelo menos uma vez.

## Tarefas — Fatia 2: Lançamentos

| # | Tarefa | Regras | Etiquetas | Tam. |
| --- | --- | --- | --- | --- |
| 2.1 | Migração das tabelas `categoria` e `lancamento`, com as categorias iniciais | RN-01, RN-05 | `banco` | P |
| 2.2 | Serviço e rotas de categorias: listar, criar, renomear, desativar e excluir | RN-05 | `backend` | M |
| 2.3 | Serviço e rotas de lançamentos: listar por mês, criar, corrigir e excluir | RN-01, RN-02, RN-03, RN-04 | `backend` | M |
| 2.4 | Rota do resumo do mês: receitas, despesas e resultado | RN-04 | `backend` | P |
| 2.5 | Tela de lançamentos: lista do mês, resumo e troca de mês, no computador e no celular | RNF-15, RNF-18 | `frontend` | G |
| 2.6 | Formulário de novo lançamento, edição e exclusão | RNF-13 | `frontend` | M |
| 2.7 | Tela de categorias | RN-05 | `frontend` | M |
| 2.8 | Mostrar as telas para um dos donos e anotar o que ele pedir | — | `docs` | P |

**Critérios de aceitação da fatia 2**

- [ ] Um dono consegue lançar um gasto em menos de 1 minuto, no computador e no celular.
- [ ] O resumo do mês bate com a soma feita à mão.
- [ ] Excluir uma categoria com lançamentos é recusado com uma mensagem clara.
- [ ] Nenhum valor perde centavos em nenhum ponto do caminho (tela, API, banco).
