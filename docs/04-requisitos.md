# Requisitos — Sistema da Draga

> Fase 4 do roadmap · Rascunho de 05/12/2026
> Base: `03-prd.md`. Os requisitos funcionais são as histórias US-01 a US-12 do PRD. Este documento acrescenta as regras de negócio numeradas, os requisitos não funcionais e as restrições.

## Regras de negócio

Cada regra tem um ID para ser citada em tarefas, testes e Pull Requests ("implementa RN-05").

| ID | Regra | Origem |
| --- | --- | --- |
| RN-01 | Valores em dinheiro têm duas casas decimais e são calculados sem erro de arredondamento. | US-03 |
| RN-02 | Um lançamento errado pode ser corrigido a qualquer momento. Cada correção fica registrada na auditoria, com o valor antes e depois. | US-04 |
| RN-03 | Um lançamento feito por engano pode ser excluído. A exclusão também fica registrada na auditoria, com todos os dados do lançamento. | US-04 |
| RN-04 | Se um lançamento é receita ou despesa, isso vem da categoria dele, e não de um campo próprio. | US-02, US-03 |
| RN-05 | Uma categoria que já tem lançamentos não pode ser apagada, só desativada. | US-02 |
| RN-06 | Para o mesmo tipo de caminhão e o mesmo material, dois preços nunca podem valer no mesmo dia. | US-05 |
| RN-07 | Ao registrar uma carga, o sistema sugere o preço vigente na data de saída. Se o valor cobrado for diferente do sugerido, o motivo é obrigatório. | US-06 |
| RN-08 | O valor cobrado fica gravado na carga e não muda quando a tabela de preços muda. | US-06 |
| RN-09 | O valor cobrado nunca é negativo. Cargas de cascalho podem ter valor zero. | US-06 |
| RN-10 | Toda carga nasce pendente. Só cargas confirmadas entram na apuração do mês. | US-07, US-09 |
| RN-11 | O material de uma carga pode ser corrigido depois, e a correção fica na auditoria. | US-06, US-12 |
| RN-12 | Só existe uma parceria ativa por vez, e os períodos de parcerias diferentes não se sobrepõem. | US-08 |
| RN-13 | A apuração de um mês considera as cargas confirmadas com saída naquele mês e os pagamentos com competência naquele mês. Um lançamento feito com atraso entra no mês a que pertence, e a apuração é recalculada. | US-09 |
| RN-14 | Dois salários do mesmo funcionário nunca podem valer no mesmo dia. | US-10 |
| RN-15 | Usuários e funcionários nunca são apagados: usuários são desativados e funcionários, desligados. | US-01, US-10 |
| RN-16 | Toda alteração em lançamentos e cadastros gera um registro de auditoria com o antes e o depois, que ninguém pode alterar. | US-04, US-12 |

## Requisitos não funcionais

Cada requisito tem um jeito de ser verificado. Se não dá para verificar, não é requisito, é desejo.

### Segurança

| ID | Requisito | Como verificar |
| --- | --- | --- |
| RNF-01 | Todo acesso ao sistema é feito por HTTPS. | Acesso por HTTP é redirecionado para HTTPS. |
| RNF-02 | Senhas são guardadas com um algoritmo de hash próprio para senhas, nunca em texto ou com criptografia reversível. | Revisão do código e do banco. |
| RNF-03 | A sessão expira após 8 horas sem uso. | Teste automatizado. |
| RNF-04 | Após 5 tentativas de login erradas, o acesso daquele e-mail fica bloqueado por 15 minutos. | Teste automatizado. |
| RNF-05 | Senhas, chaves e dados de conexão ficam fora do código e nunca vão para o repositório. | Verificação automática no CI. |
| RNF-06 | O sistema é protegido contra os ataques mais comuns da web (lista OWASP Top 10), como injeção de SQL, XSS e CSRF. | Testes e revisão a cada fatia. |

### Privacidade (LGPD)

| ID | Requisito | Como verificar |
| --- | --- | --- |
| RNF-07 | CPF e salários só aparecem para usuários logados e nunca são gravados em logs. | Revisão dos logs. |
| RNF-08 | Os dados de funcionários desligados são mantidos pelo tempo exigido pela lei trabalhista. Depois disso, podem ser anonimizados. | Regra documentada. |

### Backup e recuperação

| ID | Requisito | Como verificar |
| --- | --- | --- |
| RNF-09 | O banco tem backup automático diário, guardado fora do servidor principal, com os últimos 30 dias disponíveis. | Conferir os backups gerados. |
| RNF-10 | No pior caso, perde-se no máximo um dia de dados, e o sistema volta a funcionar em até um dia. | Teste de restauração a cada 3 meses. |

### Desempenho e disponibilidade

| ID | Requisito | Como verificar |
| --- | --- | --- |
| RNF-11 | Qualquer tela abre em menos de 2 segundos, mesmo com 5 anos de dados. | Teste com dados de exemplo nesse volume. |
| RNF-12 | O sistema fica disponível pelo menos 99% do tempo no mês. Manutenções são feitas fora do horário comercial. | Monitoramento simples de disponibilidade. |

### Usabilidade e dispositivos

| ID | Requisito | Como verificar |
| --- | --- | --- |
| RNF-13 | Lançar um gasto ou uma carga leva menos de 1 minuto e acontece em uma única tela, no computador e no celular. | Teste com um dos donos. |
| RNF-14 | O sistema funciona no computador (versões atuais do Chrome e do Edge) e no celular (versões atuais do Chrome no Android e do Safari no iPhone). | Teste manual nos quatro navegadores. |
| RNF-18 | O layout se adapta ao tamanho da tela (responsivo) e todas as funções ficam disponíveis no celular, a partir de telas de 360 px de largura. | Teste no modo celular do navegador e num aparelho real. |
| RNF-15 | A interface é em português, com datas no formato dd/mm/aaaa e valores em reais (R$). | Revisão das telas. |

### Manutenibilidade

| ID | Requisito | Como verificar |
| --- | --- | --- |
| RNF-16 | Toda regra de negócio (RN) tem pelo menos um teste automatizado. | Relatório de testes no CI. |
| RNF-17 | Toda mudança no código entra por Pull Request revisado. | Proteção da branch principal no GitHub. |

## Restrições

- **Equipe:** um desenvolvedor, no tempo livre, com apoio de IA.
- **Custo:** a hospedagem deve ter o menor custo mensal possível.
- **Prazo:** não há prazo fixo. A ordem de entrega segue as fatias do PRD.
- **Tecnologia:** a stack já foi decidida (Python + FastAPI, PostgreSQL, React + TypeScript, Docker) e é detalhada na arquitetura (fase 6).
- **Usuários:** no máximo umas três pessoas, todas com as mesmas permissões.
