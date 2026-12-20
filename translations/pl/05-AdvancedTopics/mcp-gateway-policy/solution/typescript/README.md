# Polityka bramy w TypeScript

> Ta lekcja jest zgodna z [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ten port [fixture'a w Pythonie](../python/README.md) korzysta z modularnego
TypeScript SDK 2.4.0 (`@modelcontextprotocol/client` oraz
`@modelcontextprotocol/server`). Zawiera wyłącznie testy, bez instrukcji krok po kroku
skryptu. Najpierw przeczytaj [omówienie lekcji](../../README.md) .

## Wymagania wstępne i konfiguracja

Użyj Node.js 26.14.0. W tym katalogu:

```powershell
npm ci
```

`npm ci` instaluje dokładne wersje określone w `package-lock.json`. Pakiety SDK
mają przypiętą wersję 2.4.0. Laboratorium używa też `jose` do podpisywania i weryfikowania tokenów laboratoryjnych
oraz `zod` do schematów danych wejściowych narzędzi.

## Weryfikacja

```powershell
npm test
npm run build
```

Oczekiwane 27 zaliczonych testów: podsumowanie pokazuje `tests 27`, `pass 27`, a
`fail 0`. `npm run build`
sprawdza typy źródeł i testów w trybie ścisłym oraz zapisuje `dist/`.

Testy działają offline. Nasłuchuje tylko brama, na porcie loopback wybranym przez
system operacyjny. Brama wywołuje serwer MCP i atrapę dostawcy
wewnątrz procesu, więc na tym porcie nie nasłuchuje osobny serwer ani dostawca.

| Grupa testów | Kryterium |
| --- | --- |
| „nagłówki routingu muszą odpowiadać treści żądania” | `Mcp-Method`, `Mcp-Name`, a wersja protokołu musi odpowiadać treści żądania; `tools/list` bez `Mcp-Name` zalicza test. |
| „Mcp-Param-Region odzwierciedla argument region oznaczony adnotacją” | Klient SDK odzwierciedla `Region`; nieprawidłowe adnotacje i niezgodność nagłówka z/treścią żądania są odrzucane. |
| „autoryzacja wynika z tokenu, nigdy z nagłówków” | Błędy wystawcy, odbiorcy i wygaśnięcia (401) są odrębne od błędów zakresu uprawnień (403); tożsamość wynika wyłącznie z tokenu. |
| „autoryzacja wymagająca dodatkowego potwierdzenia” | Wyzwanie, zgoda, suma zakresów uprawnień, jedna ponowna próba, odmowa, ograniczona liczba ponownych prób i RFC 9207 `iss`. |
| „kontekst śledzenia W3C przechodzi przez wywołanie MCP” | Ten sam identyfikator śledzenia, nowe identyfikatory spanów, zachowane `tracestate`, a wrażliwe dane baggage odrzucone. |
| „odrzucona odpowiedź powoduje ponowną próbę bez drugiego efektu ubocznego” | Nowy identyfikator żądania z tym samym kluczem operacji powoduje utworzenie jednej rezerwacji. |

Tabela [Weryfikacja działania](../../README.md#verify-the-behavior) lekcji
przypisuje każdej nazwie testu odpowiadające jej kryterium.

## Pliki

| Plik | Zawartość |
| --- | --- |
| `src/gateway.ts` | Brama polityk, `startStack()`, a także usterka polegająca na odrzuceniu odpowiedzi. |
| `src/mcpParams.ts` | `x-mcp-header` skanowanie, `Mcp-Param-*` kodowanie i walidację nagłówka/oraz treści żądania. |
| `src/server.ts` | `McpServer` wraz z `get_forecast` oraz `book_slot`, idempotentne `BookingStore`i `ProviderStub`. |
| `src/client.ts` | `HostClient`: odwzorowywanie nagłówków, ograniczona liczba dodatkowych potwierdzeń, kontekst śledzenia i bezpieczne ponowne próby. |
| `src/tokens.ts` | Wystawca używany w laboratorium: tokeny HS256, hierarchia zakresów uprawnień, zgoda i wymiana kodu z `iss`. |
| `src/tracing.ts` | W3C `traceparent` parsowanie, filtrowanie danych baggage i zapis spanów w pamięci. |
| `test/gateway.test.ts` | 27 `node:test` testy uruchamiane za pomocą `tsx`. |

## Różnice w porównaniu z fixture'em w Pythonie

- TypeScript SDK 2.4.0 rejestruje ostrzeżenie o nieprawidłowej `x-mcp-header`
  adnotacji, ale mimo to rejestruje narzędzie. Python zgłasza wyjątek `InvalidSignature`.
  Dlatego `src/mcpParams.ts` samodzielnie skanuje adnotacje, a brama używa tego
  skanowania.
- SDK sprawdza nagłówki routingu wewnętrznie, więc `src/gateway.ts` sprawdza
  `Mcp-Method`, `Mcp-Name`, a także samą wersję protokołu.
- Tylko testy w Pythonie obejmują `resources/read` sprawdzenie URI, `Origin`
  odrzucanie żądań GET oraz demonstrację podwójnej rezerwacji z nowym kluczem. Brama
  w TypeScript odrzuca też `Origin` nagłówki i żądania inne niż POST, ale
  żaden test w TypeScript nie sprawdza tych ścieżek.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->