# Núcleo sem estado com Java

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aprenda sobre descoberta, metadados por solicitação, identificadores explícitos e autorização entre réplicas
com o SDK oficial MCP para Java. Leia a
[lição e o aviso sobre identidade apenas local](../../README.md) antes de executar no modo
HTTP.

Esta adaptação usa apenas a API moderna do SDK, `io.modelcontextprotocol.modern`. Ela
não usa o legado `io.modelcontextprotocol.server` nem os
`io.modelcontextprotocol.client` pacotes, nem o Spring. Ela se comporta como as soluções em Python,
TypeScript e C# e passa nos mesmos testes independentes de linguagem.

## Pré-requisitos e configuração

Use Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x e Python 3.13.17 para
os executores de teste da biblioteca padrão. Neste diretório:

```powershell
mvn -B -ntp clean verify
```

Isso compila com `--release 25`, executa três testes JUnit e cria dois
JARs executáveis: `target\server.jar` e `target\client.jar`. A compilação trata
avisos como erros.

As versões fixadas são:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` além do mapeador JSON Jackson 3
  mapper).
- `tomcat-embed-core` 11.0.29, o contêiner de servlets que executa o SDK
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20, que registra em stderr para manter o STDIO limpo.
- JUnit 6.1.3.

O próprio SDK inclui `reactor-core` 3.9.0-RC1, que é a versão
`mcp-core` declarada por 2.2.0. Este exemplo não a substitui.

Os arquivos-fonte estão em `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` contém as duas ferramentas e o armazenamento compartilhado de cestas:
  identificadores emitidos pelo servidor e vinculados ao chamador, expiração de 300 segundos e um
  limite de 100 cestas.
- `StatelessServer.java` executa um SDK `McpServer` no STDIO, ou com `--http`
  executa duas réplicas Tomcat atrás de um gateway.
- `LocalBoundary.java` é um filtro de servlet com verificações de Origin, Host e
  token de ensino. Ele passa o chamador ao SDK por meio do contexto
  de transporte.
- `Gateway.java` é um gateway HTTP de round-robin que adiciona um cabeçalho `X-Replica` de
  a cada resposta.
- `StatelessClient.java` é o cliente do SDK: descoberta, uma
  sondagem de versão não compatível, dicas de cache e um identificador que continua em outra réplica.

## Executar

```powershell
java -jar target\client.jar
```

O cliente inicia `target\server.jar` via STDIO e imprime:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

O cliente fixa a revisão e realiza a descoberta real, sem fallback
legado.

Para HTTP, mantenha este servidor em execução:

```powershell
java -jar target\server.jar --http
```

Ele imprime `{"url":"http://127.0.0.1:8017/mcp"}`. Use `--port 0` para escolher uma
porta livre. Em outro terminal:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

Espere `Created on A; continued on B` (ou `B` e depois `A`) e
`Documents: guide`. Pare o servidor com Ctrl+C.

## Verificar

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
$inspector = "@modelcontextprotocol/inspector@2.18.0"
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/list java -jar target\server.jar
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/call --tool-name create_basket java -jar target\server.jar
```

Espere:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Teste de protocolo:** cinco testes aprovados.
- **Teste de transcrição:** um teste aprovado que reproduz as nove etapas da
  transcrição compartilhada da comunicação.
- **Inspector:** duas ferramentas listadas, nesta ordem: `create_basket` depois
  `add_document`.

Os testes iniciam e encerram seus próprios servidores. A procedência da API e os limites das evidências
estão na [lição](../../README.md#inspector-and-source-provenance).

## O que o SDK Java faz e não faz aqui

O SDK cuida do núcleo do protocolo. Este exemplo depende dele para:

- `server/discover` e o envelope por solicitação. Uma solicitação sem `_meta` envelope
  `_meta` recebe Invalid Params (`-32602`). Uma versão não compatível gera
  `-32022`, com as versões compatíveis listadas em `data.supported`.
- Dicas de cache. `ToolsFeature.ofSync` tem como padrão `tools/list` e `ttlMs=0` e
  `cacheScope=private`. O repositório retorna as ferramentas em uma ordem fixa.
- Verificar se os cabeçalhos `Mcp-Method` e `Mcp-Name` correspondem ao corpo, gerando
  `-32020` em caso de divergência.
- Validar argumentos das ferramentas e resultados estruturados em relação aos esquemas de entrada
  e saída de cada ferramenta.
- Verificações do cabeçalho Host por meio de `DefaultServerTransportSecurityValidator`.
- Em HTTP, não há cabeçalho de sessão. Cada solicitação é tratada de forma independente, então o
  gateway pode encaminhá-la para qualquer uma das réplicas.

O exemplo acrescenta algumas coisas por conta própria, e alguns recursos não estão implementados:

- **Validação de Origin.** A lição aceita apenas `http` Origins para
  `localhost` ou `127.0.0.1`; Origins vazios e que não sejam de loopback recebem 403.
- **Identidade do chamador.** O mapeamento de token bearer para chamador é código de exemplo e
  aceita apenas os dois tokens locais de ensino documentados. O SDK fornece o
  `contextExtractor` gancho que passa o chamador para as ferramentas. No STDIO, não há
  cabeçalhos, então o chamador é `local-process`.
- **Sondagem de versão não compatível.** O cliente do SDK sempre envia sua própria versão do protocolo. O cliente cria o
  envelope da solicitação `1900-01-01` manualmente e a
  envia pelo método `exchange` de transporte do SDK.
- **Réplicas e gateway.** As duas réplicas são executadas em uma única JVM e compartilham o armazenamento de cestas
  e a chave que protege o estado da solicitação em várias interações. Uma frota de
  processos separados precisaria de um banco de dados e de uma chave compartilhada configurada. O
  gateway é código de exemplo, não faz parte do SDK.
- **Não exercitado.** Solicitações em várias interações (`input_required`),
  `subscriptions/listen`, e os recursos são compatíveis com o SDK, mas não são usados
  nesta lição, então os testes não os verificam.
- **Não compatível.** A extensão Tasks não é compatível com o SDK Java 2.2.0
  ([servidor](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [cliente](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  Este exemplo não afirma que há suporte à extensão.
- **Estabilidade da API.** A API moderna pode mudar em versões menores até a 3.0.
- **Diretórios temporários.** O Tomcat cria diretórios temporários vazios em
  `%TEMP%\mcp-for-beginners-17-java`. Você pode excluí-los após uma execução.

## Diferenças da migração

Estas são as alterações em relação a um servidor Java escrito para a revisão 2025-11-25.
Fontes: as
[notas de lançamento do SDK Java 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP Server (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP Client (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
e o [changelog da especificação](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
Para ver as alterações da API na linha 2.x, consulte
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **Escolha da API.** Um servidor da época da revisão 2025-11-25 usa o legado
  `io.modelcontextprotocol.server.McpServer`. Este servidor usa
  `io.modelcontextprotocol.modern.server.McpServer`. Você escolhe o protocolo
  escolhendo o pacote; nada muda automaticamente.
- **Handshake.** A troca de `initialize` e `notifications/initialized` foi
  removida. O servidor moderno rejeita `initialize` com um erro de versão não compatível. Os clientes chamam
  , ou enviam uma solicitação diretamente. `server/discover`Capacidades e versão
- **Eram negociadas uma vez por conexão. Agora.** cada solicitação as inclui em
  , e `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`.
  `clientInfo`).
- **Sessões.** Não há `Mcp-Session-Id` cabeçalho e não há estado por sessão.
  O servidor não envia cabeçalho de sessão. O estado fica em identificadores emitidos pelo servidor
  e vinculados ao chamador.
- **Cabeçalhos HTTP.** Os clientes enviam `Mcp-Method` e `Mcp-Name`, e o servidor
  os verifica em relação ao corpo.
- **Catálogos.** As especificações registradas no servidor são substituídas por
  repositórios que você implementa, como `McpSyncToolRepository`, com dicas de cache
  .
- **Solicitações do servidor para o cliente.** Amostragem, elicitação, raízes e ping são
  substituídos por `input_required` resultados. Raízes, amostragem e registro em log estão
  obsoletos.

A opção legada sem estado (`McpStatelessSyncServer` com
`HttpServletStatelessServerTransport`) não é o protocolo 2026-07-28. Ela ainda
usa a revisão 2025-11-25 e as anteriores. As notas de lançamento da versão 2.2.0 dizem que o pacote moderno existe
“para diferenciar esse protocolo ‘moderno, sem estado’ da implementação
‘legada, sem estado’”. Se você usa o Spring AI 2.1.0, selecione explicitamente o modo
`MODERN` ; um padrão legado não torna um servidor compatível com
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->