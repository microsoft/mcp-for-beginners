# Autorização do Microsoft Entra ID e do MCP

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Os exercícios locais em Python usam Python **3.13.17**, `mcp` **2.3.0**, e
`azure-identity` **1.27.0**. O
[exemplo em Java](../mcp-oauth2-demo/README.md) usa Java **25.0.5.1+2**,
Spring AI **2.1.0**, e MCP Java SDK **2.2.0**.

**Etapa 3 · Intermediário · Estimativa de 60–120 minutos**, sem contar a configuração,
os downloads e o provisionamento na nuvem. Primeiro, conclua [Módulo 02 de segurança](../../02-Security/README.md),
[autenticação simples](../../03-GettingStarted/11-simple-auth/README.md),
e a [lição local sobre OAuth](../mcp-oauth2-demo/README.md).

O Microsoft Entra ID é um provedor de identidade. Ele emite tokens que um servidor MCP configurado separadamente
pode validar; registrar um aplicativo, por si só, não
protege um endpoint.

O fluxo abaixo usa estes termos:

| Termo | Significado |
| --- | --- |
| Emissor | O servidor de autorização que emitiu um token |
| Público-alvo | O recurso ao qual o token se destina |
| Escopo ou função | Uma permissão solicitada ou concedida para uma operação |
| JWT | Um JSON Web Token que contém declarações assinadas, como emissor e público-alvo |
| OIDC | OpenID Connect, uma camada de identidade criada sobre o OAuth |
| SSRF | Falsificação de solicitação do lado do servidor, em que um servidor é induzido a buscar um destino não pretendido |
| PKCE | Proof Key for Code Exchange, que vincula um código de autorização ao cliente que o solicitou |
| CIMD | Documentos de metadados de ID do cliente, uma forma de publicar informações de registro do cliente |
| DCR | Registro dinâmico de cliente, um mecanismo de registro obsoleto na especificação MCP atual |

## Objetivos de aprendizagem

- Diferenciar clientes OAuth públicos e confidenciais de servidores MCP.
- Planejar registros do Entra para um recurso MCP remoto.
- Validar o público-alvo, o emissor, os escopos e as funções de aplicativo em cada operação.
- Separar a autorização do MCP das credenciais do Foundry usadas em recursos subsequentes.
- Testar os limites de autorização locais antes de uma implantação que dependa de credenciais.

## Funções e fluxo

O servidor MCP é um recurso protegido. O cliente MCP obtém um token de acesso
para esse recurso. O Entra ID é o provedor externo de identidade e
autorização; o modelo não é nenhum desses componentes.

Um aplicativo para desktop ou navegador geralmente é um **cliente público**, independentemente de o
servidor MCP ser local ou remoto. Ele não pode armazenar um segredo de cliente com segurança.
Um daemon com credenciais protegidas é um **cliente confidencial**. A localização do servidor
por si só não determina o tipo de cliente.

Para um cliente HTTP interativo:

1. Leia o desafio 401 do servidor e os metadados de recurso protegido da RFC 9728.
2. Descubra o servidor de autorização selecionado por meio dos metadados OAuth/OIDC validados.
3. Use um cliente pré-registrado ou CIMD quando o provedor oferecer suporte.
4. Solicite o código de autorização com PKCE S256, proteção de estado e o indicador
   RFC 8707 `resource` para este recurso MCP.
5. Antes de trocar o código, compare qualquer resposta de autorização presente
   `iss` exatamente com o emissor registrado. Se os metadados anunciarem suporte a emissor,
   rejeite também a ausência de `iss` .
6. Inclua o mesmo indicador de recurso na solicitação do token.
7. Envie o token de acesso vinculado ao público-alvo em cada solicitação HTTP do MCP.

Não normalize o emissor de uma resposta de autorização antes da comparação.
Armazene as credenciais associadas ao servidor de autorização emissor, não apenas ao
nome de exibição do servidor. O DCR está obsoleto; se for mantido por compatibilidade,
use o correto `application_type` e o registro vinculado ao emissor.

Os registros de aplicativos do Entra e os parâmetros de token compatíveis dependem do seu
locatário e do fluxo selecionado. Valide a integração em relação às orientações atuais do
Entra e do MCP; não declare conformidade com o protocolo apenas porque um token
OAuth genérico do tipo bearer funciona.

## Configure deliberadamente um recurso remoto

Registre um aplicativo de recurso e exponha permissões delegadas
com escopo restrito e/ou funções de aplicativo. Registre o cliente separadamente com o tipo
público/ou confidencial apropriado e URIs de redirecionamento exatas. Use um emissor confiável específico do
locatário, a menos que você tenha implementado e
testado explicitamente uma política de confiança multilocatário.

O servidor de recursos precisa validar a assinatura JWT usando as chaves confiáveis do emissor,
o emissor, o público-alvo esperado, as declarações de tempo e os escopos ou funções
exigidos por cada ferramenta. Aceitar qualquer token de um locatário conhecido é
insuficiente. Armazene as chaves em cache com segurança e ofereça suporte à rotação; não desative a validação da assinatura
nem do tempo de vida quando a recuperação dos metadados falhar.

Publique metadados corretos de recurso protegido e um desafio útil por meio do
seu aplicativo MCP ou gateway. Um registro de aplicativo do Entra, por si só,
não publica metadados da RFC 9728 para seu endpoint MCP.

## Controles de transporte e de aplicativo

Disponibilize endpoints remotos por HTTPS. Para HTTP local, vincule-se a `127.0.0.1` e
valide Host e Origin usando listas de permissões explícitas para reduzir o risco de rebinding de DNS. Trate a busca de metadados OAuth
CIMD como um limite contra SSRF, incluindo verificações de/redirecionamento e nova resolução de DNS.
Não encaminhe um token recebido do Foundry ou do Graph para o MCP, nem envie um token MCP

inalterado a um recurso subsequente. Obtenha uma credencial autorizada separada para o recurso
subsequente. Se atuar como proxy OAuth, aplique o consentimento do usuário por cliente
antes do fluxo upstream; um cookie de consentimento upstream existente não é suficiente.
O MCP não mantém estado: os metadados do cliente não são uma identidade. Quando um aplicativo armazena

estado entre solicitações, vincule o acesso ao chamador validado e reavalie
a autorização a cada uso. A
lista de verificação de segurança [da Etapa 5](../mcp-security/README.md)
explora com mais detalhes identificadores e solicitações com várias viagens de ida e volta.

## Pratique os limites de autorização

Use a [saudação MCP protegida por OAuth](../mcp-oauth2-demo/README.md) para aprender sobre metadados,
tokens vinculados ao recurso e aplicação do/público-alvo do emissor, além de chamadas modernas de ferramentas.
O servidor de autorização em processo é um recurso local de máquina para máquina,
**não o Entra ID**, e não implementa PKCE no navegador nem CIMD.

A [ponte do Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
usa `DefaultAzureCredential` para a conexão separada com a nuvem e um
cliente MCP moderno oficial para um subprocesso local. Os testes simulam o Foundry
e exercitam os limites de aprovação e limpeza sem credenciais.

O exercício local não abrange entrada ao vivo no Entra, consentimento do locatário, descoberta de
servidor de autorização externo nem implantação no Azure. Isso exige um
locatário e recursos configurados. Conclua esses testes antes de descrever uma
implantação como protegida pelo Entra ID.

## Exercício

Documente o emissor pretendido, o URI do recurso MCP,/o público-alvo, os escopos delegados ou
as funções de aplicativo, o URI de redirecionamento e o tipo de cliente. Teste emissor incorreto, público-alvo incorreto, token expirado, escopo ausente, metadados alterados e consentimento negado.
Nunca cole tokens reais em código-fonte, notebooks, dados de teste ou textos de problemas.
Para uma verificação local, consulte novamente o

exemplo de OAuth `mvn clean verify` comando.
Os testes devem terminar com `BUILD SUCCESS` e demonstrar autorização vinculada ao recurso
sem um locatário do Entra. Se uma verificação local falhar, consulte o erro do Maven
e as etapas de solução de problemas da lição de OAuth antes de continuar.

## Verifique sua compreensão

Um token válido do seu locatário autoriza automaticamente todas as ferramentas MCP?
Não. O servidor também precisa validar o público-alvo pretendido e verificar os escopos
ou funções exigidos por cada operação. O exercício local não verifica uma
implantação ativa do Entra.

## Referências

- [Autorização do MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Práticas recomendadas de segurança do MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Plataforma de identidade da Microsoft](https://learn.microsoft.com/entra/identity-platform/)
- [Autenticação do Entra no Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/configure-entra-id)

## O que vem a seguir

**Anterior:** [OAuth](../mcp-oauth2-demo/README.md) ·
**Próximo:** [testando implementações MCP](../../03-GettingStarted/08-testing/README.md),
e depois a implantação.
Consulte novamente [integração de agentes do Foundry](../mcp-foundry-agent-integration/README.md)
na Etapa 5.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->