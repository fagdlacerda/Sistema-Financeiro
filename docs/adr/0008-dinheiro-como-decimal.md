# ADR 0008 — Dinheiro como decimal no banco e texto na API

**Status:** Aceita · **Data:** 05/12/2026

## Contexto

Ponto flutuante não representa centavos com exatidão: `0.1 + 0.2` dá `0.30000000000000004`. Em valores somados ao longo de meses, isso gera diferenças que não fecham (RN-01).

## Decisão

- No banco: `NUMERIC(12,2)`.
- No backend: o tipo `Decimal` do Python, nunca `float`.
- Na API: o valor viaja como texto com duas casas (`"1234.56"`), porque números em JSON viram ponto flutuante no navegador.
- No frontend: só formatação para exibir (`R$ 1.234,56`). Somas e cálculos ficam no backend.

## Alternativas consideradas

- **Guardar em centavos como inteiro:** também exato e muito usado. Mas exige converter em todo lugar e é mais fácil de errar na hora de exibir.
- **Número comum no JSON:** funciona na maioria dos casos, mas abre espaço para erros de arredondamento no navegador.

## Consequências

- Nenhum erro de centavo em somas e relatórios.
- O frontend precisa converter texto em número só para exibir, nunca para calcular.
