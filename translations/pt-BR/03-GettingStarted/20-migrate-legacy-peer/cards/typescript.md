# Cartão de migração do TypeScript

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use este cartão para migrar um servidor e cliente MCP em TypeScript do pacote
`@modelcontextprotocol/sdk` pacote (e versões anteriores) para os
pacotes modulares (2026-07-28). Todos os nomes de API aqui foram conferidos com a
[tag v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
do código-fonte do SDK.

> [!IMPORTANT]
> A etapa 5 foi executada com Node.js 26.14.0 e Python 3.13.14 (2026-12-04). Os
> outros trechos não foram executados separadamente. Seus nomes de API e comportamentos citados
> vêm do código-fonte marcado e da documentação vinculada em cada seção.

Os dois guias oficiais são:

- [Atualização da v1.x para a v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  a migração de pacotes.
- [Compatibilidade com a revisão 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  a migração do protocolo. Os números de linha abaixo referem-se a este arquivo, salvo indicação em contrário.

## Etapa 1: Saia do monólito v1

A v1 incluía tudo em `@modelcontextprotocol/sdk`. A v2 divide isso:

| Pacote | Versão | O que você importa dele |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. O Stdio está no subcaminho `./stdio` : `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. O Stdio está no subcaminho `./stdio` : `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` constantes. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. O adaptador Node tem sua própria sequência de versões. |

Execute o codemod na raiz do pacote, não em `./src`, pois ele também reescreve
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

O codemod trata da maioria das renomeações. As que você vai notar:

- **As importações do Stdio passam para um subcaminho**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` passa a ser
  `@modelcontextprotocol/client/stdio`.
- **O argumento variádico `server.tool()` foi removido**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). Use `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` agora é `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). As falhas locais são `SdkError`, e as falhas HTTP são
  `SdkHttpError` com um tipo `.status`.

## Etapa 2: Só a atualização ainda fala 2025-11-25

A migração de pacotes não altera o protocolo. O guia de atualização diz isso na etapa 7
(`SKILL.md` L38-44): um servidor que ainda chama
`server.connect(new StdioServerTransport())` atende apenas clientes da era 2025, e
"um cliente fixado em 2026-07-28 não consegue se conectar a ele". No lado do cliente,
"Por padrão, `Client.connect()` executa o mesmo handshake de `initialize` handshake
da v1.x, byte por byte" (L43-44).

Portanto, um cliente padrão feito manualmente ainda é um cliente legado:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## Etapa 3: Ative a opção no cliente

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

`VersionNegotiationMode` é `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
e `getNegotiatedProtocolVersion()` estão em `client.ts` L1397 e L1386.

| `mode` | Comportamento diante de um par que só oferece 2025 |
| --- | --- |
| ausente ou `'legacy'` (padrão) | Sem sondagem. `initialize`, como na v1. |
| `'auto'` | Sonda `server/discover`, depois recorre a `initialize`. `getProtocolEra()` retorna `'legacy'`. |
| `{ pin: '2026-07-28' }` | Sem fallback. `connect()` rejeita com `SdkError(EraNegotiationFailed)` (L57-58; "sem fallback no modo pin" em `versionNegotiation.ts` L528-530). |

A linha do modo pin é a regra deste laboratório de que "a falha silenciosa de downgrade não ocorre", incorporada ao SDK.

### O que `'auto'` considera evidência de era

A política de sondagem do guia (L68-89) corresponde às regras da especificação para
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
e
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
de compatibilidade com versões anteriores, e é mais rigorosa do que a do SDK Python 2.3.0 em relação à autenticação:

- **A autenticação nunca determina a era.** "Uma resposta HTTP `401` ou `403` que rejeite a sondagem
  nunca é evidência de era". `connect()` rejeita com um `SdkHttpError` cujo código é
  `ClientHttpAuthentication` ou `ClientHttpForbidden`, e não faz fallback
  (L75-82). No código-fonte, a sondagem classifica isso como `'auth-required'`
  (`versionNegotiation.ts` L410).
- **Um erro 5xx também não é evidência de era.** A rejeição ocorre com
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **Os tempos limite dependem do transporte.** No stdio, nenhuma resposta dentro de `timeoutMs`
  significa legado, então o cliente faz fallback. No HTTP, ele rejeita com
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` fica em
  `versionNegotiation.ts` L53.
- **A sondagem do stdio é executada em um processo irmão.** Em `StdioClientTransport`, o
  SDK faz a sondagem em um segundo processo de curta duração. O processo da própria sessão
  nunca vê `server/discover` (L91-98). O motivo indicado no guia: os servidores rmcp encerram
  com qualquer solicitação que chegue antes de `initialize`. Portanto, uma gravação do protocolo TypeScript
  de um fallback não mostrará a sondagem da forma como o rastreamento Python deste laboratório
  mostra. Grave o processo irmão ou confira `getProtocolEra()`.

O guia também diz quem não deve usar `'auto'`como padrão: ferramentas CLI que iniciam um processo por chamada
e ferramentas de depuração, pois a sondagem altera as transcrições gravadas (L118-123).

## Etapa 4: Atenda às duas eras no servidor

Um servidor criado com `McpServer` não muda. O ponto de entrada, sim.

**Stdio.** Substitua `await server.connect(new StdioServerTransport())` por
`serveStdio(() => buildServer())` de `@modelcontextprotocol/server/stdio`
(L197-213). Passe `{ legacy: 'reject' }` para recusar conexões da era 2025. A
opção é declarada como `legacy?: 'serve' | 'reject'` em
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

**HTTP.** Use `createMcpHandler(factory)` de `@modelcontextprotocol/server`
(L138-155; `createMcpHandler.ts` L682). Por padrão, ele `legacy: 'stateless'`
atende solicitações da era 2025 sem sessões e `'reject'` as recusa
(`createMcpHandler.ts` L168). No Node, envolva-o uma vez com `toNodeHandler(handler)`
de `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129). Se você tiver um servidor HTTP v1 com sessão, direcione o tráfego de 2025 para ele com
`isLegacyRequest(request)` diante de um manipulador `{ legacy: 'reject' }` manipulador
(L157-174).

O próprio SDK
[exemplo de duas eras](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
mostra ambas: `serveStdio(buildServer)` (`server.ts` L47) e
`createMcpHandler(buildServer)` (`server.ts` L50), com um cliente que se conecta
uma vez com `mode: 'legacy'` e outra vez com `mode: 'auto'` (`client.ts` L24-43).

## Etapa 5: Execute a transcrição compartilhada

A solução TypeScript da [lição sobre núcleo sem estado](../../17-stateless-core/solution/typescript/README.md)
já usa `serveStdio(..., { legacy: 'reject' })` e
`createMcpHandler(..., { legacy: 'reject' })` com os pacotes fixados na versão 2.4.0
e o adaptador Node na versão 2.1.2. Use Node.js 26.14.0 e Python 3.13.17. A partir de
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

Espera-se que `Ran 1 test` e `OK`. `npm test` executem esta transcrição após o
próprio `test_protocol.py`da lição, e as execuções de CI de exemplo `npm test`. O teste
reproduz a transcrição compartilhada do
[protocolo](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json), a mesma que
todas as outras linguagens reproduzem.

### Problema conhecido: o Stdio do SDK 2.4.0 verifica a versão apenas ao abrir

A especificação diz que, se um servidor não implementar a versão solicitada, ele
**DEVE** responder com `UnsupportedProtocolVersionError`, e que "o servidor
aceita ou rejeita cada solicitação de forma independente"
([Negociação de versão do protocolo](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

No SDK 2.4.0, `serveStdio` classifica apenas as mensagens de abertura. Depois da
primeira solicitação moderna que não seja `server/discover`, a conexão fica fixada
e as solicitações seguintes são encaminhadas diretamente ao servidor, sem verificação de versão. A
etapa da transcrição `unsupported-version` detectou isso: depois de `tools/list` em
`2026-07-28`, um `tools/list` que alegava `1900-01-01` retornou um resultado em vez
de `-32022`. O manipulador HTTP não é afetado, porque verifica cada solicitação.

O servidor da lição contorna o problema com um pequeno transporte `VersionCheckedStdio`
, passado por meio da opção `serveStdio`do `transport` transporte. O transporte
responde a qualquer solicitação que alegue uma versão não compatível com `-32022` e os valores
`supported` e `requested` , e encaminha todo o resto. Remova
quando uma versão do SDK verificar cada solicitação stdio. **NÃO VERIFICADO:** se uma
versão posterior do SDK corrige isso. Nenhum problema foi registrado no projeto upstream a partir deste
curso.

## Etapa 6: Execute o exercício com par antigo

A solução TypeScript para [pares antigos](../solution/typescript/README.md) executa a versão
`@modelcontextprotocol/client` 2.4.0 diante dos mesmos pares Python congelados que a solução Python e registra todas as mensagens no protocolo. Use Node.js
26.14.0 e Python 3.10 ou posterior. A partir de
Espera-se que
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

e `tests 30` confirmem a tabela de modos da Etapa 3: `pass 30`. Os testes confirmam que o modo
`'auto'` permanece moderno diante de um par 2026-07-28, recorre a `initialize`
para toda resposta legada à sondagem e `{ pin: '2026-07-28' }` rejeita com
`EraNegotiationFailed` antes `initialize`. Eles também observaram os seguintes detalhes,
que os tópicos da Etapa 3 não explicam:

- **A sondagem em processo irmão oculta a era do seu próprio rastreamento.** Com
  `StdioClientTransport`, o rastreamento da sessão não tem `server/discover`, então
  não pode comprovar `2026-07-28` nenhum dos dois. Uma subclasse vazia de
  `StdioClientTransport` faz a sondagem no próprio processo da sessão, onde você pode
  gravá-la.
- **Um 403 pode escapar como `InsufficientScopeError`.** Um 403 simples resulta em
  `SdkHttpError(ClientHttpForbidden)`, mas um 403 com
  `error="insufficient_scope"` e sem provedor OAuth resulta em
  `InsufficientScopeError`, que não é um `SdkError`. Nenhum dos dois envia
  `initialize`.
- **No stdio, um erro de permissão na sondagem realmente seleciona uma versão.** Se a
  sondagem receber `-32010`, `'auto'` trata isso como legado e envia `initialize`.
  Use o modo pin ou recuse você mesmo o fallback, como a solução
  `refusePermissionFallback()` faz. Essa proteção é uma prática deste laboratório, não
  uma regra da especificação.
- **A validação da saída precisa de `listTools()` primeiro.** `callTool()` rejeita
  conteúdo estruturado que viola o `outputSchema`da ferramenta, em ambas as versões, mas
  somente quando uma chamada anterior `listTools()` armazenou o esquema em cache.

Volte para a [visão geral da lição](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->