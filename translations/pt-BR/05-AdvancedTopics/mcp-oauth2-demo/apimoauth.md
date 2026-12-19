# Planeje uma implantação de MCP protegida por OAuth com Azure

Esta lição tem como alvo [a especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
O Azure Container Apps hospeda o contêiner; o Azure API Management (APIM) é o
gateway à frente do endpoint MCP.

**Etapa 5 · Avançado · Estimativa de 60 a 120 minutos**, sem contar configuração, downloads
e provisionamento na nuvem. Primeiro, conclua [o Módulo 02 de segurança](../../02-Security/README.md),
a [lição local de OAuth](README.md), e o [Módulo 09](../../09-CaseStudy/README.md).
O APIM é um gateway que pode autenticar e encaminhar solicitações antes que elas cheguem ao
backend; ele não substitui as verificações de autorização do backend.
O compartilhamento de recursos entre origens (CORS) controla quais origens de navegador podem ler
as respostas; não substitui a autorização.
O OpenID Connect (OIDC) é uma camada de identidade baseada em OAuth.

> [!IMPORTANT]
> Este apêndice é uma lista de verificação de projeto de implantação, não uma receita de implantação no Azure
> testada. A demonstração local, sem modificações, não está
> pronta para acesso público. Os testes locais não exercitaram nenhum Container App, política do APIM, provedor de identidade externo
> ou credencial da nuvem.

## O que você aprenderá

- Identificar o recurso MCP público e o emissor do servidor de autorização.
- Descrever as verificações necessárias no gateway e no backend.
- Planejar testes de aceitação antes de considerar uma implantação pronta para produção.

## Versões-alvo e código-fonte testado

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
implementação real, em vez de um segundo exemplo de configuração, é a referência:

- [Application.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/Application.java) registra
  a ferramenta de saudação e as listas de permissões locais para Host/e Origin.
- [SecurityConfiguration.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/SecurityConfiguration.java)
  separa os filtros do servidor de autorização e do servidor de recursos, publica
  metadados de recurso protegido e valida o emissor, o público do recurso e o escopo.
- [application.properties](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/resources/application.properties) define
  o emissor local, o recurso e a porta.
- [OAuthMcpProtocolTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/OAuthMcpProtocolTest.java)
  exercita a emissão local de tokens, os metadados, as chamadas MCP autenticadas e
  os casos de rejeição de transporte.
- [SecurityConfigurationTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/SecurityConfigurationTest.java)
  verifica a configuração do cliente e rejeita emissores e públicos incorretos de JWT.

Esses testes não comprovam que um gateway preserve o mesmo comportamento.
Este exercício não fornece uma política do APIM pronta para implantação.

## Escolha o recurso público e o emissor

O **emissor** identifica o servidor de autorização que assina os tokens.
O **público do recurso** identifica a API que um token pode acessar. Um ID de cliente
identifica o aplicativo que faz a chamada; não é o público do recurso MCP.

Por exemplo, os itens a seguir são valores de referência de projeto, não endpoints implantados:

| Configuração | Exemplo | Acordo necessário |
|---|---|---|
| Recurso MCP público | `https://mcp.example.com/mcp` | Parâmetro do `resource` cliente, público do JWT, verificação de público do APIM e verificação de público do backend |
| Emissor do servidor de autorização | `https://login.example.com/tenant` | Metadados do provedor, emissor do JWT, confiança do APIM e confiança do backend |
| Permissão necessária | `mcp.access` | Permissões do token e regras de autorização do/gateway e do backend |
| Metadados do recurso protegido | Uma URL HTTPS pública anunciada no desafio MCP | A propriedade `resource` dos metadados é o recurso MCP público; `authorization_servers` indica o emissor confiável |

Use o URI do recurso MCP público como público, mesmo quando o APIM se conecta a um
nome de host privado diferente no backend. Mantenha esses valores consistentes, em vez de
enfraquecer a validação para aceitar um ID de cliente ou o token de uma API não relacionada.

O exemplo usa uma concessão de credenciais do cliente local, um registro de cliente em memória
e chaves de assinatura geradas na inicialização. Alterar `DEMO_OAUTH_ISSUER` ou
`DEMO_OAUTH_RESOURCE` altera os endereços da demonstração; isso não integra um provedor de identidade externo,
não persiste chaves nem configura confiança de produção.

Para produção, implemente e valide uma integração dedicada com o servidor de autorização,
com rotação persistente de chaves e gerenciamento de credenciais, antes da
implantação. Clientes interativos exigem o fluxo de código de autorização do OAuth 2.1 com
PKCE, validação do emissor da resposta de autorização e requisitos atuais de registro de cliente,
com preferência por CIMD em vez de DCR obsoleto. A demonstração local de comunicação máquina a máquina
não implementa esses fluxos interativos. Siga os
[requisitos atuais de autorização do MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Prepare os limites do Container App

Use um aplicativo de contêiner independente para este servidor Java personalizado. Hospedar um contêiner
não adiciona nem atualiza automaticamente a autorização MCP.

1. Compile e verifique o projeto localmente usando o [README](README.md)e, em seguida,
   compile usando o [Dockerfile](../../../../05-AdvancedTopics/mcp-oauth2-demo/Dockerfile) em um ambiente com Docker. A execução do contêiner
   não é coberta pelos testes locais do Maven.
2. Planeje uma porta de destino de entrada **8081**, que corresponda a esta amostra. O valor padrão
   `SERVER_ADDRESS=127.0.0.1` não pode ser acessado pelo encaminhamento de portas do contêiner.
   Vincular-se dentro do contêiner usando `SERVER_ADDRESS=0.0.0.0` é necessário para a
   entrada, mas não deixa o aplicativo pronto para uso público.
3. Mantenha o validador de cabeçalho do SDK. Substitua as listas de permissões locais por valores
   de backend/e de Host do gateway explicitamente aprovados, além de origens de navegador permitidas,
   revisadas, para a topologia escolhida. Não remova a validação nem use curingas
   irrestritos para fazer o roteamento funcionar. Confie nos cabeçalhos encaminhados somente do
   gateway que você controla.
4. Prefira um backend privado acessível pelo APIM ou restrinja a entrada do backend à
   rede do gateway pretendido. Não deixe o Container App acessível publicamente
   apenas para simplificar a configuração do gateway.
5. Exija HTTPS no limite público e valide os certificados TLS do backend.
   Armazene credenciais em segredos gerenciados ou no Key Vault, não em camadas de imagem,
   comandos ou arquivos de origem.
6. Resolva a persistência de chaves e a integração com o provedor antes de adicionar réplicas.
   As chaves de assinatura por processo da demonstração, sem modificações, não constituem um serviço de identidade compartilhado
   e mudam quando o processo é reiniciado.

Para conhecer as opções de hospedagem e entrada com suporte, consulte
[MCP no Container Apps](https://learn.microsoft.com/azure/container-apps/mcp-overview)
e [entrada do Container Apps](https://learn.microsoft.com/azure/container-apps/ingress-overview).

## Configure o limite do APIM

Use o APIM para proteger e encaminhar o endpoint HTTP MCP existente. Não presuma
que ativar um recurso MCP gerenciado atualize o protocolo do backend.

**Valide nos dois limites.** Configure uma
política adequada de validação de tokens para verificar a assinatura confiável, o emissor, a expiração, o público do MCP público
e a permissão necessária antes de encaminhar solicitações de ferramentas. Corresponda ao formato real da declaração de escopo ou permissão de aplicativo do
provedor. Mantenha habilitada a validação de JWT e de permissões do backend,
mesmo quando o APIM validar a mesma solicitação.

A `validate-jwt` política do APIM pode usar um documento de descoberta do OpenID Connect do provedor
para localizar as chaves de assinatura. Use os metadados e a configuração de rotação de chaves compatíveis com o provedor real.
Esta demonstração não habilita a descoberta OIDC:
não presuma que `/.well-known/openid-configuration` exista e não confunda a
descoberta do servidor de autorização com os metadados de recurso protegido do MCP.

**Mantenha a descoberta acessível.** Encaminhe os metadados do recurso protegido sem
exigir o token de acesso que os clientes estão tentando obter. Preserve o desafio 401
`WWW-Authenticate` e sua `resource_metadata` URL. O desafio
e os metadados devem conter URLs HTTPS públicas acessíveis, não endereços de loopback ou
privados do contêiner. Se o APIM rejeitar uma solicitação antes que ela chegue
ao backend, o próprio 401 do APIM deve fornecer o desafio de metadados apropriado.
Mantenha a descoberta do servidor de autorização e os endpoints de token fora da rota de ferramentas MCP
que exige token de acesso; o endpoint de token ainda exige a autenticação de cliente
do provedor.

A demonstração local combinada cria seu desafio de metadados usando o emissor local
porque ambas as funções compartilham uma origem. Separar o servidor de autorização
do recurso MCP exige adaptar essa lógica e testá-la pelo
gateway; alterar apenas as propriedades de endereço não é suficiente.

**Preserve o protocolo.** Encaminhe POST `/mcp`, o corpo JSON, incluindo
os campos por solicitação `_meta`, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, e os cabeçalhos de
negociação de conteúdo necessários. Preserve os erros JSON-RPC e as respostas POST de streaming sem substituir por HTML de login, armazenar em buffer o progresso até
a conclusão ou impor um tempo limite inadequado. Não adicione handshake de inicialização,
cabeçalho de sessão nem transporte GET retomável. Não use cache compartilhado para resultados
MCP autenticados entre diferentes chamadores.
Não encaminhe tokens não relacionados

**O mesmo token.** bearer vinculado ao recurso MCP pode passar pelo APIM até seu próprio backend MCP, onde será validado novamente.
Isso é encaminhamento pelo gateway para um único recurso lógico, não permissão para aceitar
um token emitido para outra API ou retransmiti-lo a um serviço downstream. Obtenha
credenciais autorizadas separadamente e destinadas corretamente para chamadas downstream.
Nunca desabilite a validação do backend nem substitua as verificações de público para fazer um token
ser aceito.
Consulte

como proteger o acesso MCP no APIM [e a](https://learn.microsoft.com/azure/api-management/secure-mcp-servers)
referência da política validate-jwt [Lista de verificação de aceitação da implantação](https://learn.microsoft.com/azure/api-management/validate-jwt-policy).

## Execute estas verificações no gateway público e registre os comandos reais

e as saídas antes de descrever a implantação como funcional:
A ausência de token retorna 401 com um desafio acessível de metadados do recurso protegido;

- os metadados identificam o recurso público e o emissor confiável.
  Emissores, públicos e permissões incorretos, tokens expirados e assinaturas inválidas
- são rejeitados tanto pelo APIM quanto pelo backend. Nenhuma rota alternativa ignora as verificações.
  Um cliente autorizado que use o protocolo atual descobre o servidor, lista e chama
- , e recebe a saudação esperada pelo APIM.
  `hello`As respostas brutas mantêm
- ; versões não compatíveis são rejeitadas; `resultType`as proteções de
  Origin/e Host, bem como o comportamento exclusivo de POST, continuam eficazes.
- O streaming, quando usado, preserva o progresso e a conclusão. O cache do gateway,
  CORS, as políticas de erro e os tempos limite não alteram o contrato MCP.
- Os testes de reinicialização, rotação de chaves de assinatura e réplicas preservam o comportamento de
  autorização pretendido sem expor tokens nos logs.

Os resultados locais de Java e do Inspector aplicam-se somente à amostra local; não
comprovam o comportamento da implantação no Azure. Verifique os recursos do Azure, o roteamento, as políticas,
a confiança no provedor e os custos de implantação em relação à sua própria implantação configurada.

## Verificação e próxima etapa

Se um gateway valida um token, o backend pode ignorar as próprias verificações de público e
permissão? Não. Aplique e verifique a autorização nos dois limites.
Este apêndice é um exercício de projeto, não uma receita de implantação. Volte ao
[índice de tópicos avançados](../README.md) para escolher outro tópico da Etapa 5.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->