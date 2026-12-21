# Núcleo sem estado com Java

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aprenda a descoberta, os metadados por pedido, os identificadores explícitos e a
autorização entre réplicas com o SDK oficial de Java do MCP. Leia a
[lição e o aviso sobre identidade apenas local](../../README.md) antes de executar no modo HTTP
.

Esta adaptação utiliza apenas a API moderna do SDK, `io.modelcontextprotocol.modern`. Não
utiliza os pacotes `io.modelcontextprotocol.server` legados nem
`io.modelcontextprotocol.client` o Spring. Comporta-se como as soluções de Python,
TypeScript e C# e passa os mesmos testes independentes da linguagem.

## Pré-requisitos e configuração

Utilize Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x e Python 3.13.17 para
os executores de testes da biblioteca padrão. Neste diretório:

```powershell
mvn -B -ntp clean verify
```

Isto compila com `--release 25`, executa três testes JUnit e cria dois
ficheiros JAR executáveis: `target\server.jar` e `target\client.jar`. A compilação trata os
avisos como erros.

As versões fixadas são:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` mais o mapeador JSON Jackson 3
  ;).
- `tomcat-embed-core` 11.0.29, o contentor de servlets que executa o SDK;
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20, que regista mensagens no stderr para manter o STDIO limpo.
- JUnit 6.1.3.

O próprio SDK inclui `reactor-core` 3.9.0-RC1, que é a versão
`mcp-core` declarada por 2.2.0. Este exemplo não a substitui.

Os ficheiros de origem estão em `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` contém as duas ferramentas e o armazenamento partilhado dos cestos:
  identificadores emitidos pelo servidor, associados ao chamador, uma validade de 300 segundos e um
  limite de 100 cestos.
- `StatelessServer.java` executa um SDK `McpServer` em STDIO ou, com `--http`
  executa duas réplicas Tomcat por trás de um gateway.
- `LocalBoundary.java` é um filtro de servlet com verificações de Origin, Host e
  token pedagógico. Passa o chamador ao SDK através do contexto de transporte.
  ;
- `Gateway.java` é um gateway HTTP de distribuição round-robin que adiciona um cabeçalho `X-Replica` de
  a cada resposta.
- `StatelessClient.java` é o cliente SDK: descoberta, uma
  sondagem de versão não suportada, sugestões de cache e um identificador que continua noutra réplica.

## Executar

```powershell
java -jar target\client.jar
```

O cliente inicia `target\server.jar` através de STDIO e apresenta:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

O cliente fixa a revisão e efetua uma descoberta real, sem alternativa
legada.

Para HTTP, mantenha este servidor em execução:

```powershell
java -jar target\server.jar --http
```

Apresenta `{"url":"http://127.0.0.1:8017/mcp"}`. Utilize `--port 0` para escolher uma porta
livre. Noutro terminal:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

Espere `Created on A; continued on B` (ou `B` e, em seguida, `A`) e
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
- **Teste do protocolo:** cinco testes aprovados.
- **Teste da transcrição:** um teste aprovado que reproduz os nove passos da
  transcrição de rede partilhada.
- **Inspector:** duas ferramentas listadas, por esta ordem: `create_basket` e, em seguida,
  `add_document`.

Os testes iniciam e param os seus próprios servidores. A proveniência da API e os limites das evidências
estão na [lição](../../README.md#inspector-and-source-provenance).

## O que o SDK de Java faz — e não faz — neste caso

O SDK trata do núcleo do protocolo. Este exemplo depende dele para:

- `server/discover` e o invólucro por pedido. Um pedido sem `_meta` o invólucro
  `_meta` recebe Invalid Params (`-32602`). Uma versão não suportada recebe
  `-32022`, com as versões suportadas indicadas em `data.supported`.
- Sugestões de cache. `ToolsFeature.ofSync` é predefinido `tools/list` como `ttlMs=0` e
  `cacheScope=private`. O repositório devolve as ferramentas por uma ordem fixa.
- Verificar se os cabeçalhos `Mcp-Method` e `Mcp-Name` correspondem ao corpo, com
  `-32020` em caso de divergência.
- Validar os argumentos das ferramentas e os resultados estruturados com base nos esquemas de entrada
  e de saída de cada ferramenta.
- Verificações do cabeçalho Host através de `DefaultServerTransportSecurityValidator`.
- Em HTTP, não há cabeçalho de sessão. Cada pedido é tratado isoladamente, pelo que o
  gateway pode encaminhá-lo para qualquer uma das réplicas.

O exemplo acrescenta algumas coisas e não implementa outras:

- **Validação de Origin.** A lição aceita apenas `http` origens para
  `localhost` ou `127.0.0.1`; origens vazias e que não sejam de loopback recebem 403.
- **Identidade do chamador.** O mapeamento de token bearer para chamador é código de exemplo e
  aceita apenas os dois tokens pedagógicos locais documentados. O SDK fornece o
  `contextExtractor` gancho que passa o chamador às ferramentas. Em STDIO, não existem
  cabeçalhos, pelo que o chamador é `local-process`.
- **Sondagem de versão não suportada.** O cliente SDK envia sempre a sua própria versão do
  protocolo. O cliente constrói o invólucro do pedido `1900-01-01` manualmente e
  envia-o através do método `exchange` de transporte do SDK.
- **Réplicas e gateway.** Ambas as réplicas são executadas numa única JVM e partilham o armazenamento dos cestos
  e a chave que protege o estado dos pedidos com várias interações. Uma frota de
  processos separados precisaria de uma base de dados e de uma chave partilhada configurada. O
  gateway é código de exemplo, não faz parte do SDK.
- **Não exercitado.** Pedidos com várias interações (`input_required`),
  `subscriptions/listen`, e os recursos são suportados pelo SDK, mas não são utilizados
  nesta lição, pelo que os testes não os verificam.
- **Não suportado.** A extensão Tasks não é suportada pelo SDK de Java 2.2.0
  ([servidor](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [cliente](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  Este exemplo não alega que suporte extensões.
- **Estabilidade da API.** A API moderna poderá mudar em versões menores até à 3.0.
- **Diretórios temporários.** O Tomcat cria diretórios temporários vazios em
  `%TEMP%\mcp-for-beginners-17-java`. Pode eliminá-los depois de uma execução.

## Diferenças da migração

Estas são as alterações relativamente a um servidor Java escrito para a revisão 2025-11-25.
Fontes: as
[notas de lançamento do SDK de Java 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP Server (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP Client (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
e o [registo de alterações da especificação](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
Para ver as alterações da API na série 2.x, consulte
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **Escolha da API.** Um servidor da época da revisão 2025-11-25 utiliza o
  `io.modelcontextprotocol.server.McpServer`. Este servidor utiliza
  `io.modelcontextprotocol.modern.server.McpServer`. Escolhe-se o protocolo
  selecionando o pacote; nada muda automaticamente.
- **Negociação inicial.** A troca de `initialize` e `notifications/initialized` desapareceu. O servidor moderno rejeita
  com um erro de versão não suportada. Os clientes chamam `initialize` , ou enviam um pedido diretamente.
  Capacidades e versão `server/discover`Estas eram negociadas uma vez por ligação. Agora
- **cada pedido as inclui em.** , e em
  . `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`Sessões
  `clientInfo`).
- **Não existe cabeçalho.** nem estado por sessão. `Mcp-Session-Id` O servidor não envia um cabeçalho de sessão. O estado reside em identificadores emitidos pelo servidor,
  associados ao chamador.
  Cabeçalhos HTTP
- **Os clientes enviam.** e `Mcp-Method` , e o servidor `Mcp-Name`verifica-os em relação ao corpo.
  Catálogos
- **As especificações registadas no servidor são substituídas por.** repositórios que implementa, como
  , com sugestões de `McpSyncToolRepository`cache.
  Pedidos do servidor para o cliente
- **A amostragem, a elicitação, as raízes e o ping são.** substituídos por resultados
  . As raízes, a amostragem e o registo de eventos estão `input_required` obsoletos.
  A opção legada sem estado

com (`McpStatelessSyncServer` não corresponde ao protocolo 2026-07-28. Continua a
`HttpServletStatelessServerTransport`) falar as revisões 2025-11-25 e anteriores. As notas de lançamento da versão 2.2.0 dizem que o pacote moderno
existe «para diferenciar este protocolo “moderno, sem estado” da implementação
“legada, sem estado”». Se utilizar Spring AI 2.1.0, selecione explicitamente o
modo; a predefinição legada não torna um servidor conforme com
`MODERN` .
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->