# UX — Fatia 1: Login

> Fase 5 do roadmap · Rascunho de 05/12/2026
> História coberta: US-01 (acesso)

## Fluxos principais

| Fluxo | Passos | Cliques até concluir |
| --- | --- | --- |
| Entrar | Abrir o sistema → e-mail e senha → Entrar | 1 |
| Sair | Menu → Sair | 2 |
| Sessão expirou | Qualquer ação → volta para o login com aviso → entrar → volta para onde estava | 1 |

## Tela — Login

```
Computador                                   Celular
┌──────────────────────────────────────┐     ┌────────────────────────┐
│                                      │     │                        │
│            DRAGA                     │     │         DRAGA          │
│                                      │     │                        │
│     E-mail  [                    ]   │     │  E-mail                │
│     Senha   [                    ]   │     │  [                  ]  │
│                                      │     │  Senha                 │
│             [     Entrar     ]       │     │  [                  ]  │
│                                      │     │                        │
│                                      │     │ ┌────────────────────┐ │
│                                      │     │ │      Entrar        │ │
└──────────────────────────────────────┘     │ └────────────────────┘ │
                                             └────────────────────────┘
```

- Campo de e-mail abre o teclado de e-mail no celular. Campo de senha esconde os caracteres.
- O navegador pode lembrar a senha (os campos usam os atributos certos para isso).
- Depois de entrar, o usuário vai para a tela de lançamentos.

**Mensagens**

| Situação | Mensagem |
| --- | --- |
| E-mail ou senha errados | "E-mail ou senha incorretos." (a mesma mensagem para os dois casos, para não revelar quais e-mails existem) |
| Bloqueado por tentativas (RNF-04) | "Muitas tentativas. Tente de novo em 15 minutos." |
| Sessão expirada (RNF-03) | "Sua sessão expirou. Entre de novo." |
| Usuário desativado | "E-mail ou senha incorretos." |

## Decisões de UX

| Decisão | Por quê |
| --- | --- |
| Mesma mensagem para e-mail inexistente e senha errada | Não ajuda um atacante a descobrir quais e-mails têm conta |
| Sem "esqueci minha senha" na v1 | São até três usuários. A senha é redefinida pelo comando do terminal (tarefa 1.2) |
| Depois de expirar, volta para a tela onde estava | O usuário não perde o que ia fazer |
