# Transmitir o progresso de cálculos do MCP por HTTP

Esta lição tem como alvo a [especificação do MCP de 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Execute um servidor e um cliente Java que transmitem o progresso de cálculos por HTTP.

## Pré-requisitos

Use Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
Spring AI 2.1.0 e MCP Java SDK 2.2.0.
Consulte primeiro a [lição sobre Streamable HTTP](../../README.md) .

## O que você vai aprender

- Disponibilizar operações aritméticas como uma ferramenta MCP real por Streamable HTTP.
- Enviar notificações de progresso antes da conclusão de um cálculo.
- Consumir o progresso transmitido e o resultado final com o SDK oficial.
- Retornar erros explícitos da ferramenta para operações inválidas.

**Observação sobre o legado:** A demonstração improvisada anterior de `GET /calculate` SSE foi
substituída por `POST /mcp`. O SSE ainda enquadra uma resposta POST transmitida; ele
não é um transporte legado separado nem uma conexão GET retomável.

## Configuração

No `calculator-server` diretório:

```powershell
mvn clean verify
java -jar target\calculator-server-0.0.1-SNAPSHOT.jar
```

O servidor se vincula a `127.0.0.1:8080` e permite somente cabeçalhos Host e Origin de loopback
. Ele não exige sessão nem handshake de inicialização.
Este exemplo local não tem autenticação; não o exponha publicamente.

Em outro terminal, a partir de `calculator-client`:

```powershell
mvn clean verify
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

No macOS e no Linux, use `/` nos caminhos dos JARs.

## Como funciona a transmissão

`CalculatorController.calculate` é um método `@McpTool` . Seu parâmetro
`McpSyncNotifier` informa ao Spring AI que a resposta deve ser transmitida.
`notifier.progress` emite notificações de progresso antes de a ferramenta retornar um
resultado MCP final. O SDK cuida do enquadramento HTTP e dos metadados da solicitação.

O cliente descobre o servidor e chama:

```java
static CallToolResult calculate(McpSyncClient client) {
    return client.tool("calculate")
        .arguments(Map.of("a", 7, "b", 5, "op", "mul"))
        .progress(progress -> System.out.println(progress.message()))
        .call();
}
```

Você verá `Calculating: 7.0 mul 5.0`, `Calculation complete`, e um
resultado da ferramenta contendo `35.0`. Cada resultado inclui `resultType`.

## Operações e erros

A `calculate` ferramenta exige valores numéricos para `a`, valores numéricos para `b`e uma `op` string:
`add`, `sub`, `mul`, ou `div`. A divisão por zero e as operações desconhecidas geram
erros da ferramenta, em vez de um resultado bem-sucedido `NaN`.

## Testes

`mvn clean verify` no servidor inicia uma porta local aleatória e executa um cliente do
SDK oficial. Ele verifica a descoberta, a lista de ferramentas, as quatro operações,
eventos de progresso em ordem, casos de erro e listas vazias de recursos/e prompts.
Não são necessárias credenciais nem serviços externos.

Com o servidor em execução, inspecione a ferramenta pela linha de comando:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 `
  --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern `
  --connect-timeout 15000 --method tools/call --tool-name calculate `
  --tool-arg a=7 b=5 op=mul
```

A era explícita do protocolo evita o padrão mais antigo do Inspector para destinos
improvisados. O conteúdo final da ferramenta é `35.0`.

O cliente usa `127.0.0.1:8080` como endpoint fixo. Se a porta 8080 estiver
ocupada, pare o outro serviço se ele for seu e, em seguida, inicie o servidor. Encerre
os aplicativos com Ctrl+C nos terminais em que estão sendo executados.

## Solução de problemas

Se o cliente não conseguir se conectar, verifique se o servidor está em execução na porta
`127.0.0.1:8080`. Se os comandos do Maven não forem encontrados, instale o Maven 3.9.16 e
verifique se ele está no PATH.

## Verifique sua compreensão

Quando o cliente recebe notificações de progresso? Durante a solicitação,
antes do resultado final da ferramenta.

## Resumo

O servidor transmite notificações de progresso antes de retornar um resultado da ferramenta.

## Próximos passos

Continue com o [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->