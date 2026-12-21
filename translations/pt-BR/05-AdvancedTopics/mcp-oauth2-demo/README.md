# Saudação MCP protegida por OAuth

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring AI 2.1.0,
e MCP Java SDK 2.2.0. Encontre a versão do Spring Boot em [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**Etapa 3 · Intermediário · Duração estimada: 60–120 minutos**, sem incluir a configuração,
os downloads e o provisionamento na nuvem. Primeiro, conclua [o módulo 02 de segurança](../../02-Security/README.md)
e a [autenticação simples](../../03-GettingStarted/11-simple-auth/README.md).

O OAuth permite que um cliente obtenha um token de acesso para um recurso protegido. Aqui, o
recurso é o endpoint MCP, e o público do token identifica esse
endpoint. Este exemplo usa uma concessão de credenciais do cliente para um programa que age
em nome próprio; ele não demonstra o login de um usuário.
O token de acesso é um JSON Web Token (JWT): um conjunto assinado de declarações, incluindo
seu emissor, o público pretendido e as permissões. Um escopo nomeia uma permissão
solicitada pelo cliente.

O **emissor** é o servidor de autorização que emite o token. Um
**token bearer** é apresentado por um cliente para acessar o recurso pretendido,
portanto, mantenha-o em segredo. Os metadados de recursos protegidos informam ao cliente qual
recurso está protegido e onde encontrar seu servidor de autorização.

> [!WARNING]
> Este é um exemplo didático local de máquina para máquina, não um provedor de identidade
> de produção. Clientes e tokens são armazenados na memória, e as chaves de assinatura mudam
> na inicialização. Nunca implante um segredo de cliente compartilhado ou controlado pelo código-fonte.

## O que você vai aprender

- Emitir um token de acesso usando a concessão de credenciais do cliente do OAuth.
- Descobrir metadados de recursos protegidos usando a RFC 9728.
- Solicitar um token para o recurso MCP usando o `resource` parâmetro da RFC 8707.
- Validar o emissor, o público e o `mcp.access` escopo do JWT nas solicitações MCP.
- Chamar uma ferramenta MCP real usando o SDK oficial e autenticação bearer.

A `hello` ferramenta MCP está disponível em `/mcp`. Não há sessão nem handshake de inicialização
. O SDK fornece metadados por solicitação e cabeçalhos HTTP.

## Configuração

Abra o PowerShell em `05-AdvancedTopics\mcp-oauth2-demo`. Defina
`OAUTH_CLIENT_SECRET` com um valor local exclusivo, sem incluí-lo em arquivos do código-fonte
nem no histórico do shell. Digite o valor quando solicitado:

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` lista as configurações;
o Spring Boot não carrega automaticamente os `.env` arquivos.

```powershell
mvn clean verify
```

Os testes fornecem um segredo local efêmero, iniciam uma porta local aleatória, obtêm
um token e usam o SDK oficial para descobrir e chamar a ferramenta de saudação.
Não são usadas credenciais do Azure nem provedores externos de autorização.
A compilação deve terminar com `BUILD SUCCESS`. Se o Maven ou o Java não for encontrado,
instale as versões listadas acima e reabra o terminal; se a compilação falhar,
leia o primeiro erro do Maven em vez de prosseguir para o comando do servidor.

## Executar localmente

Neste diretório, com `OAUTH_CLIENT_SECRET` definido:

```powershell
mvn spring-boot:run
```

O serviço é vinculado a `127.0.0.1:8081`. O transporte MCP permite apenas cabeçalhos Host e Origin
de loopback. A ausência de um token bearer retorna 401 com um
`WWW-Authenticate` desafio que aponta para os metadados de recursos protegidos:

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

Em outro terminal do PowerShell, defina o mesmo valor local `OAUTH_CLIENT_SECRET`,
e solicite um token sem gravá-lo em um arquivo:

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

O servidor de autorização rejeita indicadores de recurso ausentes ou diferentes.
O servidor de recursos aceita apenas JWTs assinados pela chave desta demonstração, com o
emissor configurado, o recurso MCP como público e o escopo obrigatório.

`OAuthMcpProtocolTest.java` demonstra como anexar o token a cada solicitação do SDK
oficial:

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

Chame `client.discover()`, `client.tools().list()`, depois
`client.tool("hello").arguments(Map.of()).call()`. A saudação é
`Hello from MCP OAuth2 Demo!`; o resultado da ferramenta tem `resultType: "complete"`.
Recursos e prompts estão vazios.

Com o mesmo `$token`em memória, verifique a saudação pelo Inspector:
Esta etapa opcional requer Node.js **26.14.0** e acesso à rede para obter
o pacote Inspector especificado.

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

Informe explicitamente a era do protocolo e mantenha o token fora dos arquivos e do
controle do código-fonte. `--stored-auth-only` impede um login interativo inesperado; este
comando fornece o token bearer diretamente, em vez de usar OAuth pelo navegador.
Espere `Hello from MCP OAuth2 Demo!` em um resultado de ferramenta concluído. Se receber um
401, verifique se o servidor está em execução, se os dois terminais usam o mesmo segredo
e se o token foi solicitado para `http://127.0.0.1:8081/mcp`. Pare o servidor
com Ctrl+C ao terminar.

## Verifique o que você aprendeu

Por que um token de acesso destinado a outra API não basta neste caso? O servidor
verifica se o público do token corresponde ao próprio recurso MCP. O exemplo local
valida esse limite; não estabelece um serviço de identidade de produção.

## Contêiner

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

O contêiner usa Java 25. A porta publicada no host permanece acessível apenas por loopback.
A execução do contêiner é separada dos testes do Maven. Execute-a no terminal
em que `OAUTH_CLIENT_SECRET` ainda está definido e pare-a com Ctrl+C.

Após o exercício local ou opcional com contêiner, limpe as variáveis e a
configuração do ambiente em cada terminal do PowerShell:

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## Login em produção e interativo

Use um servidor de autorização OAuth 2.1 externo para clientes interativos, com
fluxo de código de autorização mais PKCE, verificações do emissor, chaves persistentes, tokens
de curta duração vinculados ao recurso e credenciais gerenciadas. A concessão de
credenciais do cliente deste exemplo não implementa login pelo navegador, PKCE, CIMD ou DCR.
Registro Dinâmico de Clientes (DCR) registra um cliente em um servidor de
autorização. Esta demonstração não repassa tokens do provedor de modelos ao servidor MCP.
O PKCE vincula um código de autorização ao cliente que o solicitou; seu método S256
gera um desafio usando a função hash SHA-256. O CIMD
(Documentos de Metadados do ID do Cliente) descreve um cliente por meio de metadados publicados.
A [lição sobre Entra](../mcp-security-entra/README.md) explica o fluxo interativo
com mais detalhes.

Se alterar o endereço local, configure `DEMO_OAUTH_ISSUER` e
`DEMO_OAUTH_RESOURCE` de forma consistente com a solicitação do token e os metadados, e
revise as listas de permissões HTTP. Não exponha este servidor de autorização em processo
como um serviço de produção. Os fluxos com Entra ID ativo, provedores externos, implantação no Azure
e contêiner continuam sendo validações separadas que dependem de credenciais.

Consulte os [requisitos de autorização atuais](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Próximos passos

**Anterior:** [autenticação simples](../../03-GettingStarted/11-simple-auth/README.md) ·
**Próximo:** [Microsoft Entra ID e autorização MCP](../mcp-security-entra/README.md).
O [design de implantação no Azure](./apimoauth.md) é uma revisão avançada opcional.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->