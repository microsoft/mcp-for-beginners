# Cliente de elicitação em modo URL em Java

> Esta lição tem como alvo [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esta é uma adaptação para Java de `url_client.py`, o cliente da lição de
[laboratório de modo URL](../../README.md#run-the-url-mode-lab). Ele usa apenas a moderna
API (`io.modelcontextprotocol.modern`) oficial do
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
e se comunica com o servidor Python `url_server.py`. Não há servidor Java para este laboratório.

O cliente exibe o nome do servidor, a URL completa e o host de destino, e então
solicita consentimento antes de abrir qualquer coisa. Ele nunca envia uma solicitação à própria URL e
só descobre o resultado ao tentar novamente a chamada original `tools/call`.

## Pré-requisitos

- Temurin JDK 25 (testado com 25.0.5.1+2) e Maven 3.9.x.
- O [ambiente da solução em Python](../python/README.md) , que executa
  `url_server.py` e a verificação de paridade.

## Compilar e testar

Em `solution/java`:

```powershell
mvn -B -ntp verify
```

Espere `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` e
`BUILD SUCCESS`. A compilação grava `target/url-client.jar`.

## Executar

Via STDIO, o cliente inicia `../python/url_server.py` com `python` a partir de
seu `PATH`. Ative o ambiente Python e, em seguida, em `solution/java`:

```powershell
java -jar target/url-client.jar
```

Adicione `--python <path>` para usar outro interpretador, `--no-browser` para exibir a
URL em vez de abrir um navegador ou `--city` para alterar a cidade.

Digite `open`. Seu navegador padrão abre a página. Entre como `local-process`,
e digite uma chave inventada, como `demo-key-12345`, e selecione **Conectar**. Volte ao
terminal e pressione Enter.

Para HTTP, inicie o servidor em `solution/python` com o ambiente ativado:

```powershell
python -W error url_server.py --http
```

Em seguida, em outro terminal em `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

O cliente envia `Bearer local-alice`, então entre na página como `local-alice`.
Esta execução usou `--no-browser`, e Enter foi pressionado uma vez antes de a etapa do navegador
ser concluída. A porta e o ID do link mudam a cada execução:

<!-- markdownlint-disable MD013 -->
```text
input_required: original request has ended
Server "Demo forecast" (http://127.0.0.1:8118/mcp) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Copy the full URL above into your browser.
Finish in the browser, then press Enter to retry (or type cancel):
input_required: original request has ended
The server says the browser step isn't finished yet.
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```
<!-- markdownlint-enable MD013 -->

Reinicie o servidor, execute o cliente novamente e digite `decline` para ver um resultado claramente
malsucedido:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Verificar a paridade com o cliente Python

Com o ambiente Python ativado, em `solution/java`, após a compilação:

```powershell
python -W error parity_check.py
```

Espere `Ran 6 tests` e `OK`. Cada cenário inicia um `url_server.py`,
novo, pois o servidor se lembra de uma chave conectada. O script digita as
respostas da pessoa e age como navegador: carrega a página e, em seguida, envia o formulário com
o próprio `Origin`da página. Nenhum navegador real é aberto. Os testes comprovam:

- `test_http_open_connect_and_retry`: quando as portas e os IDs dos links são ocultados, as transcrições do
  Java e do Python são idênticas. Ambas mostram o consentimento, uma tentativa
  antecipada, a etapa do navegador e, em seguida, `complete:`.
- `test_http_decline`: transcrições idênticas que terminam com `error: decline:`.
- `test_http_unrecognized_answer_cancels`: transcrições idênticas; uma
  resposta não reconhecida cancela a operação e nunca abre o navegador.
- `test_stdio_open_connect_and_retry`: transcrições idênticas via STDIO, com
  o `local-process` login.
- `test_unknown_result_type_is_invalid_not_complete`: um proxy altera o
  resultado `resultType` final para `mystery`, e o cliente Java falha em vez de
  exibir um resultado.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: um proxy remove o
  resultado `resultType`final, e o cliente Java aceita o resultado como concluído.
  Consulte [O que o SDK Java faz e não faz neste caso](#what-the-java-sdk-does-and-doesnt-do-here).

Os testes JUnit em `UrlClientTest` cobrem a inspeção de URLs, o escape de caracteres de controle
e de caracteres visualmente semelhantes, o consentimento e a prevenção da abertura duplicada de um link.

## Etapas do exercício e evidências

Estas são as seis etapas do exercício de paridade em Java da lição.

1. **Anunciar `elicitation.url` em cada solicitação.** O cliente registra apenas
   um manipulador de URL com `ToolSpec.urlElicitation`, e o SDK cria os recursos de cliente de cada
   solicitação com base nos manipuladores registrados. `url_server.py`
   recusa uma solicitação sem `elicitation.url` com `-32021` antes de criar
   um link, provando isso tanto na primeira chamada quanto na tentativa antecipada.
2. **Exibir o servidor, a URL completa e o host, e então solicitar.** Consulte
   `UrlModeUser.consent`; as transcrições correspondem às do cliente Python.
3. **Abrir somente após `open`.** Somente `open` chama `java.awt.Desktop.browse` (ou
   exibe a URL com `--no-browser`). Não há no cliente nenhum caminho de código que envie
   uma solicitação à URL. `onlyOpenStartsTheBrowser` verifica a regra de consentimento.
4. **Tentar novamente a chamada original.** Cada `callOnce()` envia uma nova solicitação JSON-RPC
   com um novo ID. A nova tentativa mantém os mesmos argumentos, o valor exato `requestState`,
   e `inputResponses.connect`. O servidor aceita o estado selado, que
   vincula ao chamador e aos argumentos, e conclui a operação.
5. **Rejeitar um `resultType`.** O SDK faz isso, como
   `test_unknown_result_type_is_invalid_not_complete` demonstra. A ausência de
   `resultType` é uma lacuna conhecida, descrita a seguir.
6. **Exibir as mesmas linhas que o cliente Python.** Os quatro testes de transcrição
   comparam toda a saída, incluindo as linhas de `complete:` e `error: decline:` .

## O que o SDK Java faz e não faz neste caso

- **Faz:** `ToolSpec.callOnce()` retorna um `CallToolResult` ou um
  `InputRequiredResult`, então o cliente executa as rodadas por conta própria e exibe cada
  `input_required` linha, como o cliente Python. `call()` executaria as rodadas
  para você por meio do manipulador registrado; consulte
  [Executar as rodadas por conta própria](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **Faz:** Cada solicitação declara apenas os modos de elicitação para os quais há um
  manipulador. Este cliente declara apenas o modo URL. O cliente Python declara os modos de formulário
  e URL juntos, pois seu SDK anuncia ambos para um único callback.
- **Não faz:** Rejeitar um `resultType`ausente. A partir de 2026-07-28, um resultado
  inclui `resultType`, e um cliente trata um valor ausente como `complete` somente
  para servidores de revisões anteriores. O Java SDK 2.2.0 decodifica um valor ausente como
  `complete` para qualquer servidor, e os registros decodificados não indicam se ele
  estava ausente, então este cliente não pode adicionar a verificação. `url_client.py` rejeita esse valor.
- **Diferença intencional:** O fim da entrada no terminal conta como `cancel`.
  O cliente Python encerra com um `EOFError`.
- **Diferença intencional:** O cliente analisa URLs com `java.net.URI`, que
  é mais rigoroso que o `urlsplit`do Python. Ele cancela uma URL que `URI` não consegue analisar.
  Ele obtém o host da autoridade bruta, então hosts não ASCII ainda recebem o
  aviso sobre Punycode.
- **NÃO VERIFICADO:** Abrir um navegador real com `Desktop.browse`. As verificações automatizadas
  usam `--no-browser`, então nenhum navegador é iniciado.
- **Não abordado:** Um servidor Java em modo URL, modo de formulário, Tasks e outras
  extensões.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->