# Przykład: podstawowy host

Ta lekcja jest zgodna z [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lokalny host referencyjny, który łączy się z aktualnymi serwerami MCP i wyświetla
interfejsy narzędzi w piaskownicy iframe z osobną domeną źródłową. Nie stanowi ona produkcyjnej
granicy bezpieczeństwa dla dowolnych niezaufanych aplikacji.

Tego podstawowego hosta można również używać do testowania MCP Apps podczas lokalnego programowania.

## Czego się nauczysz

Połącz hosta z lokalnym serwerem aplikacji i sprawdź, jak wyświetla interfejs narzędzia.

## Wymagania wstępne

Użyj Node.js 26.14.0 LTS i przeglądarki. Zacznij od pełnego klonu repozytorium i
zapoznaj się z [lekcją MCP Apps](../../../README.md).

## Kluczowe pliki

- [`index.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/index.html) / [`src/index.tsx`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/index.tsx) — host React
  do wyboru narzędzi, ustawiania parametrów i zarządzania iframe.
- [`sandbox.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/sandbox.html) / [`src/sandbox.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/sandbox.ts) — zewnętrzny
  proxy iframe z walidacją i dwukierunkowym przekazywaniem komunikatów.
- [`src/implementation.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/implementation.ts) — połączenie z serwerem,
  wywoływanie narzędzi i konfiguracja AppBridge.

## Pierwsze kroki

Uruchom `npm test` aby sprawdzić regresje motywu za pomocą Vitest 4, a
`npm run build` aby sprawdzić typy i spakować obie strony hosta.
Najpierw zbuduj i uruchom [serwer aplikacji](../../../code/typescript/README.md).
Następnie uruchom hosta z tego katalogu:

```bash
npm ci
npm run start
# Open http://127.0.0.1:8080
```

Domyślnie host łączy się z `http://127.0.0.1:3001/mcp` przy użyciu przypiętego
`2026-07-28` wykrywania, bez SSE ani starszego mechanizmu awaryjnego. Oba porty hosta
8080 i 8081 muszą być wolne. Serwery nasłuchują wyłącznie na `127.0.0.1` i odrzucają
nieujęte na liście hosty i źródła. Skonfiguruj inne punkty końcowe MCP za pomocą tablicy
JSON w `SERVERS`:

```bash
SERVERS='["http://127.0.0.1:1234/mcp"]' npm run start
```

W przeglądarce wybierz serwer i `get-time` narzędzie, a następnie wybierz **Wywołaj
narzędzie**. Sprawdź zwrócony znacznik czasu i wyrenderowany interfejs; znacznik czasu
może się różnić.

## Architektura

W tym przykładzie zastosowano wzorzec piaskownicy z dwoma elementami iframe, aby odizolować interfejs:

```text
Host (port 8080)
  └── Outer iframe (port 8081) - sandbox proxy
        └── Inner iframe (srcdoc) - untrusted tool UI
```

**Dlaczego dwa elementy iframe??**

- Zewnętrzny iframe działa w osobnej domenie źródłowej (port 8081), co uniemożliwia bezpośredni
  dostęp do hosta.
- Wewnętrzny iframe otrzymuje HTML za pośrednictwem `srcdoc` i jest ograniczony atrybutami sandbox
  a.
- Komunikaty przechodzą przez zewnętrzny iframe, który je weryfikuje i przekazuje dalej.

Oddzielenie źródeł i ograniczenia piaskownicy zmniejszają dostęp do DOM hosta.
Przed zaufaniem zewnętrznej zawartości aplikacji sprawdź walidację komunikatów, CSP, dozwolone domeny zasobów, autoryzację
i konfigurację wdrożenia.

## Rozwiązywanie problemów

Jeśli host nie może nawiązać połączenia, sprawdź, czy serwer aplikacji działa pod adresem
`http://127.0.0.1:3001/mcp` i czy porty 8080 i 8081 są wolne.
Jeśli interfejs się nie pojawia, sprawdź wynik narzędzia i ponownie zbuduj interfejs użytkownika
serwera aplikacji.

## Sprawdź swoją wiedzę

Czy ograniczenia iframe zastępują sprawdzenie zabezpieczeń aplikacji? Nie.
Sprawdź również walidację komunikatów, uprawnienia i ustawienia wdrożenia.

## Podsumowanie

Host łączy się z serwerem MCP i wyświetla powiązany z nim zasób aplikacji.

## Co dalej

Wróć do [lekcji MCP Apps](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->