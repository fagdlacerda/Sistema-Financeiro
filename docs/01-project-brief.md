# Project Brief — Sistema da Draga

> Fase 1 do roadmap · Rascunho de 05/12/2026

## Resumo

Os donos de uma draga de areia controlam ganhos e gastos numa planilha e passam horas revendo câmeras para registrar cada caminhão que sai carregado. O projeto cria um sistema web que organiza o dinheiro, as cargas e os funcionários da draga e, numa segunda etapa, filtra os vídeos automaticamente para mostrar só os caminhões. O ganho esperado é devolver horas de trabalho aos donos e garantir que nenhuma carga deixe de ser cobrada.

## Problema

**A receita da draga depende de registrar à mão cada carga vendida, e esse registro é lento, informal e sujeito a falhas.**

Hoje a área é arrendada e o arrendatário paga por carga, com valor diferente para cada tipo de caminhão. Para conferir, os próprios donos assistem às gravações de duas câmeras na estrada de saída. Como o gravador registra qualquer movimento, a maior parte do tempo vai para animais, motos e pessoas. O controle financeiro fica numa planilha de Excel, e muitos acordos são feitos de boca.

## Quem é afetado

| Quem | Como a dor aparece |
| --- | --- |
| Donos da draga | Perdem horas na conferência das câmeras e mantêm o controle financeiro sozinhos, numa planilha. Ninguém será contratado para isso. |
| A empresa (CNPJ da draga) | Cada carga que passa despercebida é uma venda não recebida. Sem histórico confiável, uma contestação fica difícil de provar. |
| Arrendatário ou futuro sócio | Paga com base em registros informais, o que abre espaço para desacordos. |

## Solução proposta

Um sistema web, usado pelo navegador do computador e do celular, construído em duas etapas:

1. **Controle financeiro da draga:** ganhos, gastos, cargas vendidas, tabela de preços, funcionários e um painel com gráficos, com login e um histórico que não pode ser apagado.
2. **Análise de vídeo (depois):** o sistema identifica nos vídeos os caminhões que saíram carregados e cria cargas pendentes, que os donos só confirmam.

## Valor esperado

- **Dinheiro:** cada carga que passa sem registro é dinheiro que a empresa deixa de receber.
- **Tempo:** a conferência hoje toma várias horas dos donos. A meta da etapa de vídeo é menos de 15 minutos por dia.
- **Gestão:** histórico confiável, provas para contestações e a formalização dos funcionários.
- **Por que agora:** a draga está parada pelas chuvas, o que dá tempo de construir a parte financeira antes da retomada. E a possível troca do arrendamento por uma sociedade pede um controle formal.

## Primeira versão

- **Entra:** o controle financeiro completo, com as cargas lançadas à mão.
- **Fica para depois:** análise de vídeo, identificação automática do tipo de caminhão, leitura de placa, app nativo de celular e outros negócios da família.

## Riscos principais

1. **Acesso aos vídeos:** ainda não se sabe se o gravador Intelbras permite buscar os vídeos de forma automática. Sem isso, a segunda etapa não acontece.
2. **Adoção:** se lançar um gasto no sistema for mais trabalhoso do que no Excel, os donos voltam para o Excel.
3. **Mudança de modelo:** a troca do arrendamento por sociedade pode trazer regras de divisão de lucro que ainda não existem.

## Quem decide

- **Patrocinadores e aprovação:** os donos da draga.
- **Usuários:** os donos.
- **Desenvolvimento:** um integrante da família.
