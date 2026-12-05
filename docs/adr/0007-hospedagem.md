# ADR 0007 — Hospedagem em planos gratuitos: Netlify, Render e Supabase

**Status:** Aceita · **Data:** 05/12/2026

## Contexto

O sistema precisa estar acessível pela internet, com HTTPS, backup diário e o menor custo mensal possível (restrição de custo do `04-requisitos.md`). O desenvolvedor já usa Netlify e Supabase em outro projeto. O volume é pequeno: até três usuários e poucas centenas de registros por mês.

## Decisão

| Peça | Onde roda | Plano |
| --- | --- | --- |
| Frontend (React) | Netlify | Grátis |
| Backend (FastAPI) | Render | Grátis |
| Banco (PostgreSQL) | Supabase | Grátis |
| Backup diário | GitHub Actions | Grátis |

- O Netlify repassa as chamadas a `/api` para o backend no Render. Para o navegador, frontend e API ficam no mesmo endereço, o que mantém os cookies de sessão simples e seguros (ADR 0005).
- O backend conecta direto no PostgreSQL do Supabase, com um usuário próprio de banco. A API automática do Supabase não é usada (ver "Ameaças" em `06-arquitetura.md`).
- Um robô do GitHub Actions faz o backup diário do banco, porque o plano grátis do Supabase não inclui backup automático.

## Alternativas consideradas

- **VPS com Docker Compose:** controle total e sem limitações de plano grátis, mas com custo mensal e todo o trabalho de manter o servidor.
- **Planos pagos (Supabase Pro, Render pago):** sem pausa, sem "dormir" e com backup incluso, mas com custo mensal desde o primeiro dia.

## Consequências

- Custo zero para começar.
- **O backend "dorme"** após 15 minutos sem uso, e a primeira requisição depois disso pode levar cerca de um minuto. Isso fere o RNF-11 na primeira abertura do dia. Se incomodar os usuários, a saída é passar só o backend para um plano pago.
- **O banco pausa** se ficar uma semana com pouca atividade. Com uso semanal, isso não deve acontecer, e o Supabase avisa por e-mail antes.
- O backup depende de um processo nosso, que precisa ser testado (RNF-10).
- O Docker continua sendo usado no ambiente local de desenvolvimento.
- Revisar esta decisão se o sistema crescer ou se os limites dos planos grátis mudarem.
