# Transmitir por HTTP o progresso de cálculos MCP

Esta lição abrange a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Execute um servidor e um cliente Java que transmitem o progresso de cálculos por HTTP.

## Pré-requisitos

Utilize Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
Spring AI 2.1.0 e MCP Java SDK 2.2.0.
Consulte primeiro a [lição sobre Streamable HTTP](../../README.md) .

## O que vai aprender

- Disponibilizar operações aritméticas como uma verdadeira ferramenta MCP através de Streamable HTTP.
- Enviar notificações de progresso antes de um cálculo terminar.
- Consumir o progresso transmitido e o resultado final com o SDK oficial.
- Devolver erros explícitos da ferramenta para operações inválidas.

**Nota sobre versões anteriores:** A demonstração ad hoc anterior `GET /calculate` de SSE foi
substituída por `POST /mcp`. O SSE continua a enquadrar uma resposta POST em fluxo; não
é um transporte legado separado nem uma ligação GET retomável.

## Configuração

No `calculator-server` diretório:

```powershell
mvn clean verify
java -jar target\calculator-server-0.0.1-SNAPSHOT.jar
```

O servidor fica à escuta em `127.0.0.1:8080` e só permite cabeçalhos Host e Origin provenientes de loopback
. Não requer sessão nem handshake de inicialização.
Este exemplo local não tem autenticação; não o exponha publicamente.

Noutro terminal, a partir de `calculator-client`:

```powershell
mvn clean verify
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

No macOS e Linux, utilize `/` nos caminhos dos JAR.

## Como funciona a transmissão

`CalculatorController.calculate` é um `@McpTool` método. O seu
`McpSyncNotifier` parâmetro indica ao Spring AI que transmita a resposta.
`notifier.progress` emite notificações de progresso antes de a ferramenta devolver um
resultado MCP final. O SDK trata do enquadramento HTTP e dos metadados do pedido.

O cliente descobre o servidor e chama:

```java
static CallToolResult calculate(McpSyncClient client) {
    return client.tool("calculate")
        .arguments(Map.of("a", 7, "b", 5, "op", "mul"))
        .progress(progress -> System.out.println(progress.message()))
        .call();
}
```

Irá ver `Calculating: 7.0 mul 5.0`, `Calculation complete`e um resultado final
da ferramenta que contém `35.0`. Cada resultado inclui `resultType`.

## Operações e erros

A ferramenta `calculate` exige um valor numérico `a`, um valor numérico `b`e uma `op` cadeia de caracteres:
`add`, `sub`, `mul`, ou `div`.
A divisão por zero e as operações desconhecidas produzem erros da ferramenta em vez de um resultado bem-sucedido `NaN`.

## Testes

`mvn clean verify` no servidor inicia uma porta local aleatória e executa um
cliente oficial do SDK. Verifica a descoberta, a lista de ferramentas, as quatro operações,
os eventos de progresso ordenados, os casos de erro e as listas vazias de recursos e de/prompts.
Não são necessárias credenciais nem serviços externos.

Com o servidor em execução, inspecione a ferramenta a partir da linha de comandos:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 `
  --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern `
  --connect-timeout 15000 --method tools/call --tool-name calculate `
  --tool-arg a=7 b=5 op=mul
```

A era explícita do protocolo evita a predefinição mais antiga do Inspector para utilização ad hoc como
destinos. O conteúdo final da ferramenta é `35.0`.

O cliente utiliza `127.0.0.1:8080` como ponto final fixo. Se a porta 8080 estiver
ocupada, pare o outro serviço se for seu e, em seguida, inicie o servidor. Pare
as aplicações com Ctrl+C nos terminais em que foram iniciadas.

## Resolução de problemas

Se o cliente não conseguir ligar-se, verifique se o servidor está em execução em
`127.0.0.1:8080`. Se os comandos Maven não forem encontrados, instale o Maven 3.9.16 e
verifique se está no seu caminho.

## Verifique se compreendeu

Quando é que o cliente recebe as notificações de progresso? Durante o pedido,
antes do resultado final da ferramenta.

## Resumo

O servidor transmite notificações de progresso antes de devolver um resultado da ferramenta.

## O que se segue

Continue com o [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->