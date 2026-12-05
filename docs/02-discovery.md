# Discovery — Sistema da Draga

> Fase 2 do roadmap · Rascunho de 05/12/2026
> Status da fase: **parcial**. Falta a observação em campo, que depende da draga voltar a operar.

## Objetivo da pesquisa

Entender como a conferência das cargas e o controle financeiro funcionam hoje, confirmar que o problema é real e descobrir o que pode impedir o projeto antes de desenhar a solução.

## Fontes e métodos

| Método | Com quem / o quê | Status |
| --- | --- | --- |
| Conversa | Relato dos donos sobre a operação, a conferência e o controle no Excel | Feito |
| Observação em campo (shadowing) | Acompanhar meio dia de conferência das câmeras | Pendente: draga parada pelas chuvas |
| Análise do equipamento | Modelo do gravador, app da Intelbras, enquadramento das câmeras | Parcial: modelo ainda não identificado |
| Análise de dados | Planilha de Excel com o histórico de cargas | Pendente |

## Como funciona hoje

1. As câmeras detectam qualquer movimento, e o gravador salva o trecho.
2. As gravações ficam disponíveis no app da Intelbras.
3. Um dos donos assiste a cada trecho, incluindo os irrelevantes (animais, motos, pessoas).
4. Quando vê um caminhão entrar e depois sair enlonado, identifica o tipo a olho e anota no Excel.
5. No fim do período, informa ao arrendatário o valor a pagar.
6. Se houver contestação, procura a gravação para provar.

## Principais descobertas

- **Quem confere são os próprios donos.** Não existe nem vai existir alguém contratado para essa função.
- **Os caminhões chegam um de cada vez** e se distinguem pela cor, caçamba, lona e adesivos. Por isso, ligar a entrada à saída de um caminhão é simples.
- **Enlonado quase sempre significa carregado**, mas não sempre.
- **Algumas cargas são de cascalho**, que às vezes não é cobrado. Como não há câmera na draga, só dá para saber o material pela informação de quem lança.
- **O modelo de negócio pode mudar:** existe uma proposta de trocar o arrendamento por uma sociedade.
- **A internet do local é estável**, com técnico em até um dia em caso de falha. O local funciona com energia solar e bateria.
- **Muitos acordos são feitos de boca**, e há vontade de formalizar a gestão, inclusive dos funcionários.

## Custo da dor

- **Tempo:** a conferência toma várias horas dos donos. As horas exatas não foram medidas.
- **Dinheiro:** cada carga que passa sem registro é dinheiro que a empresa deixa de receber.
- **Confiança:** sem histórico organizado, uma contestação vira palavra contra palavra.

## Premissas

| Premissa | Por que importa | Como validar | Status |
| --- | --- | --- | --- |
| Caminhão enlonado está carregado (cerca de 99% das vezes) | É a regra para contar uma venda | Perguntar aos donos e observar em campo | A confirmar |
| A estrada filmada é a única saída da draga | Se houver outra, o sistema não vê tudo | Relato dos donos | Confirmada |
| A operação é diurna, com saídas noturnas raras | Define a exigência sobre imagens noturnas | Relato dos donos | Confirmada |
| Cerca de 40 caminhões por mês | Define a escala e quantos exemplos haverá para treinar uma IA | Histórico do Excel | A confirmar |
| O gravador permite buscar os vídeos de forma automática | Sem isso, a etapa de vídeo muda de arquitetura | Spike no equipamento | A confirmar |
| O histórico do Excel pode ser importado | Evitaria começar o sistema do zero | Analisar a planilha | Descartada para a v1: o sistema começa do zero |

## Riscos técnicos e spikes

| Risco | Impacto | Spike | Status |
| --- | --- | --- | --- |
| Gravador sem acesso automático aos vídeos | A etapa de vídeo não acontece | Identificar o modelo e testar RTSP, SDK ou nuvem | Pendente |
| Franquia de dados do modem insuficiente | Não dá para trazer os vídeos | Verificar o plano do modem | Pendente |
| Placa ilegível nas câmeras atuais | Leitura de placa inviável | Analisar imagens reais | Pendente |
| Poucos exemplos para treinar a IA de tipos | Classificador fraco | Nenhum: guardar cada confirmação humana como exemplo | Mitigado no desenho |

## Perguntas em aberto

- [ ] Qual é o modelo do gravador, e ele é DVR ou NVR?
- [ ] Dá para ler a placa nas imagens atuais?
- [ ] Qual é a franquia de dados do modem?
- [ ] Os preços por tipo de caminhão estão em contrato?

## Conclusão

**Seguir com o projeto.** O problema é real e confirmado pelos donos. Os riscos que ainda estão abertos afetam só a etapa de vídeo, então a parte financeira pode começar agora. A observação em campo e os spikes do equipamento ficam para quando a draga voltar a operar.
