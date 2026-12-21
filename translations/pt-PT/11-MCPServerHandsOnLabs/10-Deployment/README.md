# Estratégias de implementação

Esta lição visa [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilize CPython **3.13.17**, **mcp 2.3.0**, e o Inspector opcional **2.18.0**.
Esta etapa empacota a [aplicação local partilhada](../solution/README.md), e depois
define um exercício separado de aceitação da implementação remota.
Reserve 45–90 minutos, sem contar a configuração e o aprovisionamento. Leia primeiro
[os testes](../08-Testing/README.md) A criação da imagem opcional requer
Docker; o acesso a uma base de dados real requer o laboratório 04. A implementação remota é um exercício de conceção
que exige implementação adicional e recursos do Azure aprovados.

## Objetivos de aprendizagem

- Empacotar o servidor com uma compilação de contentor em várias etapas.
- Planear a implementação no Azure Container Apps com uma rede segura.
- Configurar a disponibilidade e a recuperação do PostgreSQL.
- Conceber pipelines de implementação e portas de controlo para promoção.
- Escalar com base nos limites de recursos medidos.
- Monitorizar implementações e praticar a reversão.

## Empacotar a aplicação stdio

Leia o [Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) e o
[.dockerignore](../../../../11-MCPServerHandsOnLabs/solution/.dockerignore). A compilação utiliza CPython 3.13.17,
instala dependências diretas fixadas num ambiente virtual da etapa de compilação,
e copia apenas o código-fonte necessário à execução para uma imagem final sem privilégios de administrador. Exclui `.env`,
ficheiros de teste, caches e o ambiente virtual local.

A partir de `solution`, numa máquina onde tenha optado por instalar o Docker:

```powershell
docker build --tag zava-mcp:lab .
docker run --rm --interactive --env DATABASE_URL --env ALLOWED_STORES zava-mcp:lab
```

O segundo comando é um processo stdio à espera de um cliente MCP. Não
publica uma porta nem cria um serviço HTTP. Peça a um anfitrião compatível que o inicie
`docker run --rm --interactive` com o encaminhamento de variáveis de ambiente, ou envie-lhe pedidos
através de um cliente de teste. Não utilize um pseudo-TTY, que pode corromper o enquadramento stdio.

A rota para a base de dados tem de estar acessível **a partir do contentor**; o contentor
`localhost` não é o ponto de escuta do PostgreSQL do anfitrião. Utilize uma ligação privada aprovada
e uma configuração TLS adequada. Não exponha uma base de dados partilhada em
todas as interfaces apenas para fazer a ligação do exemplo.

As ferramentas de saúde do/esquema/sales não precisam de credenciais do fornecedor. A pesquisa no contentor
também requer uma credencial Entra aprovada e não interativa ou uma
identidade gerida num anfitrião adequado. A sessão iniciada na CLI do Azure no anfitrião de um programador
não fica automaticamente disponível na imagem. Nunca incorpore credenciais nas camadas.

Compile, execute e analise o contentor no seu ambiente. Um
Dockerfile sintaticamente válido não prova que a imagem de base, os pacotes binários ou a rede do contentor
funcionem em todas as plataformas.

## Conceber uma implementação remota no Container Apps

O Azure Container Apps espera uma carga de trabalho com um ponto de escuta de/entrada; um processo stdio
não é um servidor de rede. Não implemente esta imagem com entrada pública e
a considere um ponto final MCP funcional. **A entrada** é a rota pela qual os pedidos de rede
entram num serviço; um ponto de **escuta** aceita esses pedidos numa porta.

Para o exercício de extensão remota, implemente e teste primeiro o
[limite de autorização HTTP](../02-Security/README.md#design-a-remote-http-authorization-boundary).
Utilize a aplicação oficial do SDK com HTTP Streamable sem estado, na versão atual, e uma identidade com âmbito por pedido. Mantenha os metadados de autorização públicos, conforme exigido, proteja as rotas das ferramentas,
e valide o Host e a Origin na camada adequada. Não utilize afinidade de ligação,
nem/um cookie de sessão ou um inquilino global à instância para transmitir autoridade.
Não utilize afinidade de ligação, um cookie de sessão ou um inquilino global à instância para transmitir autoridade.

Utilizando ferramentas do Azure aprovadas e um modelo de infraestrutura revisto:

1. Selecione a subscrição pretendida,/o grupo de recursos, a região, a rede privada,
   o registo e o orçamento. Reveja as alterações propostas antes de criar recursos.
1. Compile/e analise uma imagem para a extensão HTTP autenticada; registe o respetivo
   digest imutável, a resolução das dependências, a revisão do código-fonte e as evidências do protocolo.
1. Aprovisione o PostgreSQL Flexible Server com conectividade privada e TLS,
   ative uma versão aprovada da extensão pgvector e separe as identidades de aprovisionamento,
   ingestão e execução só de leitura.
1. Configure a identidade gerida para o acesso ao Azure OpenAI e referências a segredos para
   quaisquer credenciais restantes. Não armazene cadeias de ligação no controlo de código-fonte.
1. Configure o ponto de escuta do Container Apps,/a porta de destino, a política de entrada explícita,
   os tempos limite dos pedidos, os limites de recursos e os metadados do servidor de autorização.
1. Implemente num ambiente de teste restrito e execute testes de protocolo, token,
   Origin,/Host, isolamento entre inquilinos, cancelamento e falha de dependências.
1. Promova apenas depois de esses testes passarem; mantenha a configuração da imagem anterior/disponível
   para reversão. Remova os recursos do exercício não utilizados seguindo o processo aprovado.

Estas são tarefas orientadas por um operador, não comandos de aprovisionamento executados nem um
modelo de infraestrutura pronto para produção. Os testes predefinidos do laboratório não criam recursos do Azure nem
implementações faturáveis.

## Dimensionar a escala e a disponibilidade

Dimensione o total de ligações potenciais como **o número de réplicas multiplicado pelo limite máximo do conjunto de ligações,**,
reservando margem para administração, migrações e ingestão. Escale com base no trabalho concorrente medido, na espera pelo conjunto de ligações, na latência e na quota do fornecedor, não
apenas na contagem de CPU. Evite tempestades de novas tentativas após limitação do fornecedor ou failover da base de dados.
apenas na contagem de CPU. Evite tempestades de novas tentativas após limitação do fornecedor ou failover da base de dados.

Ative a alta disponibilidade do PostgreSQL exigida pela organização ((HA),),
a recuperação para um ponto específico no tempo,
a janela de manutenção e a retenção das cópias de segurança. Teste a restauração e o failover no nível de serviço
real; a disponibilidade HA não garante a
correção da aplicação. As transações da aplicação só de leitura continuam a precisar de políticas seguras de
repetição e cancelamento.

## Definir um pipeline de implementação

Utilize CI para instalar,/testar a aplicação, analisar a configuração SQL,/compilar e analisar a
imagem e publicar um artefacto imutável. Mantenha a implementação numa etapa protegida
com aprovação explícita do ambiente, identidade com âmbito restrito e critérios de reversão.
Não disponibilize segredos protegidos a tarefas que executem código não fidedigno.

Após a implementação, monitorize a taxa de erros das ferramentas, a latência p95, a espera pelo conjunto de ligações da base de dados,
a limitação do fornecedor e as recusas de isolamento do armazenamento. Verifique novamente a revisão do protocolo
na entrada efetiva; um teste local do SDK não comprova o comportamento do gateway.

## Exercício

Escreva um registo de aceitação para uma implementação num ambiente de teste: revisão do código-fonte, digest da imagem, definições do serviço, emissor de autenticação,
destinatário,/âmbitos, função da base de dados,/limites de réplicas e de ligações, testes negativos executados, evidências de restauração e responsável pela
reversão. Não descreva a implementação como pronta para produção até que as verificações
exigidas tenham sido concluídas.
exigidas tenham sido concluídas.

Verifique a sua compreensão: a imagem fornecida comunica por stdio e não tem um ponto de escuta
HTTP. Só a entrada pública não a transforma num servidor MCP autenticado.

## Opcional: executar a mesma chamada em duas réplicas reais

[Execute a mesma chamada em duas réplicas reais](two-replicas/README.md) (45–60 min)
inicia dois processos de servidor separados atrás de um proxy de round-robin com um
armazenamento partilhado. Recicla uma réplica a meio da sequência, tenta novamente em segurança com uma
chave de operação, acompanha um único rastreio W3C nas duas réplicas e transforma as contagens medidas
em dados para calcular custos. O modelo do Azure Container Apps é opcional e
tem um limite orçamental; as verificações avaliadas são executadas localmente.

## O que aprendeu

O empacotamento, o serviço de rede, a autenticação e as operações na nuvem são tarefas
distintas. [Anterior: integração com o VS Code](../09-VS-Code/README.md) |
[Seguinte: monitorização](../11-Monitoring/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->