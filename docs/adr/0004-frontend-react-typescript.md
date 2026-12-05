# ADR 0004 — Frontend em React com TypeScript, responsivo

**Status:** Aceita · **Data:** 05/12/2026

## Contexto

O sistema precisa funcionar no computador e no celular, pelo navegador (RNF-14, RNF-18). O desenvolvedor não pretende escrever o frontend à mão: ele será feito com IA, com revisão.

## Decisão

Uma aplicação React com TypeScript, criada com Vite, com layout responsivo. Um único código atende computador e celular.

## Alternativas consideradas

- **App nativo para celular:** exigiria publicar em lojas e manter um segundo código. Fora do escopo.
- **Páginas geradas no servidor (templates do próprio backend):** mais simples, mas com menos interatividade e menos usado no mercado para este tipo de aplicação.
- **Vue ou Svelte:** boas opções, porém com menos material e vagas no mercado do que React.

## Consequências

- TypeScript pega erros de tipo antes de rodar, o que ajuda a revisar código escrito pela IA.
- O frontend é só arquivos estáticos, servidos pelo Netlify (ADR 0007).
- No futuro, dá para transformar o site num "app instalável" (PWA) sem reescrever nada.
