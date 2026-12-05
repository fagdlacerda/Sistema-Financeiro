# PRD — Sistema da Draga

> Fase 3 do roadmap · Rascunho de 05/12/2026
> Base: `01-project-brief.md` e `02-discovery.md`

## Objetivo

Substituir a planilha de Excel por um sistema web em que os donos registram ganhos, gastos, cargas e funcionários da draga com segurança, com um histórico que não pode ser adulterado e um painel que mostra o desempenho do negócio. A estrutura já nasce pronta para receber, no futuro, as cargas detectadas pelas câmeras.

## Métricas de sucesso

| Métrica | Como medir | Meta |
| --- | --- | --- |
| Adoção | A planilha de Excel deixa de ser usada | Excel abandonado em até 2 meses de uso |
| Facilidade | Tempo para lançar um gasto ou uma carga | Menos de 1 minuto |
| Fechamento do mês | Apuração do período sai pronta do sistema | Sem nenhuma conta feita à mão |
| Rastreabilidade | Correções e exclusões sem registro na auditoria | Zero |
| Etapa de vídeo (futura) | Cargas que passam sem registro | Zero |

## Usuários e necessidades

Na v1 existe um único tipo de usuário: os donos da draga, no máximo umas três pessoas. Todos podem fazer tudo no sistema, e cada um entra com o próprio login.

| Quem | Precisa de |
| --- | --- |
| Donos da draga | Lançar ganhos, gastos e cargas rápido, sem complicação. Ter visão completa do negócio e fechar o mês sem fazer contas à mão. |

O sistema é usado pelo navegador, tanto no computador quanto no celular. No celular ele funciona como um app de despesas: dá para lançar um gasto na hora, de onde estiver. Papéis com permissões diferentes ficam para quando houver mais gente usando.

## Histórias de usuário

### E1. Acesso

- **US-01** Como dono, quero entrar com meu próprio login, para que só pessoas autorizadas vejam e alterem os dados.
  - Login com e-mail e senha. Senha nunca guardada em texto legível.
  - Usuário pode ser desativado, nunca apagado, para não perder o histórico do que lançou.

### E2. Financeiro

- **US-02** Como dono, quero criar categorias de receita e despesa, para que os relatórios agrupem os valores do jeito do negócio.
  - Categoria tem nome e natureza (receita ou despesa). Com lançamentos, só pode ser desativada.
- **US-03** Como dono, quero registrar cada entrada e saída de dinheiro, para que a empresa saiba quanto ganhou e gastou.
  - Data, competência, categoria, valor e descrição. Quem lançou fica registrado.
- **US-04** Como dono, quero corrigir ou excluir um lançamento errado, para que os números fiquem certos sem complicação.
  - Toda correção e toda exclusão ficam registradas na auditoria, com o antes e o depois.

### E3. Cargas e preços

- **US-05** Como dono, quero manter a tabela de preços por tipo de caminhão e material, com histórico, para que cada carga use o preço válido no dia.
  - Tipos: toco, truck, bitruck, carreta. Materiais: areia e cascalho. Dois preços nunca valem ao mesmo tempo para o mesmo tipo e material.
- **US-06** Como dono, quero registrar cada caminhão que saiu carregado, para que toda venda fique documentada.
  - O sistema sugere o preço vigente. Alterar o valor exige um motivo. O valor gravado não muda se a tabela mudar.
  - Material corrigível depois, com registro na auditoria. Cascalho pode ter valor zero.
- **US-07** Como dono, quero confirmar as cargas registradas, para que só cargas revisadas entrem no fechamento.

### E4. Parceria e apuração

- **US-08** Como dono, quero cadastrar com quem a draga é explorada, para que o sistema sirva tanto ao arrendamento quanto a uma sociedade.
  - Parceiro com nome, CPF ou CNPJ e contato. Parceria com modelo, início e fim. Só uma ativa por vez.
- **US-09** Como dono, quero ver a apuração de cada mês, para que eu saiba se recebi tudo o que era devido.
  - Cargas confirmadas, valor devido, valor pago e diferença. Lançamentos atrasados entram no mês certo e a apuração é recalculada.

### E5. Funcionários

- **US-10** Como dono, quero cadastrar funcionários e registrar o que cada um recebe, para formalizar a gestão de pessoal.
  - Nome, CPF, telefone, função, admissão e desligamento. Histórico de salários.
  - Pagamentos são lançamentos ligados ao funcionário. CPF e salário são dados pessoais (LGPD) e só aparecem para quem está logado.

### E6. Painel

- **US-11** Como dono, quero ver o desempenho do negócio em gráficos, para decidir sem montar planilhas.
  - Resultado do mês, despesas por categoria, cargas por mês e por tipo, comparação com o mês anterior e com o mesmo mês do ano passado.

### E7. Auditoria

- **US-12** Como dono, quero saber quem alterou o quê e quando, para confiar nos dados e resolver disputas.
  - Toda alteração em lançamentos e cadastros fica registrada com o antes e o depois. Ninguém altera a auditoria.

## Fora de escopo

- Análise de vídeo e identificação automática de caminhões (fica para a versão 2).
- Leitura de placa e identificação da empresa do caminhão.
- Cálculo de encargos trabalhistas e impostos de folha (continua com o contador).
- App nativo de celular (de loja). No celular, o sistema é usado pelo navegador.
- Outros negócios da família.
- Importação do histórico do Excel. A planilha atual pode não ter dados consistentes, como datas. Se for preciso, a importação vira um projeto à parte depois.

## Versões

| Versão | Conteúdo | Histórias |
| --- | --- | --- |
| v1 — MVP financeiro | Entregue em fatias: login, lançamentos, auditoria, preços, cargas, apuração, funcionários e painel | US-01 a US-12 |
| v2 — Vídeo | Filtrar os vídeos das câmeras e criar cargas pendentes para confirmação | A definir |
| Futuro | Tipo de caminhão por IA, leitura de placa, cadastro de clientes | A definir |
