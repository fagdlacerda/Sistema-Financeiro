# Glossário — Sistema da Draga

> Termos técnicos que aparecem nos documentos, explicados em linguagem simples.
> Sempre que surgir um termo novo no projeto, ele entra aqui.

## Produto e processo

| Termo | O que é |
| --- | --- |
| **ADR** | *Architecture Decision Record.* Um arquivo curto que registra uma decisão técnica: o contexto, o que foi decidido, as alternativas e as consequências. Serve para lembrar daqui a um ano *por que* algo foi feito assim. |
| **Fatia vertical** | Um pedaço pequeno do sistema que atravessa todas as camadas (tela, API e banco) e já funciona de ponta a ponta. O oposto de construir o banco inteiro, depois a API inteira, depois as telas. |
| **HLD** | *High-Level Design.* O desenho geral do sistema: quais são as peças grandes e como elas conversam. |
| **MVP** | *Minimum Viable Product.* A menor versão do produto que já resolve o problema e pode ser usada de verdade. |
| **PRD** | *Product Requirements Document.* Documento que diz o que o produto faz, para quem e como saber se deu certo. |
| **Pull Request (PR)** | Um pedido para juntar uma mudança ao código principal. Outra pessoa (ou você, revisando) lê a mudança antes de ela entrar. |
| **Spike** | Um teste rápido e descartável para responder uma dúvida técnica antes de investir nela. Exemplo: "dá para puxar os vídeos do gravador?". |
| **SRS** | *Software Requirements Specification.* Documento formal de requisitos: regras de negócio, requisitos não funcionais e restrições. |
| **YAGNI** | *You Aren't Gonna Need It* ("você não vai precisar disso"). Princípio de não construir o que ainda não é necessário. |

## Fluxo de trabalho

| Termo | O que é |
| --- | --- |
| **Backlog** | A lista de tudo o que ainda precisa ser feito, em ordem de prioridade. |
| **Branch** | Uma cópia paralela do código onde você trabalha numa tarefa sem mexer no código principal. |
| **Commit** | Um "salvamento" de um passo pequeno do trabalho, com uma mensagem explicando o que mudou. |
| **Épico / milestone** | Um grupo de tarefas que juntas entregam algo maior. Aqui, cada fatia é uma milestone. |
| **Issue / tarefa / ticket** | Um item de trabalho: o que precisa ser feito e como saber se ficou pronto. É o que uma empresa "passa" para o dev. |
| **Merge** | Juntar o código de uma branch ao código principal, depois que o Pull Request é aprovado. |
| **Retrospectiva** | Uma conversa rápida no fim de cada fatia: o que funcionou, o que não funcionou, o que mudar na próxima. |
| **Sprint** | Um ciclo de trabalho com duração fixa (geralmente uma ou duas semanas) em que o time se compromete com um conjunto de tarefas. |

## Peças do sistema

| Termo | O que é |
| --- | --- |
| **API** | O "cardápio" que o backend oferece: uma lista de pedidos que o frontend pode fazer ("me dê os lançamentos de dezembro") e o que vem de resposta. |
| **Backend** | A parte do sistema que roda no servidor: aplica as regras de negócio e conversa com o banco. O usuário não vê. |
| **Banco de dados** | Onde os dados ficam guardados de forma organizada, em tabelas. Aqui é o PostgreSQL. |
| **Endpoint / rota** | Um item do cardápio da API. Exemplo: `GET /api/lancamentos` é a rota que lista os lançamentos. |
| **Frontend** | A parte que roda no navegador: as telas, botões e formulários. |
| **Monolito** | Um sistema em que o backend inteiro é um programa só. O oposto de microsserviços. |
| **Microsserviços** | Um sistema dividido em vários programas pequenos, cada um com sua responsabilidade, conversando pela rede. Útil em empresas grandes, complexo demais para sistemas pequenos. |
| **Proxy reverso** | Um "porteiro" que recebe todos os pedidos que chegam e encaminha cada um para a peça certa. Aqui, o Netlify faz esse papel, repassando o `/api` para o backend. |
| **Responsivo** | Layout que se adapta ao tamanho da tela, do computador ao celular. |
| **PWA** | *Progressive Web App.* Um site que pode ser "instalado" no celular e ganha um ícone, sem passar por loja de aplicativos. |

## Banco de dados

| Termo | O que é |
| --- | --- |
| **Chave primária (PK)** | A coluna que identifica cada linha de uma tabela de forma única, geralmente um `id`. |
| **Chave estrangeira (FK)** | Uma coluna que aponta para a chave primária de outra tabela. É assim que as tabelas se ligam. |
| **Constraint (restrição)** | Uma regra que o próprio banco garante. Exemplos: `NOT NULL` (não pode ficar vazio), `UNIQUE` (não pode repetir), `CHECK` (precisa obedecer uma condição). |
| **EXCLUDE** | Restrição do PostgreSQL que impede, por exemplo, que dois períodos de preço se sobreponham. |
| **Índice** | Uma estrutura que deixa as buscas mais rápidas, como o índice de um livro. |
| **jsonb** | Tipo de coluna do PostgreSQL que guarda dados no formato JSON. Usado na auditoria para guardar o "antes" e o "depois". |
| **Migração** | Um arquivo que descreve uma mudança no banco ("criar a tabela X", "adicionar a coluna Y"). As migrações ficam versionadas no Git, então o banco evolui junto com o código. |
| **NUMERIC** | Tipo de número exato do banco, usado para dinheiro. Não tem os erros de arredondamento do ponto flutuante. |
| **ORM** | Biblioteca que traduz tabelas do banco em objetos do código, sem escrever SQL na mão. Aqui é o SQLAlchemy. |
| **RLS** | *Row Level Security.* Recurso do PostgreSQL que controla quem pode ver cada linha. No Supabase, ligado sem regras, ele bloqueia a API automática. |
| **Transação** | Um grupo de operações no banco que acontece por inteiro ou não acontece. Se uma parte falhar, tudo é desfeito. |

## Segurança

| Termo | O que é |
| --- | --- |
| **Autenticação** | Confirmar *quem* é o usuário (login). |
| **Autorização** | Decidir *o que* o usuário pode fazer depois de entrar. |
| **Cookie** | Um pequeno dado que o site guarda no navegador e que vai junto em cada pedido. Aqui, guarda a sessão. |
| **HttpOnly** | Opção do cookie que impede o JavaScript da página de lê-lo. Protege contra roubo de sessão. |
| **SameSite** | Opção do cookie que impede que outros sites o enviem em nome do usuário. |
| **CSRF** | Ataque em que um site malicioso faz o navegador do usuário logado enviar um pedido ao nosso sistema sem ele perceber. |
| **XSS** | Ataque em que alguém consegue injetar código JavaScript nas páginas do sistema. |
| **SQL injection** | Ataque em que alguém escreve comandos SQL num campo de formulário para mexer no banco. O ORM protege contra isso. |
| **Hash de senha (Argon2)** | Transformação de mão única da senha. O sistema guarda só o resultado: dá para conferir se a senha digitada está certa, mas não dá para descobrir a senha a partir do hash. |
| **HTTPS** | Conexão criptografada entre o navegador e o servidor. Ninguém no meio do caminho consegue ler os dados. |
| **JWT** | Um tipo de "crachá" digital assinado, muito usado para sessões. Aqui foi descartado (ver ADR 0005). |
| **OWASP Top 10** | Lista, mantida por uma organização de segurança, das falhas mais comuns em aplicações web. |
| **Sessão** | O registro de que um usuário fez login, válido até ele sair ou ficar tempo demais sem usar. |

## Infraestrutura

| Termo | O que é |
| --- | --- |
| **CI/CD** | Integração e entrega contínuas: robôs que, a cada mudança no código, rodam os testes (CI) e publicam o sistema (CD). |
| **Cold start** | A demora da primeira requisição quando um serviço estava "dormindo" e precisa ligar de novo. |
| **Deploy** | Publicar uma nova versão do sistema para os usuários. |
| **Docker** | Ferramenta que empacota um programa com tudo de que ele precisa, para rodar igual em qualquer máquina. |
| **Docker Compose** | Arquivo que liga vários contêineres Docker juntos (por exemplo, backend e banco) com um comando só. |
| **GitHub Actions** | Os robôs do GitHub que rodam tarefas automáticas: testes, deploy, backup. |
| **Netlify** | Serviço que hospeda o frontend. |
| **PaaS** | *Platform as a Service.* Plataforma que roda seu código sem você cuidar do servidor. Render e Netlify são exemplos. |
| **Render** | Serviço que hospeda o backend. |
| **Supabase** | Serviço que hospeda o banco PostgreSQL. |
| **uv** | Ferramenta que gerencia o projeto Python: instala a versão certa do Python, cria o ambiente virtual e instala as bibliotecas. |
| **Ambiente virtual (`.venv`)** | Uma pasta com as bibliotecas só deste projeto, isolada do resto da máquina. Não vai para o Git: cada máquina recria a sua com `uv sync`. |
| **Dependência** | Uma biblioteca de terceiros que o projeto usa, como o FastAPI. As de desenvolvimento (pytest, ruff) não vão para produção. |
| **Lockfile (`uv.lock`)** | Arquivo que registra a versão exata de cada dependência. Garante que a sua máquina, o CI e o servidor instalem exatamente as mesmas versões. Vai para o Git. |
| **`pyproject.toml`** | O arquivo de configuração do projeto Python: nome, versão do Python, dependências e configuração das ferramentas (ruff, pytest). |
| **Uvicorn (servidor ASGI)** | O programa que fica escutando uma porta da máquina, recebe os pedidos HTTP e os entrega ao FastAPI. O FastAPI decide *o que* responder; o Uvicorn cuida de *receber e entregar*. |
| **Lint / formatador** | O lint (`ruff check`) lê o código procurando erros e más práticas sem executá-lo. O formatador (`ruff format`) arruma espaços e quebras de linha para o código ficar sempre com a mesma cara. |
| **Teste automatizado** | Um pedaço de código que executa outro e confere se o resultado é o esperado. Roda em segundos e avisa quando uma mudança quebra algo que funcionava. |
| **VPS** | Servidor virtual alugado, em que você cuida de tudo. Foi descartado na ADR 0007. |

## Web e API

| Termo | O que é |
| --- | --- |
| **JSON** | Formato de texto usado para trocar dados entre frontend e backend. Exemplo: `{ "valor": "350.00" }`. |
| **Métodos HTTP** | O "verbo" de cada pedido: `GET` (buscar), `POST` (criar), `PUT` (alterar por inteiro), `PATCH` (alterar uma parte), `DELETE` (excluir). |
| **Router** | No FastAPI, um grupo de rotas de um mesmo assunto. Cada módulo tem o seu, e o `main.py` junta todos na aplicação. |
| **Swagger / OpenAPI** | Documentação da API gerada automaticamente pelo FastAPI a partir do código. Fica em `/docs` e permite testar as rotas pelo navegador. |
| **Códigos HTTP** | O número que vem na resposta e diz como foi: `200` ok, `201` criado, `401` não logado, `404` não existe, `409` conflito com uma regra, `422` dados inválidos. |
