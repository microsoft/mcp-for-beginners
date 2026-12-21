# Estratégias de implantação

Esta lição tem como alvo [a especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython **3.13.17**, **mcp 2.3.0**, e o Inspector opcional **2.18.0**.
Esta etapa empacota o [app local compartilhado](../solution/README.md), e então
define um exercício separado de aceitação para implantação remota.
Reserve de 45 a 90 minutos, sem contar a configuração e o provisionamento. Leia
[os testes](../08-Testing/README.md) primeiro. Para criar a imagem opcional, é necessário
Docker; o acesso a um banco de dados real exige o laboratório 04. A implantação remota é um
exercício de projeto que requer implementação adicional e recursos do Azure aprovados.

## Objetivos de aprendizagem

- Empacotar o servidor usando uma compilação de contêiner em vários estágios.
- Planejar a implantação no Azure Container Apps com rede segura.
- Configurar a disponibilidade e a recuperação do PostgreSQL.
- Projetar pipelines de implantação e etapas de promoção.
- Escalar com base em limites de recursos medidos.
- Monitorar implantações e praticar a reversão.

## Empacotar o app stdio

Leia o [Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) e o
[.dockerignore](../../../../11-MCPServerHandsOnLabs/solution/.dockerignore). A compilação usa CPython 3.13.17,
instala dependências diretas fixadas em um ambiente virtual na etapa de compilação,
e copia somente o código-fonte de execução para uma imagem final sem privilégios de root. Ela exclui `.env`,
arquivos de teste, caches e o ambiente virtual local.

A partir de `solution`, em uma máquina na qual você optou por instalar o Docker:

```powershell
docker build --tag zava-mcp:lab .
docker run --rm --interactive --env DATABASE_URL --env ALLOWED_STORES zava-mcp:lab
```

O segundo comando é um processo stdio aguardando um cliente MCP. Ele não
publica uma porta nem cria um serviço HTTP. Peça a um host compatível para iniciá-lo
`docker run --rm --interactive` com o encaminhamento de variáveis de ambiente ou envie solicitações
por meio de um cliente de teste. Não use um pseudo-TTY, pois ele pode corromper o enquadramento stdio.

A rota até o banco de dados precisa estar acessível **a partir do contêiner**; O contêiner
`localhost` não é o listener do PostgreSQL do host. Use uma conexão privada aprovada
e a configuração TLS adequada. Não exponha um banco de dados compartilhado em
todas as interfaces só para fazer o exemplo se conectar.

vendas/esquema/integridade não precisam de credenciais do provedor. A pesquisa no contêiner
também exige uma credencial aprovada do Entra que não seja interativa ou uma
identidade gerenciada em um host adequado. O login da CLI do Azure no host de um desenvolvedor
não fica disponível automaticamente na imagem. Nunca inclua credenciais nas camadas.

Compile, execute e verifique o contêiner no seu ambiente. Um
Dockerfile sintaticamente válido não comprova que a imagem base, os wheels binários ou a rede do contêiner
funcionem em todas as plataformas.

## Projetar uma implantação remota no Container Apps

O Azure Container Apps espera uma carga de trabalho de ingresso/ouvinte; um processo stdio
não é um servidor de rede. Não implante esta imagem atrás de um ingresso público e
diga que ela é um endpoint MCP funcional. **Ingresso** é a rota pela qual as solicitações de rede
entram em um serviço; um **listener** aceita essas solicitações em uma porta.

Para o exercício de extensão remota, primeiro implemente e teste o
[limite de autorização HTTP](../02-Security/README.md#design-a-remote-http-authorization-boundary).
Use o app HTTP Streamable sem estado atual do SDK oficial com identidade
no escopo da solicitação. Mantenha os metadados de autorização públicos conforme necessário, proteja as rotas das ferramentas,
e valide Host/Origin na camada apropriada. Não use afinidade
de conexão, um cookie de sessão ou um tenant global da instância para transmitir autoridade.

Usando ferramentas do Azure aprovadas e um modelo de infraestrutura revisado:

1. Selecione a assinatura pretendida/o grupo de recursos, a região, a rede privada,
   o registro e o orçamento. Revise as alterações propostas antes de criar os recursos.
1. Compile/e verifique uma imagem para a extensão HTTP autenticada; registre seu
   digest imutável, a resolução de dependências, a revisão do código-fonte e as evidências do protocolo.
1. Provisione o PostgreSQL Flexible Server usando conectividade privada e TLS,
   habilite uma versão aprovada da extensão pgvector e separe as identidades de provisionamento,
   ingestão e execução somente leitura.
1. Configure a identidade gerenciada para acessar o Azure OpenAI e referências a segredos para
   quaisquer credenciais restantes. Não armazene strings de conexão no controle de versão.
1. Configure o listener do Container Apps/a porta de destino, a política explícita de ingresso,
   os tempos limite das solicitações, os limites de recursos e os metadados do servidor de autorização.
1. Implante em um ambiente de staging restrito e execute testes de protocolo, token,
   Origin/Host, isolamento de tenant, cancelamento e falha de dependência.
1. Promova somente depois que essas verificações forem aprovadas; mantenha a imagem anterior/e a configuração
   para reversão. Remova os recursos não utilizados do exercício usando o processo aprovado.

Essas são tarefas orientadas por operadores, não comandos de provisionamento executados nem um
modelo de infraestrutura pronto para produção. Os testes padrão do laboratório não criam recursos do Azure nem
implantações faturáveis.

## Limitar o escalonamento e garantir a disponibilidade

Dimensione o total potencial de conexões como **o número de réplicas multiplicado pelo máximo do pool,**,
reservando margem para administração, migrações e ingestão. Escale com base no trabalho simultâneo medido, no tempo de espera do pool, na latência e na cota do provedor, não
apenas na contagem de CPU. Evite tempestades de novas tentativas após limitação do provedor ou failover do banco de dados.
Ative a alta disponibilidade exigida pela organização no PostgreSQL

(HA), (a recuperação pontual,),
a janela de manutenção e a retenção de backups. Teste a restauração e o failover no nível de serviço
real; a disponibilidade de HA não garante a
correção da aplicação. As transações somente leitura da aplicação ainda precisam de políticas seguras de nova tentativa e
cancelamento.
Definir um pipeline de implantação

## Use a CI para instalar

e testar o app, analisar a configuração SQL/e compilar e verificar a/imagem. Mantenha a implantação em uma etapa protegida
com aprovação explícita do ambiente, identidade com escopo restrito e critérios de reversão.
Não forneça segredos protegidos a tarefas que executam código não confiável.
Após a implantação, monitore a taxa de erros das ferramentas, a latência p95, o tempo de espera do pool do banco de dados,

a limitação do provedor e as negações de isolamento do armazenamento. Verifique novamente a revisão do protocolo
no ingresso real; um teste local do SDK não comprova o comportamento do gateway.
Exercício

## Escreva um registro de aceitação para uma implantação de staging: revisão do código-fonte, digest da imagem,

configurações do serviço, emissor de autenticação
público-alvo/escopos, função do banco de dados, limites de réplicas/e de conexões, testes negativos executados, evidências de restauração e responsável pela reversão. Não descreva a implantação como pronta para produção até que as verificações necessárias
tenham sido concluídas.
Verifique sua compreensão: a imagem fornecida usa stdio e não tem
listener HTTP. Um ingresso público, por si só, não pode transformá-la em um servidor MCP autenticado.

Eletiva: execute a mesma chamada em duas réplicas reais
Execute a mesma chamada em duas réplicas reais

## 45 a 60 min

[inicia dois processos de servidor separados atrás de um proxy round-robin com um](two-replicas/README.md) (armazenamento compartilhado. Você recicla uma réplica no meio da sequência, repete com segurança usando uma)
chave de operação, acompanha um único trace W3C nas duas réplicas e transforma as contagens medidas em
insumos de custo. O modelo do Azure Container Apps é opcional e tem limite de orçamento;
as verificações avaliadas são executadas localmente.
O que você aprendeu
Empacotamento, atendimento de rede, autenticação e operações em nuvem são tarefas

## diferentes.

Anterior: integração com o VS Code
Próximo: monitoramento [Implantação](../09-VS-Code/README.md) |
[monitoramento](../11-Monitoring/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->