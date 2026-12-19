# Saudação MCP protegida por OAuth

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Utilize Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring AI 2.1.0,
e o SDK Java MCP 2.2.0. Consulte a versão do Spring Boot em [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**Etapa 3 · Intermédio · Duração estimada: 60–120 minutos**, sem contar a configuração,
as transferências e o aprovisionamento na cloud. Conclua primeiro [o módulo 02 de segurança](../../02-Security/README.md)
e [a autenticação simples](../../03-GettingStarted/11-simple-auth/README.md).

O OAuth permite que um cliente obtenha um token de acesso para um recurso protegido. Aqui, o
recurso é o ponto final MCP, e a audiência do token identifica esse
ponto final. Este exemplo utiliza uma concessão de credenciais do cliente para um programa que atua
em nome próprio; não demonstra o início de sessão de um utilizador.
O token de acesso é um JSON Web Token (JWT): um conjunto assinado de declarações, incluindo
o emissor, a audiência prevista e as permissões. Um âmbito designa uma permissão
solicitada pelo cliente.

O **emissor** é o servidor de autorização que emite o token. Um
**token bearer** é apresentado por um cliente para aceder ao recurso a que se destina,
por isso mantenha-o secreto. Os metadados do recurso protegido indicam ao cliente que
o recurso está protegido e onde encontrar o respetivo servidor de autorização.

> [!WARNING]
> Este é um exemplo educativo local de comunicação entre máquinas, não um fornecedor de identidade
> de produção. Os clientes e os tokens são armazenados em memória, e as chaves de assinatura mudam
> no arranque. Nunca implemente um segredo de cliente partilhado ou sob controlo de versões.

## O que irá aprender

- Emitir um token de acesso com a concessão de credenciais do cliente OAuth.
- Descobrir os metadados do recurso protegido utilizando a RFC 9728.
- Solicitar um token para o recurso MCP utilizando o parâmetro da `resource` RFC 8707.
- Validar o emissor, a audiência e o `mcp.access` âmbito do JWT nos pedidos MCP.
- Invocar uma ferramenta MCP real utilizando o SDK oficial e autenticação bearer.

A `hello` ferramenta MCP está disponível em `/mcp`. Não existe sessão nem handshake de arranque
. O SDK fornece metadados por pedido e cabeçalhos HTTP.

## Configuração

Abra o PowerShell em `05-AdvancedTopics\mcp-oauth2-demo`. Defina
`OAUTH_CLIENT_SECRET` com um valor local exclusivo, sem o incluir nos ficheiros de código-fonte
nem no histórico da shell. Introduza o valor quando solicitado:

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` apresenta as definições;
O Spring Boot não carrega automaticamente os ficheiros `.env` .

```powershell
mvn clean verify
```

Os testes fornecem um segredo local efémero, iniciam uma porta local aleatória, obtêm
um token e utilizam o SDK oficial para descobrir e invocar a ferramenta de saudação.
Não são utilizadas credenciais do Azure nem fornecedores de autorização externos.
A compilação deverá terminar com `BUILD SUCCESS`. Se o Maven ou o Java não forem encontrados,
instale as versões indicadas acima e volte a abrir o terminal; se a compilação falhar,
leia o primeiro erro do Maven em vez de avançar para o comando do servidor.

## Executar localmente

A partir deste diretório, com `OAUTH_CLIENT_SECRET` definido:

```powershell
mvn spring-boot:run
```

O serviço está associado a `127.0.0.1:8081`. O transporte MCP permite apenas cabeçalhos Host e Origin
de loopback. A ausência de um token bearer devolve 401 com um
`WWW-Authenticate` desafio que inclui uma ligação aos metadados do recurso protegido:

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

Noutro terminal do PowerShell, defina o mesmo valor local `OAUTH_CLIENT_SECRET`,
e, em seguida, solicite um token sem o escrever num ficheiro:

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

O servidor de autorização rejeita indicadores de recurso ausentes ou diferentes.
O servidor de recursos aceita apenas JWT assinados com a chave desta demonstração, com o
emissor configurado, o recurso MCP como audiência e o âmbito obrigatório.

`OAuthMcpProtocolTest.java` demonstra como anexar o token a cada pedido do
SDK oficial:

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

Invoque `client.discover()`, `client.tools().list()`, e depois
`client.tool("hello").arguments(Map.of()).call()`. A saudação é
`Hello from MCP OAuth2 Demo!`; o resultado da ferramenta tem `resultType: "complete"`.
Os recursos e os pedidos são vazios.

Com o mesmo valor em memória `$token`, verifique a saudação através do Inspector:
Este passo opcional requer o Node.js **26.14.0** e acesso à rede para obter
o pacote Inspector especificado.

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

Indique explicitamente a versão do protocolo e mantenha o token fora dos ficheiros e do controlo
de versões. `--stored-auth-only` impede um início de sessão interativo inesperado; este
comando fornece diretamente o token bearer em vez de utilizar o OAuth do browser.
Espere obter `Hello from MCP OAuth2 Demo!` num resultado de ferramenta concluído. Se receber um
401, verifique se o servidor está em execução, se ambos os terminais utilizam o mesmo segredo
e se o token foi solicitado para `http://127.0.0.1:8081/mcp`. Quando terminar, pare o servidor
com Ctrl+C.

## Verifique o que aprendeu

Porque não basta aqui um token de acesso destinado a outra API? O servidor
verifica a audiência do token em relação ao seu próprio recurso MCP. O exemplo local
valida esse limite; não estabelece um serviço de identidade de produção.

## Contentor

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

O contentor utiliza Java 25. A porta publicada no anfitrião permanece limitada ao loopback.
A execução do contentor é independente dos testes Maven. Execute-a no terminal
onde `OAUTH_CLIENT_SECRET` continua definido e pare-a com Ctrl+C.

Depois do exercício local ou opcional com o contentor, limpe as variáveis e a
definição do ambiente em cada terminal do PowerShell:

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## Início de sessão em produção e interativo

Utilize um servidor de autorização OAuth 2.1 externo para clientes interativos, com
fluxo de código de autorização com PKCE, verificações do emissor, chaves persistentes,
tokens de curta duração vinculados ao recurso e credenciais geridas. A concessão de
credenciais do cliente desta demonstração não implementa início de sessão no browser, PKCE, CIMD nem DCR.
O Registo Dinâmico de Clientes (DCR) regista um cliente num servidor de
autorização. Esta demonstração não encaminha tokens de fornecedores de modelos para o servidor MCP.
O PKCE associa um código de autorização ao cliente que o solicitou; o método S256
deriva um desafio utilizando a função de hash SHA-256. O CIMD
(Documentos de Metadados do ID do Cliente) descreve um cliente através de metadados publicados.
A [lição sobre o Entra](../mcp-security-entra/README.md) explica o fluxo
interativo com mais detalhe.

Se alterar o endereço local, configure `DEMO_OAUTH_ISSUER` e
`DEMO_OAUTH_RESOURCE` de forma consistente com o pedido do token e os metadados, e
reveja as listas de permissões HTTP. Não exponha este servidor de autorização no processo
como serviço de produção. Os fluxos com Entra ID ativo, fornecedores externos, implementação no Azure
e contentores continuam a ser validações separadas que dependem de credenciais.

Consulte os [requisitos de autorização atuais](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## O que se segue

**Anterior:** [autenticação simples](../../03-GettingStarted/11-simple-auth/README.md) ·
**Seguinte:** [Microsoft Entra ID e autorização MCP](../mcp-security-entra/README.md).
O [desenho da implementação no Azure](./apimoauth.md) é uma revisão avançada opcional.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->