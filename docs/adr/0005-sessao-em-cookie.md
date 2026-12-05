# ADR 0005 — Sessão em cookie HttpOnly guardada no banco

**Status:** Aceita · **Data:** 05/12/2026

## Contexto

O sistema precisa de login seguro, sessão que expira após 8 horas sem uso (RNF-03) e logout que realmente encerra o acesso. Frontend e backend ficam no mesmo endereço, atrás do mesmo proxy.

## Decisão

Ao fazer login, o backend cria uma sessão numa tabela do banco e devolve o identificador num cookie `HttpOnly`, `Secure` e `SameSite=Lax`. Cada requisição confere a sessão no banco. Requisições que alteram dados levam também um token anti-CSRF.

## Alternativas consideradas

- **JWT guardado no `localStorage`:** muito comum em tutoriais. Mas qualquer script injetado na página (XSS) consegue ler o token, e um JWT não pode ser revogado antes de expirar.
- **JWT em cookie HttpOnly:** resolve a leitura por script, mas continua difícil de revogar no logout.

## Consequências

- O JavaScript da página nunca vê a sessão.
- Logout e expiração funcionam na hora, porque basta apagar ou expirar a linha no banco.
- Cada requisição faz uma consulta a mais no banco, irrelevante com três usuários.
