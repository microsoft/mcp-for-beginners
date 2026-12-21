# Autorização do Microsoft Entra ID e do MCP

Esta lição tem como alvo a [especificação do MCP de 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Os exercícios locais em Python utilizam Python **3.13.17**, `mcp` **2.3.0**, e
`azure-identity` **1.27.0**. O exemplo protegido
[em Java](../mcp-oauth2-demo/README.md) utiliza Java **25.0.5.1+2**,
Spring AI **2.1.0**, e o MCP Java SDK **2.2.0**.

**Etapa 3 · Intermédia · Duração estimada: 60–120 minutos**, sem incluir a configuração,
as transferências e o aprovisionamento na cloud. Conclua primeiro [o módulo de segurança 02](../../02-Security/README.md),
[a autenticação simples](../../03-GettingStarted/11-simple-auth/README.md),
e a [lição de OAuth local](../mcp-oauth2-demo/README.md).

O Microsoft Entra ID é um fornecedor de identidade. Emite tokens que um servidor MCP configurado separadamente
pode validar; o simples registo de uma aplicação não
protege um ponto final.

O fluxo abaixo utiliza estes termos:

| Termo | Significado |
| --- | --- |
| Emissor | O servidor de autorização que emitiu um token |
| Público-alvo | O recurso a que o token se destina |
| Âmbito ou função | Uma permissão pedida ou concedida para uma operação |
| JWT | Um JSON Web Token que contém declarações assinadas, como o emissor e o público-alvo |
| OIDC | OpenID Connect, uma camada de identidade criada sobre OAuth |
| SSRF | Falsificação de pedidos do lado do servidor, em que se induz um servidor a obter um destino não pretendido |
| PKCE | Proof Key for Code Exchange, que associa um código de autorização ao cliente que o pediu |
| CIMD | Client ID Metadata Documents, uma forma de publicar informações de registo do cliente |
| DCR | Dynamic Client Registration, um mecanismo de registo descontinuado na especificação MCP atual |

## Objetivos de aprendizagem

- Distinguir clientes OAuth públicos e confidenciais dos servidores MCP.
- Planear registos do Entra para um recurso MCP remoto.
- Validar o público-alvo, o emissor, os âmbitos e as funções de aplicação em cada operação.
- Separar a autorização MCP das credenciais do Foundry para serviços a jusante.
- Testar os limites de autorização locais antes de uma implementação que dependa de credenciais.

## Funções e fluxo

O servidor MCP é um recurso protegido. O cliente MCP obtém um token de acesso
para esse recurso. O Entra ID é o fornecedor externo de identidade e
autorização; o modelo não é nenhum destes componentes.

Uma aplicação de ambiente de trabalho ou de browser é geralmente um **cliente público**, quer o seu
servidor MCP seja local ou remoto. Não pode armazenar um segredo de cliente em segurança.
Um daemon com credenciais protegidas é um **cliente confidencial**. A localização do servidor
por si só não determina o tipo de cliente.

Para um cliente HTTP interativo:

1. Leia o desafio 401 do servidor e os metadados de recursos protegidos da RFC 9728.
2. Descubra o servidor de autorização selecionado através de metadados OAuth/OIDC validados.
3. Utilize um cliente pré-registado ou CIMD, se o fornecedor o suportar.
4. Peça o código de autorização com PKCE S256, proteção de estado e o indicador
   RFC 8707 `resource` para este recurso MCP.
5. Antes de resgatar o código, compare qualquer resposta de autorização presente
   `iss` exatamente com o emissor registado. Se os metadados anunciarem suporte para o emissor, rejeite uma resposta em falta
   também. `iss` Inclua o mesmo indicador de recurso no pedido do token.
6. Envie o token de acesso associado ao público-alvo em todos os pedidos HTTP MCP.
7. Não normalize o emissor de uma resposta de autorização antes de o comparar.

Guarde as credenciais associadas ao servidor de autorização emissor, e não apenas ao
nome apresentado do servidor. A DCR está descontinuada; se a mantiver por compatibilidade,
utilize o
registo correto e associado ao emissor. `application_type` Os registos de aplicações Entra e os parâmetros de token suportados dependem do seu

inquilino e do fluxo selecionado. Valide a integração de acordo com as orientações atuais do
Entra e do MCP; não afirme conformidade com o protocolo só porque um
token bearer OAuth genérico funciona.
Configure deliberadamente um recurso remoto

## Registe uma aplicação de recurso e exponha permissões delegadas

com âmbito restrito e
ou funções de aplicação. Registe o cliente separadamente com o tipo/público ou
confidencial adequado e URIs de redirecionamento exatos. Utilize um/emissor fidedigno específico do inquilino, a menos que tenha implementado e
testado explicitamente uma política de confiança para vários inquilinos.
O servidor de recursos tem de validar a assinatura JWT com as chaves fidedignas do emissor, o

emissor, o público-alvo esperado, as declarações temporais e os âmbitos ou funções
necessários para cada ferramenta. Aceitar qualquer token de um inquilino conhecido é
insuficiente. Armazene as chaves em cache de forma segura e suporte a rotação; não desative a validação
da assinatura ou do prazo de validade se a obtenção de metadados falhar.
Publique metadados corretos de recursos protegidos e um desafio útil através

da sua aplicação MCP ou gateway. O registo de uma aplicação Entra, por si só,
não publica metadados RFC 9728 para o seu ponto final MCP.
Controlos de transporte e da aplicação

## Disponibilize os pontos finais remotos por HTTPS. Para HTTP local, associe-se a

e `127.0.0.1` valide Host e Origin face a listas de permissões explícitas para mitigar o reencaminhamento de DNS. Trate a obtenção de metadados OAuth
CIMD como um limite de SSRF, incluindo
verificações de redirecionamento e de nova resolução de DNS./Não reencaminhe para o MCP um token recebido do Foundry ou do Graph, nem envie um token MCP
inalterado para um recurso a jusante. Obtenha uma credencial a jusante autorizada separadamente.

Se atuar como proxy OAuth, imponha o consentimento do utilizador por cliente
antes do fluxo a montante; a existência de um cookie de consentimento a montante não é suficiente.
O MCP não tem estado: os metadados do cliente não constituem uma identidade. Quando uma aplicação armazena
estado entre pedidos, associe o acesso ao chamador validado e volte a verificar

a autorização em cada utilização. A lista de verificação de segurança da Etapa 5
analisa em mais detalhe os identificadores e os pedidos com várias rondas.
Pratique os limites de autorização [Utilize a](../mcp-security/README.md)
para aprender sobre metadados,

## tokens associados a recursos, imposição do emissor

e do público-alvo, e chamadas modernas a ferramentas. [O respetivo servidor de autorização no processo é uma infraestrutura de teste local entre máquinas,](../mcp-oauth2-demo/README.md) não o Entra ID
e não implementa PKCE no browser nem CIMD./A
ponte do Foundry
**utiliza**, para a ligação separada à cloud e um

cliente MCP moderno oficial para um subprocesso local. Os respetivos testes simulam o Foundry [e testam os limites de aprovação e limpeza sem credenciais.](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
O exercício local não abrange o início de sessão ativo no Entra, o consentimento do inquilino, `DefaultAzureCredential` a descoberta de servidores de autorização externos ou a implementação no Azure. Estes requisitos implicam um
inquilino e recursos configurados. Conclua esses testes antes de descrever uma
implementação como protegida pelo Entra ID.

Exercício
Documente o emissor pretendido, o URI do recurso MCP, o público-alvo,
os âmbitos delegados ou as
funções de aplicação, o URI de redirecionamento e o tipo de cliente. Teste o emissor incorreto, o público-alvo incorreto, o token expirado, o âmbito em falta, os metadados alterados e o consentimento recusado.

## Nunca cole tokens reais no código-fonte, em blocos de notas, em dados de teste ou no texto de problemas.

Para uma verificação local, reveja novamente o/comando do exemplo OAuth.
Os respetivos testes devem terminar com
e demonstrar uma
autorização associada a recursos sem um inquilino Entra. Se uma verificação local falhar, utilize o erro do Maven

e os passos de resolução de problemas da lição de OAuth antes de continuar. `mvn clean verify` Verifique a sua compreensão
Um token válido do seu inquilino autoriza automaticamente todas as ferramentas MCP? `BUILD SUCCESS` Não. O servidor também tem de validar o público-alvo pretendido e verificar os âmbitos
ou as funções necessárias para cada operação. O exercício local não verifica uma
implementação Entra ativa.

## Referências

Autorização MCP
Melhores práticas de segurança do MCP
Plataforma de identidade da Microsoft
Autenticação Entra do Foundry

## O que se segue

- [Anterior](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [OAuth](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Seguinte](https://learn.microsoft.com/entra/identity-platform/)
- [testar implementações MCP](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/configure-entra-id)

## e, em seguida, a implementação.

**Reveja novamente a:** [integração de agentes do Foundry](../mcp-oauth2-demo/README.md) ·
**na Etapa 5.:** [What’s next](../../03-GettingStarted/08-testing/README.md),
Previous
OAuth [testing MCP implementations](../mcp-foundry-agent-integration/README.md)
then deployment.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->