# Planear uma implementação MCP protegida por OAuth com Azure

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
O Azure Container Apps aloja o contentor; o Azure API Management (APIM) é o
gateway à frente do respetivo endpoint MCP.

**Etapa 5 · Avançado · Estimativa: 60–120 minutos**, sem contar com a configuração, transferências
e aprovisionamento na cloud. Conclua primeiro [o módulo 02 de segurança](../../02-Security/README.md),
a [lição local sobre OAuth](README.md), e [o módulo 09](../../09-CaseStudy/README.md).
O APIM é um gateway que pode autenticar e encaminhar pedidos antes de estes chegarem ao
seu backend; não substitui as verificações de autorização do backend.
A partilha de recursos entre origens (CORS) controla as origens do browser que podem ler
respostas; não substitui a autorização.
O OpenID Connect (OIDC) é uma camada de identidade construída sobre OAuth.

> [!IMPORTANT]
> Este apêndice é uma lista de verificação de conceção de implementação, não uma receita de implementação no Azure
> testada. A demonstração local, sem alterações, não está
> preparada para acesso público. Os testes locais não exercitaram qualquer Container App, política APIM, fornecedor de identidade
> externo ou credenciais de cloud.

## O que vai aprender

- Identificar o recurso MCP público e o emissor do servidor de autorização.
- Descrever as verificações necessárias no gateway e no backend.
- Planear testes de aceitação antes de considerar uma implementação pronta para produção.

## Versões alvo e código-fonte testado

| Componente | Alvo |
|---|---|
| Especificação MCP | 2026-07-28 |
| Java LTS | Temurin 25.0.5.1+2 |
| Maven | 3.9.16 |
| Spring Boot | Consulte [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml) |
| Spring AI | 2.1.0 |
| MCP Java SDK | 2.2.0 |
| MCP Inspector | 2.18.0 |
| Node.js para o Inspector | 26.14.0 |

Comece pelas instruções de [configuração local e do Inspector](README.md). A
implementação propriamente dita, e não um segundo exemplo de configuração, é a referência:

- [Application.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/Application.java) regista
  a ferramenta de saudação e as listas de permissões de Host de loopback e/Origin.
- [SecurityConfiguration.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/SecurityConfiguration.java)
  separa os filtros do servidor de autorização e do servidor de recursos, publica
  metadados de recurso protegido e valida o emissor, a audiência do recurso e o âmbito.
- [application.properties](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/resources/application.properties) define
  o emissor, o recurso e a porta locais.
- [OAuthMcpProtocolTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/OAuthMcpProtocolTest.java)
  testa a emissão local de tokens, os metadados, as chamadas MCP autenticadas e
  os casos de rejeição de transporte.
- [SecurityConfigurationTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/SecurityConfigurationTest.java)
  verifica a configuração do cliente e rejeita emissores e audiências JWT incorretos.

Estes testes não demonstram que um gateway preserva o mesmo comportamento.
Este exercício não fornece uma política APIM pronta para implementação.

## Escolher o recurso e o emissor públicos

O **emissor** identifica o servidor de autorização que assina os tokens.
A **audiência do recurso** identifica a API a que um token pode aceder. Um ID de cliente
identifica a aplicação chamadora; não é a audiência do recurso MCP.

Por exemplo, os valores seguintes são marcadores de posição para a conceção, não endpoints implementados:

| Definição | Exemplo | Consenso necessário |
|---|---|---|
| Recurso MCP público | `https://mcp.example.com/mcp` | Parâmetro do `resource` cliente, audiência JWT, verificação de audiência no APIM e verificação de audiência no backend |
| Emissor do servidor de autorização | `https://login.example.com/tenant` | Metadados do fornecedor, emissor JWT, confiança do APIM e confiança do backend |
| Permissão necessária | `mcp.access` | Permissões do token e regras de autorização do/gateway e do backend |
| Metadados de recurso protegido | Um URL HTTPS público anunciado no desafio MCP | O campo `resource` dos metadados é o recurso MCP público; `authorization_servers` identifica o emissor fidedigno |

Use o URI do recurso MCP público como audiência, mesmo quando o APIM comunica com um
nome de anfitrião privado diferente para o backend. Mantenha estes valores consistentes, em vez de
enfraquecer a validação para aceitar um ID de cliente ou o token de uma API não relacionada.

O exemplo usa uma concessão de credenciais de cliente local, um registo de clientes em memória
e chaves de assinatura geradas no arranque. Alterar `DEMO_OAUTH_ISSUER` ou
`DEMO_OAUTH_RESOURCE` altera os endereços da demonstração; não integra um fornecedor de identidade
externo, não persiste chaves nem configura a confiança de produção.

Para produção, implemente e valide uma integração dedicada com o servidor de autorização,
com rotação de chaves persistente e gestão de credenciais, antes da
implementação. Os clientes interativos requerem o fluxo de código de autorização OAuth 2.1 com
PKCE, validação do emissor da resposta de autorização e os requisitos atuais de registo de clientes,
dando preferência a CIMD em vez de DCR, obsoleto. A demonstração local de máquina para máquina
não implementa esses fluxos interativos. Siga os
[requisitos atuais de autorização MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Preparar o perímetro do Container App

Use uma aplicação de contentor autónoma para este servidor Java personalizado. Alojar um contentor
não adiciona nem atualiza automaticamente a autorização MCP.

1. Compile e verifique o projeto localmente usando o [README](README.md), e depois
   crie a imagem com o [Dockerfile](../../../../05-AdvancedTopics/mcp-oauth2-demo/Dockerfile) num ambiente com Docker. A execução do contentor
   não é abrangida pelos testes Maven locais.
2. Planeie uma porta de destino de entrada de **8081**, para corresponder a este exemplo. A predefinição
   `SERVER_ADDRESS=127.0.0.1` não é acessível através do encaminhamento de portas do contentor.
   A associação dentro do contentor com `SERVER_ADDRESS=0.0.0.0` é necessária para o
   ingresso, mas não torna a aplicação pronta para utilização pública.
3. Mantenha o validador de cabeçalhos do SDK. Substitua as listas de permissões exclusivas do ambiente local por valores
   de Host explícitos e revistos para o backend e o/gateway, e por Origins de browser aprovadas
   para a topologia escolhida. Não remova a validação nem use
   caracteres universais irrestritos para fazer o encaminhamento funcionar. Confie nos cabeçalhos encaminhados apenas a partir do
   gateway que controla.
4. Prefira um backend privado acessível pelo APIM ou restrinja o ingresso do backend à
   rede do gateway pretendido. Não torne o Container App acessível publicamente
   apenas para simplificar a configuração do gateway.
5. Exija HTTPS no perímetro público e valide os certificados TLS do backend.
   Guarde as credenciais em segredos geridos ou no Key Vault, e não em camadas de imagens,
   comandos ou ficheiros de código-fonte.
6. Resolva a persistência de chaves e a integração com o fornecedor antes de adicionar réplicas.
   As chaves de assinatura por processo da demonstração sem alterações não constituem um serviço de identidade partilhado
   e mudam quando o processo é reiniciado.

Para conhecer as opções de alojamento e ingresso suportadas, consulte
[MCP no Container Apps](https://learn.microsoft.com/azure/container-apps/mcp-overview)
e [ingresso do Container Apps](https://learn.microsoft.com/azure/container-apps/ingress-overview).

## Configurar o perímetro do APIM

Use o APIM para proteger e encaminhar o endpoint HTTP MCP existente. Não parta do princípio
de que a ativação de uma funcionalidade MCP gerida atualiza o protocolo do backend.

**Validar nos dois perímetros.** Configure uma política adequada de validação de tokens
para verificar a assinatura fidedigna, o emissor, a expiração, a audiência MCP pública
e a permissão necessária antes de encaminhar pedidos de ferramentas. Corresponda ao formato real da declaração de âmbito ou de permissão de aplicação do fornecedor. Mantenha ativa a validação JWT e
de permissões no backend, mesmo quando o APIM valida o mesmo pedido.
Mantenha ativa a validação JWT e de permissões no backend, mesmo quando o APIM valida o mesmo pedido.

A política `validate-jwt` do APIM pode usar um documento de descoberta OpenID Connect do fornecedor
para localizar as chaves de assinatura. Use os metadados e a configuração de rotação de chaves efetivamente suportados pelo fornecedor.
Esta demonstração não ativa a descoberta OIDC:
não parta do princípio de que `/.well-known/openid-configuration` existe, nem confunda
a descoberta do servidor de autorização com os metadados de recurso protegido MCP.

**Manter a descoberta acessível.** Encaminhe os metadados de recurso protegido sem
exigir o token de acesso que os clientes estão a tentar obter. Preserve o desafio 401 e o respetivo
`WWW-Authenticate` URL. O desafio `resource_metadata` e os metadados têm de conter URLs HTTPS públicos acessíveis, e não endereços de loopback ou
endereços privados do contentor. Se o APIM rejeitar um pedido antes de este chegar
ao backend, a própria resposta 401 do APIM tem de fornecer o desafio de metadados adequado.
Se o APIM rejeitar um pedido antes de este chegar ao backend, a própria resposta 401 do APIM tem de fornecer o desafio de metadados adequado.
Mantenha a descoberta do servidor de autorização e os endpoints de token fora do requisito de
token de acesso à rota de ferramentas MCP; o endpoint de token continua a exigir a
autenticação de cliente do respetivo fornecedor.

A demonstração local combinada constrói o seu desafio de metadados a partir do emissor local,
porque ambas as funções partilham a mesma origem. Separar o servidor de autorização
do recurso MCP exige adaptar essa lógica e testá-la através
do gateway; não basta alterar as propriedades de endereço.

**Preservar o protocolo.** Encaminhe pedidos POST `/mcp`e o corpo JSON, incluindo
o valor `_meta`, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`por pedido, e os
cabeçalhos de negociação de conteúdo obrigatórios. Preserve os erros JSON-RPC e as respostas POST de transmissão em fluxo, sem as substituir por HTML de início de sessão, sem acumular atualizações de progresso até à
conclusão e sem impor um tempo limite inadequado. Não adicione um handshake de arranque,
um cabeçalho de sessão nem um transporte GET retomável. Não partilhe em cache resultados
MCP autenticados entre chamadores.
Não partilhe em cache resultados MCP autenticados entre chamadores.

**Não encaminhe tokens não relacionados.** O mesmo token bearer associado ao recurso MCP
pode atravessar o APIM até ao seu próprio backend MCP, onde é novamente validado.
Isso é encaminhamento pelo gateway para um único recurso lógico, não uma autorização para aceitar
um token emitido para outra API ou retransmiti-lo para um serviço a jusante. Obtenha
credenciais autorizadas separadamente e corretamente destinadas para chamadas a jusante.
Nunca desative a validação do backend nem substitua as verificações de audiência para fazer com que um token seja
aceite.

Consulte [proteger o acesso MCP no APIM](https://learn.microsoft.com/azure/api-management/secure-mcp-servers)
e a [referência da política validate-jwt](https://learn.microsoft.com/azure/api-management/validate-jwt-policy).

## Lista de verificação de aceitação da implementação

Execute estas verificações no gateway público e registe os comandos efetivamente usados
e os respetivos resultados antes de descrever a implementação como funcional:

- Sem token, é devolvido 401 com um desafio acessível de metadados de recurso protegido;
  os metadados identificam o recurso público e o emissor fidedigno.
- Emissor, audiência ou permissões incorretos, tokens expirados e assinaturas inválidas
  são rejeitados tanto pelo APIM como pelo backend. Não existe nenhuma rota alternativa que ignore as verificações.
- Um cliente autorizado que use o protocolo atual descobre o servidor, enumera e chama
  `hello`, e recebe a saudação esperada através do APIM.
- As respostas em bruto mantêm `resultType`; as versões não suportadas são rejeitadas;
  as proteções de/Origin e Host, bem como o comportamento exclusivo de POST, continuam eficazes.
- Quando utilizada, a transmissão em fluxo preserva o progresso e a conclusão. A colocação em cache do gateway,
  o CORS, as políticas de erro e os tempos limite não alteram o contrato MCP.
- Os testes de reinício, rotação de chaves de assinatura e réplicas preservam o comportamento de autorização pretendido
  sem expor tokens nos registos.

Os resultados locais de Java e do Inspector só se aplicam à demonstração local; não
demonstram o comportamento da implementação no Azure. Verifique os recursos, o encaminhamento, as políticas,
a confiança no fornecedor e os custos da implementação do Azure na implementação que configurar.

## Verificação e próximo passo

Se um gateway validar um token, o backend pode prescindir das próprias verificações de audiência e
permissões? Não. Aplique e verifique a autorização nos dois perímetros.
Este apêndice é um exercício de conceção, não uma receita de implementação. Volte ao
[índice de tópicos avançados](../README.md) para escolher outro tópico da Etapa 5.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->