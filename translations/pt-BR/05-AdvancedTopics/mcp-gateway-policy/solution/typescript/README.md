# Política de gateway em TypeScript

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esta adaptação do [fixture Python](../python/README.md) usa o
SDK TypeScript 2.4.0 (`@modelcontextprotocol/client` e
`@modelcontextprotocol/server`). Ela contém apenas testes, sem um passo a passo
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

Espere 27 testes aprovados: o resumo mostra `tests 27`, `pass 27`, e
`fail 0`. `npm run build`
verifica os tipos dos arquivos-fonte e dos testes em modo estrito e grava `dist/`.

Os testes são offline. Apenas o gateway escuta em uma porta de loopback, que o
sistema operacional escolhe. O gateway chama o servidor MCP e o stub do provedor
no processo, portanto, esta porta não tem um servidor ou listener de provedor separado.

| Grupo de testes | Critério |
| --- | --- |
| "os cabeçalhos de roteamento devem corresponder ao corpo" | `Mcp-Method`, `Mcp-Name`, e a versão do protocolo corresponde ao corpo; `tools/list` sem `Mcp-Name` passa. |
| "Mcp-Param-Region espelha o argumento de região anotado" | O cliente do SDK espelha `Region`; anotações inválidas e incompatibilidades entre cabeçalho/corpo são rejeitadas. |
| "a autorização vem do token, nunca dos cabeçalhos" | Falhas de emissor, audiência e expiração (401) são distintas das falhas de escopo (403); a identidade vem apenas do token. |
| "autorização escalonada" | Desafio, consentimento, união de escopos, uma nova tentativa, recusa, novas tentativas limitadas e RFC 9207 `iss`. |
| "o contexto de rastreamento W3C atravessa o salto MCP" | Mesmo ID de rastreamento, novos IDs de span, preservados `tracestate`, e baggage confidencial descartada. |
| "uma resposta descartada é repetida sem um segundo efeito colateral" | Um novo ID de solicitação com a mesma chave de operação faz uma única reserva. |

A [Verifique o comportamento](../../README.md#verify-the-behavior) tabela
relaciona cada nome de teste ao seu critério.

## Arquivos

| Arquivo | O que contém |
| --- | --- |
| `src/gateway.ts` | O gateway de política, `startStack()`, e a falha de resposta descartada. |
| `src/mcpParams.ts` | `x-mcp-header` varredura, `Mcp-Param-*` codificação e validação do cabeçalho/corpo. |
| `src/server.ts` | `McpServer` com `get_forecast` e `book_slot`, o idempotente `BookingStore`, e `ProviderStub`. |
| `src/client.ts` | `HostClient`: espelhamento de cabeçalhos, autorização escalonada limitada, contexto de rastreamento e novas tentativas seguras. |
| `src/tokens.ts` | O emissor do laboratório: tokens HS256, hierarquia de escopos, consentimento e troca de código com `iss`. |
| `src/tracing.ts` | W3C `traceparent` análise, filtragem de baggage e um registro de spans em memória. |
| `test/gateway.test.ts` | 27 `node:test` testes executados por meio de `tsx`. |

## Diferenças em relação ao fixture Python

- O SDK TypeScript 2.4.0 registra um aviso para uma anotação `x-mcp-header`
  e ainda registra a ferramenta. Python gera `InvalidSignature`.
  Por isso, `src/mcpParams.ts` verifica as anotações por conta própria, e o gateway usa essa
  verificação.
- O SDK mantém internas suas verificações de cabeçalhos de roteamento, então `src/gateway.ts` verifica
  `Mcp-Method`, `Mcp-Name`, e a versão do protocolo por conta própria.
- Somente os testes Python cobrem a `resources/read` verificação de URI, as rejeições de `Origin`
  e GET, e a demonstração de reserva duplicada com chave nova. O
  gateway TypeScript também rejeita `Origin` cabeçalhos e solicitações que não sejam POST, mas
  nenhum teste TypeScript exercita esses caminhos.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->