# MCP Apps

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Poziom:** Zaawansowany; opcjonalnie. **Szacowany czas:** 60–120 minut, nie licząc
konfiguracji. **Wymagania wstępne:** Zbuduj i przetestuj serwer w
[głównej ścieżce nauki](../README.md#your-learning-path).

**Ścieżka opcjonalna:** Poznaj
[elicitation MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md) lub
wróć do [ścieżki nauki](../README.md#your-learning-path).

MCP Apps pozwala serwerowi udostępniać interaktywny interfejs obok wyniku
narzędzia. Zgodny host może wyświetlić ten interfejs, dzięki czemu osoba ucząca się może pracować
z wynikiem bez tworzenia osobnego interfejsu użytkownika.

## Przegląd

Ta lekcja przedstawia rozszerzenie MCP Apps i pokazuje, jak zbudować oraz
wypróbować prostą aplikację w zgodnym hoście.

## Cele nauki

Aby uruchomić kompletny przykład w TypeScript z `code/typescript/my-app`, uruchom
`npm ci` a następnie `npm test` z tego katalogu. Test kompiluje interfejs użytkownika
i używa oficjalnego klienta SDK przez stdio, aby wywołać każde narzędzie i odczytać każdy
zasób. Przykłady korzystają z modularnego SDK 2.4.0, rozszerzenia MCP Apps 2.0.4
i protokołu `2026-07-28`.

Po ukończeniu tej lekcji będziesz umieć:

- Wyjaśnić, czym są MCP Apps.
- Określić, kiedy używać MCP Apps.
- Tworzyć i integrować własne MCP Apps.

## MCP Apps — jak to działa

Ideą MCP Apps jest udostępnianie odpowiedzi, która zasadniczo jest komponentem do wyświetlenia. Taki komponent może zawierać zarówno elementy wizualne, jak i interaktywne, np. klikane przyciski, dane wprowadzane przez użytkownika i inne. Zacznijmy od strony serwera i naszego serwera MCP. Aby utworzyć komponent MCP App, trzeba stworzyć narzędzie, a także zasób aplikacji. Te dwie części łączy resourceUri. 
Poniższe fragmenty przedstawiają poszczególne elementy; skorzystaj z
[kompletnego przykładu](./code/typescript/README.md) zawierającego wszystkie importy, rejestracje zasobów
i instrukcje uruchamiania.

Oto przykład. Spróbujmy zobrazować, co jest potrzebne i za co odpowiadają poszczególne elementy:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

Ten schemat przedstawia architekturę tworzenia komponentu i jego logiki.

```mermaid
flowchart LR
  subgraph Backend[Backend: MCP Server]
    T["Register tools: registerAppTool()"]
    C["Register component resource: registerAppResource()"]
    U[resourceUri]
    T --- U
    C --- U
  end

  subgraph Parent[Parent Web Page]
    H[Host application]
    IFRAME[IFrame container]
    H -->|Inject MCP App UI| IFRAME
  end

  subgraph Frontend[Frontend: MCP App inside IFrame]
    UI["User interface: mcp-app.html"]
    EH["Event handlers: src/mcp-app.ts"]
    UI --> EH
  end

  IFRAME --> UI
  EH -->|Click triggers server tool call| T
  T -->|Tool result data| EH
  EH -->|Send message to parent page| H
```

Opiszmy teraz obowiązki odpowiednio backendu i frontendu.

### Backend

Musimy tu zrobić dwie rzeczy:

- Zarejestrować narzędzia, z którymi chcemy wchodzić w interakcję.
- Zdefiniować komponent. 

**Rejestrowanie narzędzia**

```typescript
registerAppTool(
    server,
    "get-time",
    {
      title: "Get Time",
      description: "Returns the current server time.",
      inputSchema: zod.object({}),
      _meta: { ui: { resourceUri } }, // Links this tool to its UI resource
    },
    async () => {
      const time = new Date().toISOString();
      return { content: [{ type: "text", text: time }] };
    },
  );

```

Powyższy kod opisuje działanie narzędzia o nazwie `get-time`. Nie przyjmuje ono danych wejściowych, ale zwraca aktualny czas. Możemy też zdefiniować `inputSchema` dla narzędzi, które muszą przyjmować dane od użytkownika. 

**Rejestrowanie komponentu**

W tym samym pliku musimy również zarejestrować komponent:

```typescript
const resourceUri = "ui://get-time/mcp-app.html";

// Register the resource, which returns the bundled HTML/JavaScript for the UI.
registerAppResource(
  server,
  resourceUri,
  resourceUri,
  { mimeType: RESOURCE_MIME_TYPE },
  async () => {
    const html = await fs.readFile(path.join(DIST_DIR, "mcp-app.html"), "utf-8");

    return {
    contents: [
        { uri: resourceUri, mimeType: RESOURCE_MIME_TYPE, text: html },
    ],
    };
  },
);
```

Zwróć uwagę, że wspominamy o `resourceUri` w celu połączenia komponentu z jego narzędziami. Warto też zwrócić uwagę na funkcję zwrotną, która wczytuje plik UI i zwraca komponent.

### Frontend komponentu

Podobnie jak w backendzie, są tu dwa elementy:

- Frontend napisany w czystym HTML.
- Kod obsługujący zdarzenia i określający, co należy zrobić, np. wywołać narzędzia lub wysłać wiadomość do okna nadrzędnego.

**Interfejs użytkownika**

Przyjrzyjmy się interfejsowi użytkownika.

```html
<!-- mcp-app.html -->
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <title>Get Time App</title>
  </head>
  <body>
    <p>
      <strong>Server Time:</strong> <code id="server-time">Loading...</code>
    </p>
    <button id="get-time-btn">Get Server Time</button>
    <script type="module" src="/src/mcp-app.ts"></script>
  </body>
</html>
```

**Podłączanie obsługi zdarzeń**

Ostatnim elementem jest podłączenie obsługi zdarzeń. Oznacza to wskazanie, które części naszego interfejsu wymagają obsługi zdarzeń i co zrobić, gdy zdarzenia wystąpią:

```typescript
// mcp-app.ts

import { App } from "@modelcontextprotocol/ext-apps";

// Get element references
const serverTimeEl = document.getElementById("server-time")!;
const getTimeBtn = document.getElementById("get-time-btn")!;

// Create app instance
const app = new App({ name: "Get Time App", version: "1.0.0" });

// Handle tool results from the server. Set before `app.connect()` to avoid
// missing the initial tool result.
app.ontoolresult = (result) => {
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
};

// Wire up button click
getTimeBtn.addEventListener("click", async () => {
  // `app.callServerTool()` lets the UI request fresh data from the server
  const result = await app.callServerTool({ name: "get-time", arguments: {} });
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
});

// Connect to host
app.connect();
```

Jak widać powyżej, to zwykły kod przypisujący obsługę zdarzeń do elementów DOM. Warto zwrócić uwagę na wywołanie `callServerTool` które ostatecznie wywołuje narzędzie w backendzie.

## Hosty z obsługą MCP Apps i bez niej

MCP Apps to opcjonalne, stabilne rozszerzenie o nazwie `io.modelcontextprotocol/ui`.
Host, który je obsługuje, deklaruje rozszerzenie w
`io.modelcontextprotocol/clientCapabilities` w każdym żądaniu. Przegląd
[rozszerzeń](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
zaleca traktować brak deklaracji rozszerzenia jako brak jego obsługi oraz wskazuje, że serwer udostępniający
narzędzia wzbogacone o interfejs użytkownika powinien nadal zwracać przydatną treść tekstową klientom, które
nie obsługują rozszerzenia interfejsu użytkownika.

| Etap | Host deklarujący `io.modelcontextprotocol/ui` | Host bez rozszerzenia |
| --- | --- | --- |
| Wyświetlanie listy narzędzi | Odczytuje `_meta.ui.resourceUri` i może wstępnie wczytać `ui://` zasób. | Widok zwykłego narzędzia, bez możliwości wykorzystania metadanych interfejsu użytkownika. |
| Wywołanie narzędzia | Wyświetla zasób interfejsu użytkownika, zwykle w izolowanym elemencie iframe, który stosuje `_meta.ui.csp`i przekazuje mu wynik. | Wyświetla tylko `content`narzędzia, np. ciąg zawierający godzinę zwrócony przez `get-time`. |
| Dalsze działania | Aplikacja wywołuje `callServerTool()` za pośrednictwem hosta. | Model lub użytkownik wywołuje narzędzia bezpośrednio. |
| Co serwer może zakładać | Tylko to, że rozszerzenie zostało zadeklarowane. Host nadal może zdecydować, że go nie wyświetli. | Nic na temat wyświetlania. Wynik tekstowy musi być zrozumiały samodzielnie. |

Każde narzędzie w przykładzie z tej lekcji zwraca wynik tekstowy, więc działa on również w
hoście, który nie potrafi wyświetlić interfejsu. Test
[serwera](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) korzysta ze zwykłego klienta SDK,
który nie deklaruje rozszerzenia UI, wywołuje każde narzędzie i sprawdza tekst
w każdym wyniku. Dobrą praktyką jest nieumieszczanie informacji wyłącznie w interfejsie oraz
niezakładanie, że obsługa protokołu `2026-07-28` oznacza obsługę MCP Apps; sprawdzaj
zamiast tego, czy rozszerzenie zostało zadeklarowane.

## Obsługa danych wejściowych użytkownika

Do tej pory widzieliśmy komponent z przyciskiem, który po kliknięciu wywołuje narzędzie. Sprawdźmy, czy możemy dodać więcej elementów interfejsu, na przykład pole tekstowe, i przekazywać argumenty do narzędzia. Zaimplementujmy funkcję FAQ. Oto jak powinna działać:

- Powinien być przycisk i pole tekstowe, w którym użytkownik wpisze słowo kluczowe do wyszukania, na przykład „wysyłka”. Powinno to wywołać narzędzie w backendzie, które wyszuka dane w FAQ.
- Narzędzie obsługujące opisane wyszukiwanie w FAQ.

Najpierw dodajmy niezbędną obsługę w backendzie:

```typescript
const faq: { [key: string]: string } = {
    "shipping": "Our standard shipping time is 3-5 business days.",
    "return policy": "You can return any item within 30 days of purchase.",
    "warranty": "All products come with a 1-year warranty covering manufacturing defects.",
  }

const faqResourceUri = "ui://get-faq/mcp-faq.html";

registerAppTool(
    server,
    "get-faq",
    {
      title: "Search FAQ",
      description: "Searches the FAQ for relevant answers.",
      inputSchema: zod.object({
        query: zod.string().default("shipping"),
      }),
      _meta: { ui: { resourceUri: faqResourceUri } }, // Links this tool to its UI resource
    },
    async ({ query }) => {
      const answer: string = faq[query.toLowerCase()] || "Sorry, I don't have an answer for that.";
      return { content: [{ type: "text", text: answer }] };
    },
  );
```

Widzimy tu, jak wypełniamy `inputSchema` i przypisujemy mu `zod` schemat, jak poniżej:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

W powyższym schemacie deklarujemy parametr wejściowy o nazwie `query` i określamy, że jest opcjonalny, a jego wartością domyślną jest „shipping”. 

Dobrze, przejdźmy do *mcp-app.html* i zobaczmy, jaki interfejs musimy utworzyć:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

Widoczna etykieta opisuje pole wejściowe. Następnie podłączmy obsługę zdarzeń w
*mcp-app.ts*:

```typescript
const getFaqBtn = document.getElementById("get-faq-btn")!;
const faqQueryInput = document.getElementById("faq-query") as HTMLInputElement;
const faqResponseEl = document.getElementById("faq-response")!;

getFaqBtn.addEventListener("click", async () => {
  const query = faqQueryInput.value;
  const result = await app.callServerTool({ name: "get-faq", arguments: { query } });
  const faq = result.content?.find((c) => c.type === "text")?.text;
  faqResponseEl.textContent = faq ?? "[ERROR]";
});
```

W powyższym kodzie:

- Tworzymy odwołania do interaktywnych elementów interfejsu użytkownika.
- Obsługujemy kliknięcie przycisku, pobieramy wartość z pola wejściowego i wywołujemy `app.callServerTool()` z `name` oraz `arguments` — przy czym ten ostatni przekazuje `query` jako wartość. 

Wywołanie `callServerTool` powoduje wysłanie wiadomości do okna nadrzędnego, które następnie wywołuje serwer MCP.

### Wypróbuj

Po wypróbowaniu powinniśmy zobaczyć następujący rezultat:
Te obrazy przedstawiają przykład; wygląd interfejsów hostów może się różnić.

![Pole zapytania FAQ z komunikatem o wczytywaniu i przyciskiem Get FAQ Response](../../../../translated_images/pl/faq.f78abe6b2cc68c83.webp)

a tutaj wypróbowujemy zapytanie z tekstem „gwarancja”

![Zapytanie o gwarancję z odpowiedzią o rocznej gwarancji i godziną serwera](../../../../translated_images/pl/faq-input.3e276f1c3d7e061e.webp)

Aby uruchomić ten kod, przejdź do sekcji [Kod](./code/README.md)

## Testowanie w Visual Studio Code

Gdy serwer przykładowy jest uruchomiony, wybierz **Copilot** jako sesję VS Code
docelową. Uruchom **MCP: Add Server**, wybierz **HTTP**, i wpisz
`http://127.0.0.1:3001/mcp`. Nadaj serwerowi nazwę, a następnie wybierz **Global** >
**Copilot Global**. Przed zaakceptowaniem sprawdź wszystkie komunikaty dotyczące zaufania. Więcej informacji znajdziesz w
[dokumentacji konfiguracji](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
zawierającej informacje o innych lokalizacjach konfiguracji.

Poproś hosta o użycie `get-faq` i sprawdź szczegóły wywołania narzędzia. Wybór modelu
i interfejs hosta mogą się różnić:

![VS Code prosi o zgodę na uruchomienie narzędzia Search FAQ.](../../../../translated_images/pl/vscode-run.16cbab9436499f32.webp)

Host może na przykład wyświetlić interfejs FAQ:

![Interfejs FAQ w VS Code z odpowiedzią dotyczącą gwarancji.](../../../../translated_images/pl/vscode-ui.f2771dcfce25ca0f.webp)

## Zadanie

Utwórz grę w papier, kamień, nożyce. Powinna zawierać następujące elementy:

Interfejs użytkownika:

- listę rozwijaną z opcjami
- przycisk do zatwierdzania wyboru
- etykietę pokazującą, kto co wybrał i kto wygrał

Serwer:

- powinno istnieć narzędzie rock paper scissor przyjmujące „choice” jako dane wejściowe. Powinno ono również generować wybór komputera i określać zwycięzcę

## Rozwiązanie

[Rozwiązanie](./assignment/README.md)

## Podsumowanie

MCP Apps pozwala serwerowi udostępniać interfejs wraz z danymi. Host może
wyświetlić interfejs w elemencie iframe i przekazywać jego wiadomości do serwera.
Biblioteki JavaScript i React ułatwiają obsługę tej komunikacji.

## Najważniejsze wnioski

Oto czego się nauczysz:

- MCP Apps to nowy standard, który może się przydać, gdy chcesz udostępniać zarówno dane, jak i funkcje interfejsu użytkownika.
- Hosty mogą izolować interfejsy aplikacji w elemencie iframe. Sama izolacja nie
  zastępuje sprawdzenia aplikacji, jej uprawnień ani mechanizmów bezpieczeństwa hosta.

## Sprawdź swoją wiedzę

Czy samo umieszczenie aplikacji w elemencie iframe sprawia, że można jej bezpiecznie zaufać? Nie. Sprawdź również
aplikację, uprawnienia, obsługę wiadomości i mechanizmy bezpieczeństwa hosta.

## Co dalej

Wróć do [ścieżki nauki](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->