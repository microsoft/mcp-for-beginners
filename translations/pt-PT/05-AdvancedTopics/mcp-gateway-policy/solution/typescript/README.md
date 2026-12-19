# Política de gateway em TypeScript

> Esta lição visa a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esta adaptação do [fixture de Python](../python/README.md) usa o modular
TypeScript SDK 2.4.0 (`@modelcontextprotocol/client` e
`@modelcontextprotocol/server`). Tem apenas testes, sem um percurso guiado
script. Leia primeiro a [visão geral da lição](../../README.md) .

## Pré-requisitos e configuração

Use Node.js 26.14.0. Neste diretório:

```powershell
npm ci
```

`npm ci` instala as versões exatas em `package-lock.json`. Os pacotes do SDK
estão fixados na versão 2.4.0. O laboratório também usa `jose` para assinar e verificar tokens do laboratório
e `zod` para esquemas de entrada de ferramentas.

## Verificação

```powershell
npm test
npm run build
```

Espere 27 testes aprovados: o resumo apresenta `tests 27`, `pass 27`, e
`fail 0`. `npm run build`
verifica os tipos do código-fonte e dos testes em modo estrito e grava `dist/`.

Os testes são executados sem ligação à rede. Apenas o gateway escuta numa porta loopback, escolhida pelo
sistema operativo. O gateway chama o servidor MCP e o stub do fornecedor
no mesmo processo, pelo que esta porta não tem um servidor nem um listener do fornecedor separados.

| Grupo de testes | Critério |
| --- | --- |
| "os cabeçalhos de encaminhamento têm de corresponder ao corpo" | `Mcp-Method`, `Mcp-Name`, e a versão do protocolo tem de corresponder ao corpo; `tools/list` sem `Mcp-Name` é aprovado. |
| "Mcp-Param-Region espelha o argumento de região anotado" | O cliente do SDK espelha `Region`; anotações inválidas e incompatibilidades entre o cabeçalho e o/corpo são rejeitadas. |
| "a autorização provém do token, nunca dos cabeçalhos" | As falhas do emissor, do público-alvo e da expiração (401) são distintas das falhas de âmbito (403); a identidade provém apenas do token. |
| "autorização step-up" | Desafio, consentimento, união de âmbitos, uma repetição, recusa, repetições limitadas e RFC 9207 `iss`. |
| "o contexto de rastreio W3C atravessa o salto MCP" | Mesmo ID de rastreio, novos IDs de span, mantidos `tracestate`e baggage sensível descartada. |
| "uma resposta descartada é repetida sem um segundo efeito secundário" | Um novo ID de pedido com a mesma chave de operação cria uma única reserva. |

A tabela da lição [Verificar o comportamento](../../README.md#verify-the-behavior) associa
cada nome de teste ao respetivo critério.

## Ficheiros

| Ficheiro | Conteúdo |
| --- | --- |
| `src/gateway.ts` | O gateway de políticas, `startStack()`e a falha de resposta descartada. |
| `src/mcpParams.ts` | `x-mcp-header` análise, `Mcp-Param-*` codificação e validação do corpo do/cabeçalho. |
| `src/server.ts` | `McpServer` com `get_forecast` e `book_slot`, o mecanismo idempotente `BookingStore`, e `ProviderStub`. |
| `src/client.ts` | `HostClient`: espelhamento de cabeçalhos, autorização step-up limitada, contexto de rastreio e repetições seguras. |
| `src/tokens.ts` | O emissor do laboratório: tokens HS256, hierarquia de âmbitos, consentimento e troca de código com `iss`. |
| `src/tracing.ts` | W3C `traceparent` análise, filtragem de baggage e um registo de spans em memória. |
| `test/gateway.test.ts` | 27 `node:test` testes executados através de `tsx`. |

## Diferenças em relação ao fixture de Python

- O TypeScript SDK 2.4.0 regista um aviso para uma `x-mcp-header`
  anotação inválida e ainda assim regista a ferramenta. O Python lança `InvalidSignature`.
  Por isso, `src/mcpParams.ts` analisa as anotações por si próprio, e o gateway usa essa
  análise.
- O SDK mantém internamente as verificações dos cabeçalhos de encaminhamento, por isso `src/gateway.ts` verifica
  `Mcp-Method`, `Mcp-Name`, e a própria versão do protocolo.
- Apenas os testes de Python cobrem a `resources/read` verificação do URI, as `Origin`
  rejeições de PUT e GET e a demonstração de reservas duplicadas com uma chave nova. O
  gateway TypeScript também rejeita `Origin` cabeçalhos e pedidos que não sejam POST, mas
  nenhum teste TypeScript exercita esses percursos.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->