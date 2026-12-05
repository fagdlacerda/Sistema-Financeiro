# ADR 0003 — Banco PostgreSQL

**Status:** Aceita · **Data:** 04/12/2026

## Contexto

O sistema guarda dados financeiros, que exigem consistência forte. Algumas regras são de integridade: períodos de preço e de salário que não podem se sobrepor (RN-06, RN-14), parceria única ativa (RN-12).

## Decisão

PostgreSQL. Em produção, hospedado no Supabase (ADR 0007). No desenvolvimento local, rodando num contêiner Docker.

## Alternativas consideradas

- **SQLite:** um arquivo só, zero configuração. Ótimo para começar, mas não tem a restrição `EXCLUDE`, que impede períodos sobrepostos direto no banco.
- **MySQL:** também relacional e popular, mas sem a restrição `EXCLUDE` e com tipos menos ricos (`jsonb`, intervalos de datas).
- **Banco NoSQL (MongoDB):** não combina com dados relacionais e financeiros, que pedem transações e chaves estrangeiras.

## Consequências

- Regras de sobreposição garantidas pelo próprio banco, não só pelo código.
- `jsonb` para a auditoria e `NUMERIC` para dinheiro.
- É preciso cuidar de backup e atualização do banco (ver ADR 0007).
