# Cliente de elicitação em modo URL em Java

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esta é uma versão para Java de `url_client.py`, o cliente da lição
[laboratório de modo URL](../../README.md#run-the-url-mode-lab). Utiliza apenas a moderna
API (`io.modelcontextprotocol.modern`) do oficial
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
e comunica com o servidor `url_server.py`. Não existe um servidor Java para este laboratório.

O cliente apresenta o nome do servidor, o URL completo e o anfitrião de destino e, em seguida
pede autorização antes de abrir qualquer coisa. Nunca envia um pedido para o próprio URL e
só fica a saber o resultado ao repetir a chamada original `tools/call`.

## Pré-requisitos

- JDK Temurin 25 (verificado com 25.0.5.1+2) e Maven 3.9.x.
- A [solução em Python](../python/README.md) ambiente, que executa
  `url_server.py` e a verificação de paridade.

## Compilar e testar

Em `solution/java`:

```powershell
mvn -B -ntp verify
```

Espera-se `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` e
`BUILD SUCCESS`. A compilação grava `target/url-client.jar`.

## Executar

Através de STDIO, o cliente inicia `../python/url_server.py` com `python` de
o seu `PATH`. Ative o ambiente Python e, em seguida, em `solution/java`:

```powershell
java -jar target/url-client.jar
```

Adicione `--python <path>` para utilizar outro interpretador, `--no-browser` para apresentar o
URL em vez de abrir um browser, ou `--city` para alterar a cidade.

Escreva `open`. O browser predefinido abre a página. Inicie sessão como `local-process`,
introduza uma chave inventada, como `demo-key-12345`, e selecione **Ligar**. Regresse a
o terminal e prima Enter.

Para HTTP, inicie o servidor em `solution/python` com o respetivo ambiente ativo:

```powershell
python -W error url_server.py --http
```

Depois, noutro terminal em `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

O cliente envia `Bearer local-alice`, por isso inicie sessão na página como `local-alice`.
Esta execução utilizou `--no-browser`, e Enter foi premido uma vez antes de o passo do browser
estar concluído. A porta e o ID da ligação são diferentes em cada execução:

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

Reinicie o servidor, execute novamente o cliente e escreva `decline` para ver claramente um
resultado sem sucesso:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Verificar a paridade com o cliente Python

Com o ambiente Python ativo, em `solution/java`, após a compilação:

```powershell
python -W error parity_check.py
```

Espera-se `Ran 6 tests` e `OK`. Cada cenário inicia um novo `url_server.py`,
porque o servidor se lembra de uma chave ligada. O script escreve as
respostas e age como browser: carrega a página e, em seguida, envia o formulário com
o próprio `Origin`. Não é aberto nenhum browser real. Os testes comprovam:

- `test_http_open_connect_and_retry`: depois de ocultar as portas e os IDs de ligação, as
  transcrições de Java e Python são idênticas. Ambas mostram o consentimento, uma tentativa
  antecipada, o passo do browser e, em seguida, `complete:`.
- `test_http_decline`: transcrições idênticas que terminam com `error: decline:`.
- `test_http_unrecognized_answer_cancels`: transcrições idênticas; uma resposta
  não reconhecida cancela e nunca abre o browser.
- `test_stdio_open_connect_and_retry`: transcrições idênticas através de STDIO, com
  o `local-process` início de sessão.
- `test_unknown_result_type_is_invalid_not_complete`: um proxy altera o
  valor final `resultType` para `mystery`, e o cliente Java falha em vez de
  apresentar um resultado.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: um proxy remove
  o valor final `resultType`, e o cliente Java aceita o resultado como concluído.
  Consulte [O que o SDK Java faz e não faz aqui](#what-the-java-sdk-does-and-doesnt-do-here).

Os testes JUnit em `UrlClientTest` abrangem a inspeção de URLs, o escape de caracteres de controlo
e de caracteres visualmente semelhantes, o consentimento e a prevenção da abertura do mesmo link duas vezes.

## Etapas e evidências do exercício

Estas são as seis etapas do exercício de paridade Java desta lição.

1. **Anunciar `elicitation.url` em cada pedido.** O cliente regista apenas
   um processador de URL com `ToolSpec.urlElicitation`, e o SDK cria as capacidades de cliente de cada
   pedido a partir dos processadores registados. `url_server.py`
   recusa um pedido sem `elicitation.url` com `-32021` antes de criar
   uma ligação, pelo que tanto a primeira chamada como a repetição antecipada o comprovam.
2. **Apresentar o servidor, o URL completo e o anfitrião e, em seguida, pedir.** Consulte
   `UrlModeUser.consent`; as transcrições correspondem às do cliente Python.
3. **Abrir apenas após `open`.** Apenas `open` chama `java.awt.Desktop.browse` (ou
   apresenta o URL com `--no-browser`). O cliente não tem nenhum caminho de código que envie
   um pedido para o URL. `onlyOpenStartsTheBrowser` verifica a regra de consentimento.
4. **Repetir a chamada original.** Cada `callOnce()` envia um novo pedido JSON-RPC
   com um novo ID. A repetição mantém os mesmos argumentos, o valor exato de `requestState`,
   e `inputResponses.connect`. O servidor aceita o estado selado, que
   associa ao chamador e aos argumentos, e conclui.
5. **Rejeitar um `resultType`.** desconhecido. O SDK fá-lo, como
   `test_unknown_result_type_is_invalid_not_complete` demonstra. Um valor
   `resultType` ausente é uma lacuna conhecida, descrita a seguir.
6. **Imprimir as mesmas linhas que o cliente Python.** Os quatro testes de transcrição
   comparam a saída completa, incluindo as linhas `complete:` e `error: decline:` .

## O que o SDK Java faz e não faz aqui

- **Faz:** `ToolSpec.callOnce()` devolve um `CallToolResult` ou um
  `InputRequiredResult`, pelo que o cliente executa os ciclos por si próprio e imprime cada
  `input_required` linha, como o cliente Python. `call()` executaria os ciclos
  por si através do processador registado; consulte
  [Executar os ciclos por si próprio](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **Faz:** Cada pedido declara apenas os modos de elicitação para os quais tem um
  processador. Este cliente declara apenas o modo URL. O cliente Python declara os modos formulário
  e URL em conjunto, porque o respetivo SDK anuncia ambos para uma única função de callback.
- **Não faz:** Rejeitar um valor `resultType`ausente. Desde 2026-07-28, um resultado
  inclui `resultType`, e um cliente trata um valor ausente como `complete` apenas
  para servidores com revisões anteriores. O Java SDK 2.2.0 descodifica um valor ausente como
  `complete` para todos os servidores, e os registos descodificados não indicam se o valor
  estava ausente, pelo que este cliente não pode adicionar a verificação. `url_client.py` rejeita-o.
- **Diferente por conceção:** O fim da entrada no terminal conta como `cancel`.
  O cliente Python termina com um `EOFError`.
- **Diferente por conceção:** O cliente analisa URLs com `java.net.URI`, que
  é mais rigoroso do que o `urlsplit`de Python. Cancela um URL que `URI` não consegue analisar.
  Lê o anfitrião a partir da autoridade não processada, pelo que os anfitriões não ASCII continuam a receber o aviso de
  Punycode.
- **NÃO VERIFICADO:** Abrir um browser real com `Desktop.browse`. Os testes automatizados
  utilizam `--no-browser`, pelo que não é iniciado nenhum browser.
- **Não abrangido:** Um servidor Java em modo URL, o modo formulário, Tasks e outras
  extensões.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->