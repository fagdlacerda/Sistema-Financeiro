# UX — Fatia 2: Lançamentos

> Fase 5 do roadmap · Rascunho de 05/12/2026
> Histórias cobertas: US-02 (categorias), US-03 (lançamentos), US-04 (corrigir e excluir)
> Wireframes de baixa fidelidade: mostram **o que** existe em cada tela e **onde**, não cores nem estilo.

## Mapa de telas

```
[Menu lateral]
 ├── Painel ............... (fatia 8)
 ├── Lançamentos  ◀── esta fatia (2)
 │     └── Novo / Editar lançamento
 ├── Cargas ............... (fatia 5)
 ├── Preços ............... (fatia 4)
 ├── Parceria ............. (fatia 6)
 ├── Funcionários ......... (fatia 7)
 ├── Categorias   ◀── esta fatia (2)
 └── Auditoria ............ (fatia 3)
```

Itens de fatias futuras aparecem no menu desabilitados, para o usuário já ver a estrutura completa do sistema.

## Fluxos principais

| Fluxo | Passos | Cliques até concluir |
| --- | --- | --- |
| Lançar um gasto | Lançamentos → Novo → preencher → Salvar | 3 |
| Lançar vários seguidos | Novo → preencher → Salvar e lançar outro → preencher → ... | 1 por lançamento |
| Corrigir um lançamento | Clicar na linha → alterar → Salvar | 2 |
| Excluir um lançamento | Clicar na linha → Excluir → Confirmar | 3 |
| Criar uma categoria | Categorias → Nova → nome e natureza → Salvar | 3 |
| Ver outro mês | Setas ◀ ▶ ao lado do mês | 1 |

## Tela 1 — Lançamentos

**Objetivo:** ver tudo o que entrou e saiu no mês e chegar rápido ao formulário de novo lançamento.

```
┌──────────────┬──────────────────────────────────────────────────────────┐
│ DRAGA        │  Lançamentos                       [ + Novo lançamento ] │
│              │                                                          │
│ Painel       │   ◀  Dezembro 2026  ▶      Categoria: [Todas ▾]          │
│▶Lançamentos  │                                                          │
│ Cargas       │  ┌────────────┐ ┌────────────┐ ┌────────────┐            │
│ Preços       │  │ Receitas   │ │ Despesas   │ │ Resultado  │            │
│ Parceria     │  │ R$ x.xxx   │ │ R$ x.xxx   │ │ R$ x.xxx   │            │
│ Funcionários │  └────────────┘ └────────────┘ └────────────┘            │
│ Categorias   │                                                          │
│ Auditoria    │  Data    Categoria      Descrição            Valor       │
│              │  ─────────────────────────────────────────────────────── │
│              │  03/12   Combustível    Diesel da draga     - R$ xxx     │
│              │  02/12   Venda de carga Pagamento novembro  + R$ x.xxx   │
│              │  01/12   Internet       Mensalidade modem   - R$ xxx     │
│              │                                                          │
│ [Sair]       │                                                          │
└──────────────┴──────────────────────────────────────────────────────────┘
```

- O mês atual abre por padrão. As setas trocam o mês.
- Os três cartões são calculados na hora a partir dos lançamentos do mês (nada é guardado pronto).
- Receitas aparecem com **+**, despesas com **−**. A cor reforça, mas não é o único sinal (acessibilidade).
- Clicar numa linha abre o lançamento para corrigir.
- Ordem: mais recente primeiro.

**Estados**

- **Vazio:** "Nenhum lançamento em dezembro. [+ Novo lançamento]".
- **Carregando:** linhas cinzas no lugar da tabela.
- **Erro:** "Não foi possível carregar os lançamentos. [Tentar de novo]".

## Tela 2 — Novo / Editar lançamento

**Objetivo:** lançar ou corrigir em menos de 1 minuto, numa única tela (RNF-13).

```
┌──────────────────────────────────────────────┐
│  Novo lançamento                         [X] │
│                                              │
│  Data            [ 05/12/2026 ]              │
│  Competência     [ Dezembro 2026 ▾ ]         │
│  Categoria       [ Escolha...          ▾ ]   │
│                    Receitas                  │
│                      Venda de carga          │
│                    Despesas                  │
│                      Combustível             │
│                      Manutenção ...          │
│  Valor (R$)      [ 0,00            ]         │
│  Descrição       [                       ]   │
│                                              │
│  [ Cancelar ]  [ Salvar e lançar outro ]     │
│                               [ Salvar ]     │
└──────────────────────────────────────────────┘
```

- **Data** vem preenchida com hoje. **Competência** acompanha o mês da data, mas pode ser trocada (ex.: pagamento em janeiro referente a dezembro).
- **Categoria** é uma lista agrupada em Receitas e Despesas. Não existe campo "tipo": a natureza vem da categoria (RN-04).
- **Valor** aceita vírgula e mostra o formato R$ 1.234,56 (RNF-15). Sempre positivo: o sinal vem da categoria.
- **Salvar e lançar outro** limpa o formulário e mantém a data, para lançar várias notas seguidas.
- Ao editar, o título vira "Editar lançamento" e aparece o botão **[Excluir]**, que pede confirmação: "Excluir este lançamento? A exclusão fica registrada na auditoria." (RN-03).

**Validações**

- Campos obrigatórios: data, competência, categoria, valor.
- Valor maior que zero.
- Mensagem de erro aparece embaixo do campo, não num alerta separado.

## Tela 3 — Categorias

**Objetivo:** organizar as categorias que aparecem no formulário e nos relatórios.

```
┌──────────────┬──────────────────────────────────────────────┐
│ ...menu...   │  Categorias                 [ + Nova ]       │
│              │                                              │
│              │  Receitas                                    │
│              │    Venda de carga                 [Desativar]│
│              │  Despesas                                    │
│              │    Combustível                    [Desativar]│
│              │    Manutenção                     [Desativar]│
│              │    Impostos                       [Desativar]│
│              │    Internet                       [Desativar]│
│              │    Folha de pagamento             [Desativar]│
│              │                                              │
│              │  ▸ Mostrar desativadas (2)                   │
└──────────────┴──────────────────────────────────────────────┘
```

- Nova categoria: nome e natureza (receita ou despesa). Nome não pode repetir.
- Categoria com lançamentos não tem botão de excluir, só **Desativar** (RN-05). Desativada some do formulário, mas continua nos lançamentos antigos.
- Categoria sem lançamentos pode ser excluída.
- O sistema já começa com as categorias iniciais do enunciado.

## Versão celular

O mesmo sistema, no navegador do celular, com o layout adaptado à tela (RNF-18). No celular, a tarefa principal é **lançar um gasto na hora**, como num app de despesas.

```
┌────────────────────────┐        ┌────────────────────────┐
│ ☰  Lançamentos         │        │ ←  Novo lançamento     │
│                        │        │                        │
│  ◀  Dez 2026  ▶        │        │  Data                  │
│                        │        │  [ 05/12/2026      ]   │
│  Receitas    R$ x.xxx  │        │  Competência           │
│  Despesas    R$ x.xxx  │        │  [ Dezembro 2026 ▾ ]   │
│  Resultado   R$ x.xxx  │        │  Categoria             │
│                        │        │  [ Escolha...    ▾ ]   │
│ ┌────────────────────┐ │        │  Valor (R$)            │
│ │ Combustível  03/12 │ │        │  [ 0,00            ]   │
│ │ Diesel da draga    │ │        │  Descrição             │
│ │          - R$ xxx  │ │        │  [                 ]   │
│ └────────────────────┘ │        │                        │
│ ┌────────────────────┐ │        │                        │
│ │ Venda de carga     │ │        │ ┌────────────────────┐ │
│ │ Pag. novembro      │ │        │ │      Salvar        │ │
│ │        + R$ x.xxx  │ │        │ └────────────────────┘ │
│ └────────────────────┘ │        │  Salvar e lançar outro │
│                    (+) │        │                        │
└────────────────────────┘        └────────────────────────┘
      Lista no celular                Formulário no celular
```

- O menu lateral vira um menu escondido no ícone **☰**.
- A tabela vira uma lista de cartões, um por lançamento, mais fácil de tocar.
- O botão **(+)** fica fixo no canto da tela, sempre ao alcance do polegar.
- O formulário ocupa a tela inteira. O teclado numérico abre sozinho no campo de valor.
- Os botões têm tamanho confortável para o dedo (pelo menos 44 px de altura).
- Lançar um gasto pelo celular: tocar em **(+)** → preencher → **Salvar**. São 2 toques além do preenchimento.

## Decisões de UX

| Decisão | Por quê |
| --- | --- |
| Formulário abre por cima da lista (janela), não numa página nova | O usuário não perde o contexto do mês que estava vendo |
| Botão "Salvar e lançar outro" | No fim do mês é comum lançar várias notas de uma vez |
| Menu mostra fatias futuras desabilitadas | O usuário entende a estrutura desde o início, e a navegação não muda a cada entrega |
| Valor sempre positivo, sinal pela categoria | Evita o erro de lançar despesa como positivo ou receita como negativo |
| Um único sistema responsivo, em vez de um app separado para celular | Um só código para manter. O celular usa as mesmas telas, reorganizadas para a tela pequena |

## Validação com usuário

- [ ] Mostrar estes wireframes para um dos donos antes de construir.
- [ ] Perguntar: "Você conseguiria lançar a conta de diesel de hoje só olhando esta tela?"
- [ ] Repetir o teste no celular dele.
- [ ] Anotar aqui o que ele estranhar ou pedir.
