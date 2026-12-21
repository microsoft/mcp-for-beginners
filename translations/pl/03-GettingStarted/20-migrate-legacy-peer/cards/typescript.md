# Karta migracji TypeScript

> Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Użyj tej karty, aby przenieść serwer i klienta MCP w TypeScript z wersji v1
`@modelcontextprotocol/sdk` pakietu (z 2025-11-25 i wcześniejszych) do
modularnych pakietów (2026-07-28). Każda nazwa API tutaj została sprawdzona względem
[tagu v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
źródeł SDK.

> [!IMPORTANT]
> Krok 5 uruchomiono z Node.js 26.14.0 i Pythonem 3.13.14 (2026-12-04).
> Pozostałe fragmenty kodu nie były uruchamiane osobno. Nazwy API i opisane zachowanie
> pochodzą ze źródeł oznaczonych tagiem oraz dokumentacji, do których prowadzą linki w poszczególnych sekcjach.

Dwa oficjalne przewodniki to:

- [Aktualizacja z v1.x do v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  zmiana pakietu.
- [Obsługa rewizji z 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  zmiana protokołu. Numery wierszy poniżej odnoszą się do tego pliku, o ile nie zaznaczono inaczej.

## Krok 1: Opuść monolityczny pakiet v1

W v1 wszystko było dostarczane w `@modelcontextprotocol/sdk`. W v2 zostało to podzielone:

| Pakiet | Wersja | Co z niego importujesz |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio znajduje się w podścieżce `./stdio` : `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio znajduje się w podścieżce `./stdio` : `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` stałe. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. Adapter Node ma własną numerację wersji. |

Uruchom codemod w katalogu głównym pakietu, a nie w `./src`, ponieważ przepisuje również
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

Codemod obsługuje większość zmian nazw. Te, które zauważysz:

- **Importy stdio przenoszą się do podścieżki**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` staje się
  `@modelcontextprotocol/client/stdio`.
- **Wariant `server.tool()` z wieloma argumentami został usunięty**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). Użyj `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` ma teraz postać `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). Błędy lokalne są typu `SdkError`, a błędy HTTP typu
  `SdkHttpError` z typowanym `.status`.

## Krok 2: Sama aktualizacja nadal obsługuje wersję 2025-11-25

Zmiana pakietów nie zmienia komunikacji sieciowej. Przewodnik aktualizacji potwierdza to w kroku 7
(`SKILL.md` L38-44): serwer, który nadal wywołuje
`server.connect(new StdioServerTransport())` obsługuje wyłącznie klientów z 2025 r., a
„klient przypięty do 2026-07-28 nie może się z nim połączyć”. Po stronie klienta
„Domyślnie `Client.connect()` wykonuje to samo uzgadnianie `initialize` wersji
co v1.x, bajt w bajt” (L43-44).

Zatem klient zbudowany ręcznie, z domyślną konfiguracją, nadal jest klientem starszej wersji:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## Krok 3: Włącz obsługę po stronie klienta

Dodaj `versionNegotiation` do opcji klienta (L47-58;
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

`VersionNegotiationMode` znajduje się w `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
a `getNegotiatedProtocolVersion()` znajdują się w `client.ts` L1397 i L1386.

| `mode` | Co się dzieje w przypadku komunikacji z węzłem obsługującym tylko wersję 2025 |
| --- | --- |
| brak lub `'legacy'` (domyślny) | Bez sondowania. `initialize`, tak jak w v1. |
| `'auto'` | Sondowanie `server/discover`, a następnie przejście na tryb `initialize`. `getProtocolEra()` zwraca `'legacy'`. |
| `{ pin: '2026-07-28' }` | Bez przejścia awaryjnego. `connect()` odrzuca z `SdkError(EraNegotiationFailed)` (L57-58; „brak przejścia awaryjnego w trybie przypięcia” w `versionNegotiation.ts` L528-530). |

Wiersz dotyczący przypięcia to reguła tego laboratorium „cicha degradacja kończy się niepowodzeniem”, wbudowana w SDK.

### Co `'auto'` uznaje za dowód epoki protokołu

Polityka sondowania z przewodnika (L68-89) jest zgodna z regułami zgodności wstecznej specyfikacji dla
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
i
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
, a w kwestii uwierzytelniania jest bardziej rygorystyczna niż Python SDK 2.3.0:

- **Uwierzytelnianie nigdy nie decyduje o wyborze epoki.** „Żądanie HTTP `401` lub `403` odrzucenie sondowania nigdy nie stanowi
  dowodu epoki protokołu”. `connect()` odrzuca z `SdkHttpError` którego kod to
  `ClientHttpAuthentication` lub `ClientHttpForbidden`, i nie przechodzi awaryjnie na inny tryb
  (L75-82). W kodzie źródłowym sonda klasyfikuje je jako `'auth-required'`
  (`versionNegotiation.ts` L410).
- **Odpowiedź 5xx również nie stanowi dowodu epoki protokołu.** Odrzuca z
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **Limity czasu zależą od transportu.** W stdio brak odpowiedzi w ciągu `timeoutMs`
  oznacza starszą wersję, więc klient przechodzi awaryjnie na tryb zgodności. W HTTP odrzuca z
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` znajduje się w
  `versionNegotiation.ts` L53.
- **Sonda stdio działa w osobnym procesie.** W przypadku `StdioClientTransport`,
  SDK sonduje z krótkotrwałego, drugiego procesu. Własny proces sesji
  nigdy nie widzi `server/discover` (L91-98). Przewodnik wyjaśnia, że serwery rmcp kończą działanie
  przy każdym żądaniu, które nadejdzie przed `initialize`. Dlatego zapis komunikacji TypeScript
  po awaryjnym przejściu na inny tryb nie pokaże sondowania tak jak ślad Pythona z tego laboratorium
  . Zapisz działanie procesu pomocniczego albo sprawdź `getProtocolEra()`.

Przewodnik wskazuje też, kto nie powinien domyślnie włączać `'auto'`: CLI uruchamiane dla każdego wywołania
oraz narzędzia debugujące, ponieważ sonda zmienia zapisane transkrypcje (L118-123).

## Krok 4: Obsłuż obie epoki po stronie serwera

Serwer zbudowany na `McpServer` nie wymaga zmian. Zmienia się jego punkt wejścia.

**Stdio.** Zastąp `await server.connect(new StdioServerTransport())` przez
`serveStdio(() => buildServer())` z `@modelcontextprotocol/server/stdio`
(L197-213). Przekaż `{ legacy: 'reject' }` , aby odrzucać połączenia z epoki 2025. Opcja
jest zadeklarowana jako `legacy?: 'serve' | 'reject'` w
`packages/server/src/server/serveStdio.ts` L98, a `serveStdio` znajduje się w L375.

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

**HTTP.** Użyj `createMcpHandler(factory)` z `@modelcontextprotocol/server`
(L138-155; `createMcpHandler.ts` L682). Domyślnie `legacy: 'stateless'`
obsługuje żądania z epoki 2025 bez sesji, a `'reject'` odrzuca je
(`createMcpHandler.ts` L168). W Node opakuj go raz przy użyciu `toNodeHandler(handler)`
z `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129). Jeśli masz serwer HTTP z sesjami z v1, kieruj do niego ruch z epoki 2025, używając
`isLegacyRequest(request)` przed `{ legacy: 'reject' }` procedurą obsługi
(L157-174).

Własny przykład SDK
[obsługujący obie epoki](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
pokazuje oba warianty: `serveStdio(buildServer)` (`server.ts` L47) oraz
`createMcpHandler(buildServer)` (`server.ts` L50), a klient łączy się
raz przy użyciu `mode: 'legacy'` i raz przy użyciu `mode: 'auto'` (`client.ts` L24-43).

## Krok 5: Uruchom wspólną transkrypcję

Rozwiązanie TypeScript do lekcji o [bezstanowym rdzeniu](../../17-stateless-core/solution/typescript/README.md)
już korzysta z `serveStdio(..., { legacy: 'reject' })` i
`createMcpHandler(..., { legacy: 'reject' })` przypiętymi do wersji 2.4.0
oraz adapterem Node w wersji 2.1.2. Użyj Node.js 26.14.0 i Python 3.13.17. Uruchom z
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

Spodziewaj się, że `Ran 1 test` i `OK`. `npm test` uruchomią tę transkrypcję po własnym kroku
lekcji `test_protocol.py`, a przykładowe uruchomienia CI `npm test`. Test
odtwarza wspólną
[transkrypcję komunikacji sieciowej](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json), tę samą, którą
odtwarzają wszystkie pozostałe języki.

### Znany problem: stdio w SDK 2.4.0 sprawdza wersję tylko podczas nawiązywania połączenia

Specyfikacja stanowi, że jeśli serwer nie obsługuje żądanej wersji, powinien
**MUSI** odpowiedzieć `UnsupportedProtocolVersionError`, a „serwer
akceptuje lub odrzuca każde żądanie niezależnie od pozostałych”
([Negocjacja wersji protokołu](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

W SDK 2.4.0 `serveStdio` klasyfikuje tylko początkowe komunikaty. Po
pierwszym nowoczesnym żądaniu, które nie jest `server/discover`, połączenie zostaje przypięte
i kolejne żądania trafiają bezpośrednio do serwera bez sprawdzania wersji. Wykrył to
krok `unsupported-version` transkrypcji: po `tools/list` w
`2026-07-28`, serwer `tools/list` deklarujący `1900-01-01` zwrócił wynik zamiast
błędu `-32022`. Nie dotyczy to procedury obsługi HTTP, ponieważ sprawdza ona każde żądanie.

Serwer z lekcji obchodzi ten problem za pomocą niewielkiego `VersionCheckedStdio`
transportu, przekazywanego przez opcję `serveStdio`transportu `transport` . Ten transport
odpowiada na każde żądanie deklarujące nieobsługiwaną wersję za pomocą `-32022` oraz wartości
`supported` i `requested` , a pozostałe przekazuje dalej. Usuń
go, gdy wydanie SDK będzie sprawdzać każde żądanie stdio. **NIEZWERYFIKOWANE:** czy późniejsze wydanie
SDK naprawi ten problem. W ramach tego kursu nie zgłoszono go jako problemu w repozytorium źródłowym.
kursu.

## Krok 6: Wykonaj ćwiczenie ze starszym węzłem

Rozwiązanie TypeScript [do ćwiczenia ze starszym węzłem](../solution/typescript/README.md) uruchamia
`@modelcontextprotocol/client` wersję 2.4.0 w połączeniu z tymi samymi zamrożonymi węzłami Pythona co
rozwiązanie w Pythonie i zapisuje każdą wiadomość przesyłaną przez sieć. Użyj Node.js
26.14.0 i Pythona w wersji 3.10 lub nowszej. Uruchom z
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

Spodziewaj się, że `tests 30` oraz `pass 30`. Testy potwierdzają tabelę trybów z kroku 3:
`'auto'` pozostaje w trybie nowoczesnym w przypadku węzła z 2026-07-28, przechodzi awaryjnie na `initialize`
przy każdej odpowiedzi na sondowanie wskazującej starszą wersję, a `{ pin: '2026-07-28' }` odrzuca z
`EraNegotiationFailed` przed `initialize`. Zaobserwowano też następujące szczegóły,
których nie opisują punkty w kroku 3:

- **Sonda procesu pomocniczego ukrywa epokę przed własnym śladem.** W przypadku
  `StdioClientTransport`, ślad sesji nie zawiera `server/discover`, więc
  nie może tego potwierdzić `2026-07-28` . Pusta podklasa
  `StdioClientTransport` sonduje w procesie samej sesji, w którym można
  to zapisać.
- **Odpowiedź 403 może zostać przekazana jako `InsufficientScopeError`.** Zwykła odpowiedź 403 daje
  `SdkHttpError(ClientHttpForbidden)`, ale odpowiedź 403 z
  `error="insufficient_scope"` i bez dostawcy OAuth daje
  `InsufficientScopeError`, co nie jest `SdkError`. Żadna z nich nie wysyła
  `initialize`.
- **W przypadku stdio błąd uprawnień podczas sondowania rzeczywiście wybiera epokę.** Jeśli
  sonda otrzyma `-32010`, `'auto'` traktuje to jako starszą wersję i wysyła `initialize`.
  Użyj trybu przypinania albo samodzielnie odmów zastosowania mechanizmu awaryjnego, zgodnie z rozwiązaniem
  `refusePermissionFallback()` — tak właśnie działa. Ta osłona to praktyka stosowana w tym laboratorium, a nie
  zasada specyfikacji.
- **Walidacja danych wyjściowych wymaga `listTools()` najpierw.** `callTool()` odrzuca
  ustrukturyzowane treści naruszające `outputSchema`, w obu epokach, ale
  tylko wtedy, gdy wcześniejszy `listTools()` zapisał schemat w pamięci podręcznej.

Wróć do [przeglądu lekcji](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->