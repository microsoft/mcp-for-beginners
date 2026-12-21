# Cartão de migração de TypeScript

> Esta lição destina-se à [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilize este cartão para migrar um servidor e cliente MCP de TypeScript da
`@modelcontextprotocol/sdk` package (e anteriores a 2025-11-25) para os
pacotes modulares (2026-07-28). Todos os nomes de API aqui foram verificados na
[tag v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
do código-fonte do SDK.

> [!IMPORTANT]
> O passo 5 foi executado com Node.js 26.14.0 e Python 3.13.14 (2026-12-04). Os
> outros exemplos de código não foram executados separadamente. Os nomes das API e o comportamento citado
> provêm do código-fonte etiquetado e da documentação ligada em cada secção.

Os dois guias oficiais são:

- [Atualizar da v1.x para a v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  a mudança de pacote.
- [Suporte à revisão de 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  a mudança do protocolo. Os números de linha abaixo referem-se a este ficheiro, salvo indicação em contrário.

## Passo 1: Abandonar o monólito v1

A v1 incluía tudo em `@modelcontextprotocol/sdk`. A v2 divide-o:

| Pacote | Versão | O que importa dele |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. O Stdio está no `./stdio` subcaminho: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. O Stdio está no `./stdio` subcaminho: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` constantes. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. O adaptador Node tem a sua própria sequência de versões. |

Execute o codemod na raiz do pacote, não em `./src`porque também reescreve
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

O codemod trata da maioria das renomeações. As que vai notar:

- **As importações de Stdio passam para um subcaminho**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` passa a
  `@modelcontextprotocol/client/stdio`.
- **O método variádico `server.tool()` foi removido**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). Utilize `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` passa agora a ser `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). As falhas locais são `SdkError`, e as falhas HTTP são
  `SdkHttpError` com um tipo definido `.status`.

## Passo 2: Só a atualização continua a falar 2025-11-25

A mudança de pacotes não altera o protocolo. O guia de atualização diz isso no passo 7
(`SKILL.md` L38-44): um servidor que continua a chamar
`server.connect(new StdioServerTransport())` serve apenas clientes da era 2025, e
«um cliente fixado em 2026-07-28 não consegue ligar-se a ele». Do lado do cliente,
«Por predefinição, `Client.connect()` executa o mesmo `initialize` handshake de 2025
que a v1.x, byte por byte» (L43-44).

Assim, um cliente predefinido criado manualmente continua a ser um cliente legado:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## Passo 3: Ativar no cliente

Adicione `versionNegotiation` às opções do cliente (L47-58;
`packages/client/src/client/client.ts` L234):

```typescript
const client = new Client(
    { name: 'migration-lab', version: '1.0.0' },
    { versionNegotiation: { mode: 'auto', probe: { timeoutMs: 5000 } } }
);
await client.connect(transport);
client.getProtocolEra(); // 'modern' | 'legacy'
client.getNegotiatedProtocolVersion(); // '2026-07-28' against a modern server
```

`VersionNegotiationMode` está em `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
e `getNegotiatedProtocolVersion()` estão em `client.ts` L1397 e L1386.

| `mode` | Comportamento perante um par que só suporta 2025 |
| --- | --- |
| ausente ou `'legacy'` (predefinido) | Sem sondagem. `initialize`, como na v1. |
| `'auto'` | Sonda `server/discover`, depois recorre a `initialize`. `getProtocolEra()` devolve `'legacy'`. |
| `{ pin: '2026-07-28' }` | Sem recurso alternativo. `connect()` rejeita com `SdkError(EraNegotiationFailed)` (L57-58; «sem recurso alternativo no modo de fixação» em `versionNegotiation.ts` L528-530). |

A linha do modo de fixação é a regra «a degradação silenciosa falha» deste exercício, integrada no SDK.

### O que `'auto'` considera indício de era

A política de sondagem do guia (L68-89) corresponde às regras da especificação para
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
e
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
relativas à compatibilidade com versões anteriores, e é mais rigorosa do que a do SDK Python 2.3.0 no que toca à autenticação:

- **A autenticação nunca determina a era.** «Um erro HTTP `401` ou `403` uma rejeição da sondagem
  nunca é indício de era». `connect()` rejeita com um `SdkHttpError` cujo código é
  `ClientHttpAuthentication` ou `ClientHttpForbidden`, e não recorre a uma alternativa
  (L75-82). No código-fonte, a sondagem classifica-o como `'auth-required'`
  (`versionNegotiation.ts` L410).
- **Um erro 5xx também não é indício de era.** Rejeita com
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **Os tempos-limite dependem do transporte.** No stdio, a ausência de resposta dentro de `timeoutMs`
  significa que é legado, pelo que o cliente recorre a uma alternativa. Em HTTP, rejeita com
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` está em
  `versionNegotiation.ts` L53.
- **A sondagem stdio é executada num processo irmão.** Em `StdioClientTransport`, o
  SDK faz a sondagem a partir de um segundo processo de curta duração. O próprio processo da sessão
  nunca vê `server/discover` (L91-98). O motivo indicado no guia: os servidores rmcp terminam
  perante qualquer pedido recebido antes de `initialize`. Por isso, uma gravação do protocolo de TypeScript
  de uma utilização alternativa não mostrará a sondagem como acontece no rastreio Python deste exercício.
  Grave o processo irmão ou verifique `getProtocolEra()`.

O guia também indica quem não deve utilizar por predefinição `'auto'`: ferramentas CLI que criam um processo por invocação
e ferramentas de depuração, porque a sondagem altera as transcrições gravadas (L118-123).

## Passo 4: Servir ambas as eras no servidor

Criado sobre `McpServer` não muda. O ponto de entrada, sim.

**Stdio.** Substitua `await server.connect(new StdioServerTransport())` por
`serveStdio(() => buildServer())` de `@modelcontextprotocol/server/stdio`
(L197-213). Passe `{ legacy: 'reject' }` para recusar ligações da era 2025. A
opção está declarada como `legacy?: 'serve' | 'reject'` em
`packages/server/src/server/serveStdio.ts` L98, e `serveStdio` está em L375.

```typescript
// Before: v1 stdio entry point
import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
await server.connect(new StdioServerTransport());

// After: one factory, both eras (or legacy: 'reject' for 2026-07-28 only)
import { McpServer } from '@modelcontextprotocol/server';
import { serveStdio } from '@modelcontextprotocol/server/stdio';
await serveStdio(() => buildServer());
```

**HTTP.** Utilize `createMcpHandler(factory)` de `@modelcontextprotocol/server`
(L138-155; `createMcpHandler.ts` L682). Por predefinição, `legacy: 'stateless'`
serve pedidos da era 2025 sem sessões e `'reject'` recusa-os
(`createMcpHandler.ts` L168). Em Node, envolva-o uma vez com `toNodeHandler(handler)`
de `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129). Se tiver um servidor HTTP v1 com sessões, encaminhe o tráfego de 2025 para ele com
`isLegacyRequest(request)` à frente de um `{ legacy: 'reject' }` processador
(L157-174).

O próprio
[exemplo de ambas as eras](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
do SDK mostra ambas: `serveStdio(buildServer)` (`server.ts` L47) e
`createMcpHandler(buildServer)` (`server.ts` L50), com um cliente que se liga
uma vez com `mode: 'legacy'` e outra vez com `mode: 'auto'` (`client.ts` L24-43).

## Passo 5: Executar a transcrição partilhada

A [solução TypeScript da lição sobre o núcleo sem estado](../../17-stateless-core/solution/typescript/README.md)
já utiliza `serveStdio(..., { legacy: 'reject' })` e
`createMcpHandler(..., { legacy: 'reject' })` com os pacotes fixados na versão 2.4.0
e o adaptador Node na versão 2.1.2. Utilize Node.js 26.14.0 e Python 3.13.17. A partir de
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

Espere que `Ran 1 test` e `OK`. `npm test` executem esta transcrição após o
próprio `test_protocol.py`da lição, e que a CI de exemplo execute `npm test`. O teste
reproduz a
[transcrição do protocolo](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json), a mesma que
todos os outros idiomas reproduzem.

### Problema conhecido: o stdio do SDK 2.4.0 verifica a versão apenas durante a abertura

A especificação diz que, se um servidor não implementar a versão solicitada,
**TEM DE** responder com `UnsupportedProtocolVersionError`, e que «o servidor
aceita ou rejeita cada pedido de forma independente»
([Negociação da versão do protocolo](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

No SDK 2.4.0, `serveStdio` classifica apenas as mensagens de abertura. Depois do
primeiro pedido moderno que não seja `server/discover`, a ligação fica fixada
e os pedidos seguintes são encaminhados diretamente para o servidor, sem verificação da versão. O
passo da transcrição `unsupported-version` detetou esta situação: depois de `tools/list` em
`2026-07-28`, um `tools/list` que afirmava `1900-01-01` devolveu um resultado em vez de
. O processador HTTP não é afetado, porque verifica todos os pedidos. `-32022`O processador HTTP não é afetado, porque verifica todos os pedidos.

O servidor da lição contorna o problema com um pequeno `VersionCheckedStdio`
transporte, passado através da opção `serveStdio`de `transport` O transporte
responde a qualquer pedido que indique uma versão não suportada com `-32022` e os valores
`supported` e `requested` , e encaminha todo o resto. Remova
quando uma versão do SDK verificar todos os pedidos stdio. **NÃO VERIFICADO:** se uma
versão posterior do SDK corrige isto. Não foi comunicado nenhum problema ao projeto a montante com base neste
curso.

## Passo 6: Executar o exercício com pares antigos

A [solução TypeScript para pares antigos](../solution/typescript/README.md) executa a
`@modelcontextprotocol/client` versão 2.4.0 com os mesmos pares Python congelados que a
solução Python e regista todas as mensagens no protocolo. Utilize Node.js
26.14.0 e Python 3.10 ou posterior. A partir de
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

Espere que `tests 30` e `pass 30`. Os testes confirmam a tabela de modos do passo 3:
`'auto'` mantém-se moderna perante um par de 2026-07-28, recorre a `initialize`
para qualquer resposta de sondagem legada e `{ pin: '2026-07-28' }` rejeita com
`EraNegotiationFailed` antes de `initialize`. Também observaram estes detalhes,
que os pontos do passo 3 não especificam:

- **A sondagem do processo irmão oculta a era do seu próprio rastreio.** Com
  `StdioClientTransport`, o rastreio da sessão não contém `server/discover`, pelo que
  não consegue provar `2026-07-28` nenhuma das coisas. Uma subclasse vazia de
  `StdioClientTransport` faz a sondagem no próprio processo da sessão, onde pode
  registá-la.
- **Um 403 pode escapar como `InsufficientScopeError`.** Um 403 simples produz
  `SdkHttpError(ClientHttpForbidden)`, mas um 403 com
  `error="insufficient_scope"` e sem fornecedor OAuth produz
  `InsufficientScopeError`, que não é um `SdkError`. Nenhum dos dois envia
  `initialize`.
- **Em stdio, um erro de permissão na sondagem determina efetivamente uma era.** Se a
  sonda receber `-32010`, `'auto'` considera-o legado e envia `initialize`.
  Use o modo de fixação ou recuse você próprio a alternativa, como a solução
  `refusePermissionFallback()` também faz. Essa proteção é uma prática deste laboratório, não
  uma regra da especificação.
- **A validação da saída precisa de `listTools()` primeiro.** `callTool()` rejeita
  conteúdo estruturado que viola o contrato da ferramenta `outputSchema`, em ambas as eras, mas
  apenas quando um elemento anterior `listTools()` tinha colocado o esquema em cache.

Volte à [visão geral da lição](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->