# Sistema da Draga

Sistema web para controlar os ganhos, gastos, cargas e funcionários de uma draga de extração de areia. Funciona no navegador do computador e do celular. Numa segunda etapa, vai analisar os vídeos das câmeras para registrar automaticamente os caminhões que saem carregados.

> Projeto em desenvolvimento. Acompanhe o andamento no quadro de tarefas do repositório.

## Por que este projeto existe

Os donos da draga controlavam tudo numa planilha e passavam horas revendo câmeras para registrar cada carga vendida. Este sistema organiza o controle financeiro com um histórico confiável e prepara o terreno para automatizar a conferência das câmeras. Os detalhes estão no [Project Brief](docs/01-project-brief.md).

## Stack

| Peça | Tecnologia | Onde roda |
| --- | --- | --- |
| Frontend | React + TypeScript (Vite) | Netlify |
| Backend | Python + FastAPI | Render |
| Banco | PostgreSQL | Supabase |
| CI e backup | GitHub Actions | GitHub |

As decisões e as alternativas consideradas estão registradas em [`docs/adr/`](docs/adr/).

## Documentação

| Documento | Conteúdo |
| --- | --- |
| [01 — Project Brief](docs/01-project-brief.md) | O problema e a proposta, em uma página |
| [02 — Discovery](docs/02-discovery.md) | O que se descobriu sobre o problema |
| [03 — PRD](docs/03-prd.md) | O que o produto faz, histórias de usuário |
| [04 — Requisitos](docs/04-requisitos.md) | Regras de negócio e requisitos não funcionais |
| [05 — UX](docs/05-ux/) | Wireframes por fatia |
| [06 — Arquitetura](docs/06-arquitetura.md) | Visão geral, contrato da API, segurança |
| [07 — Dados](docs/07-dados.md) | Modelo de dados e script do banco |
| [08 — Planejamento](docs/08-planejamento.md) | Fatias, tarefas e definição de pronto |
| [Glossário](docs/glossario.md) | Termos técnicos em linguagem simples |

## Como rodar localmente

> Esta seção é preenchida durante a fatia 0.

```bash
cp .env.example .env      # e preencha os valores
docker compose up
```

## Como contribuir

Leia o [CONTRIBUTING.md](CONTRIBUTING.md): padrões de branch, commit, Pull Request e código.

## Licença

[MIT](LICENSE)
