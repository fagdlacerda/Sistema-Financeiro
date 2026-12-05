# ADR 0006 — Lançamentos podem ser corrigidos, com auditoria

**Status:** Aceita · **Data:** 05/12/2026

## Contexto

Em sistemas financeiros, uma prática comum é nunca alterar um lançamento: a correção é feita por um estorno, um novo lançamento que anula o anterior. Para os donos da draga, isso torna o uso mais complicado do que o Excel, o que ameaça a adoção (risco 2 do Brief).

## Decisão

Lançamentos podem ser corrigidos e excluídos diretamente. Toda correção e toda exclusão geram um registro na auditoria com os dados antes e depois (RN-02, RN-03, RN-16).

## Alternativas consideradas

- **Estorno:** histórico completo dentro da própria tabela de lançamentos, mas mais difícil de usar e de entender nos relatórios.
- **Correção sem auditoria:** o mais simples, mas perde a prova do que mudou numa contestação.

## Consequências

- Uso simples, parecido com uma planilha.
- A confiança nos dados depende da auditoria, que precisa ser imutável e estar na mesma transação da alteração.
- Relatórios mostram sempre o valor atual, sem lançamentos de anulação.
