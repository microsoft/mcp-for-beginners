# Dowody migracji modułu 02

Zaobserwowano **3 grudnia 2026 r. (UTC)**. Ten raport obejmuje anglojęzyczne
lekcje modułu 02 i `samples/cimd-dcr-auth`a nie cały program nauczania.
Migracja opiera się na osobnej aktualizacji zależności w
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
Nie łączy, nie modyfikuje ani nie zastępuje tego pull requesta.

## Cel i pochodzenie

- Protokół: [MCP `2026-07-28`][spec], najnowsza oficjalna stabilna wersja
  zaobserwowana w dniu walidacji.
- Środowisko uruchomieniowe: Node.js **26.14.0**, npm **11.21.3**.
- Oficjalny TypeScript SDK: server/client/core **2.4.0**, Node adapter
  **2.1.2**, Express adapter **2.0.2**.
- Inspector: **2.17.0**, zbudowany z oficjalnych źródeł wydania w commicie
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  Zbudowany CLI `--version` zwraca `2.17.0`.

Przykład opiera się na zweryfikowanych deklaracjach SDK i następujących źródłach upstream:

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([nowoczesna fabryka serwująca][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([rejestracja prymitywów i wyzwania dotyczące zakresów][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([orkiestracja OAuth i powiązanie wystawcy][oauth]).

Są to odwołania do źródeł, a nie twierdzenie, że przykład kursowy został skopiowany
z przykładu upstream. Testy kursu to autorski kod integracyjny.

## Wyniki natywnych poleceń

Uruchom z katalogu `02-Security/samples/cimd-dcr-auth` przy powyższym środowisku uruchomieniowym:

```text
npm ci --no-audit --no-fund
npm run build
npm test
npm run test:inspector
npm audit --json
```

| Kontrola | Zaobserwowany wynik |
| --- | --- |
| Instalacja z czystego pliku blokady | Powodzenie |
| Kompilacja TypeScript w trybie strict | Powodzenie |
| Testy natywne | 21 zaliczonych, w tym 12 oryginalnych testów |
| Integracja z rzeczywistym CLI Inspector | 1 zaliczony: wyświetlenie narzędzi, wywołanie obu narzędzi |
| Wcześniejszy natywny npm audit | Kod wyjścia 0; nie znaleziono żadnych problemów |
| Końcowe odświeżenie audytu | NIEZWERYFIKOWANE: HTTP 429; bezpośrednie połączenie TLS z rejestrem nie powiodło się |

`test:inspector` wymaga `INSPECTOR_CLI` do wskazania zainstalowanego lub zbudowanego ze źródeł punktu wejścia CLI w wersji 2.17.0. Uruchamia ten plik przy użyciu tego samego pliku wykonywalnego Node
co program uruchamiający testy. Nie instaluje Inspector globalnie ani nie
używa zapisanych poświadczeń OAuth użytkownika.
Artefakt npm Inspector nie został zweryfikowany: skonfigurowany rejestr

nie udostępnił artefaktu w wersji 2.17.0 podczas przygotowywania audytu. Pomyślne
wykonanie tutaj stanowi dowód na oficjalną
kompilację ze źródeł **a nie dowód**, że
każdy rejestr udostępnia tę wersję. `npx` Końcowe odświeżenie informacji o podatnościach w skonfigurowanym rejestrze zwróciło HTTP

. Osobne żądanie do
`429 Too Many Requests`nie powiodło się `registry.npmjs.org` podczas uzgadniania połączenia TLS; weryfikacja TLS nie została wyłączona. Wcześniejszy pomyślny
audyt nie wykazał żadnych problemów, ale żadne z dwóch nieudanych odświeżeń nie stanowi czystego audytu.
Co sprawdzają testy

## Serwer zasobów używa tej samej fabryki aplikacji i weryfikatora JWT zarówno w

testach, jak i podczas zwykłego uruchamiania. Nie ma obejścia uwierzytelniania w środowisku produkcyjnym.
Izolowany wystawca istnieje wyłącznie w
i generuje świeże klucze podpisywania `test/` dla każdej konfiguracji testowej.
Rzeczywiste żądania HTTP

- oraz obie `server/discover`, `tools/list`operacje; nowoczesne metadane żądań i odwzorowane nagłówki. `tools/call`
  prywatne wykrywanie
- `resultType: "complete"`wskazówki dotyczące pamięci podręcznej listy, nieobsługiwana/wersja
  , odrzucanie starszej inicjalizacji oraz `-32022`dla `405` operacje GET w stylu sesji
  i DELETE./Weryfikacja JWT, brakujące i nieprawidłowo sformowane dane uwierzytelniające, wygaśnięcie, wystawca,
- odbiorcy, tożsamość klienta, zakresy oraz obsługa Host i Origin.
  z możliwym do wykrycia wyzwaniem dotyczącym zakresu przed
- `403 insufficient_scope` jest uruchamiane;
  `greet` pozostaje dostępne dla zweryfikowanych wywołujących. `registration-info` Wymiana kodu autoryzacyjnego S256 z użyciem oficjalnego SDK i wskaźników zasobów.
- Testowy wystawca wiąże kod z wyzwaniem, klientem, URI przekierowania
  i zasobem, a następnie wystawia rzeczywisty JWT akceptowany przez serwer zasobów.
  Sprawdzanie wystawcy zgodnie z RFC 9207 przed wymianą, dokładne porównanie wystawcy oraz
- rejestracja oparta na wystawcy przy wyborze innego serwera autoryzacji.
  Żądanie DCR
- zgodność odpowiedzi, identyfikator CIMD/struktura dokumentu oraz/zachowanie błędów usług jako błędów, zamiast uznania ich za
  pomyślne uwierzytelnienie lub użycia ścieżki awaryjnej dla nieprawidłowego tokenu użytkownika.
  Ten przykład nie udostępnia zasobów, promptów, subskrypcji, uchwytów stanu aplikacji ani

interakcji MRTR. Wymagania bezpieczeństwa dla tych elementów
opisano w lekcjach, ale nie przedstawiono ich jako zakresu zaimplementowanych testów.
Dokumentacja i ograniczenia pokrycia

## Wszystkie sześć anglojęzycznych lekcji dotyczących bezpieczeństwa oraz plik README przykładu wskazują docelową

wersję i aktualne źródła dotyczące autoryzacji oraz
bezpieczeństwa. Uwzględniono poprawki dostarczonych odnośników/referencyjnych. Tłumaczenia i przetłumaczone obrazy pozostały bez zmian;
proces tłumaczenia musi wygenerować je ponownie na podstawie tych anglojęzycznych źródeł.
Źródła do tłumaczenia, względem

Standardowe lintowanie Markdown w wybranym zakresie nadal `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

kończy się niepowodzeniem **z powodu istniejących problemów z formatowaniem:** 659 problemów w porównaniu z 666 w niezmienionej bazowej wersji dotyczącej bezpieczeństwa, w obrębie
pierwotnych siedmiu dokumentów. Osobne porównanie z wyłączeniem długości wierszy
wykazuje 272 problemy w porównaniu z 278. Migracja nie twierdzi, że lintowanie
przechodzi bez problemów, ani nie wycisza reguł lintowania obowiązujących w całym repozytorium.
W ramach audytu linków w plikach Markdown rozwiązano wszystkie 37 lokalnych odnośników do plików i sprawdzono

nowe kotwice modelu żądań. Spośród 77 unikalnych zewnętrznych adresów URL odpowiedziało
pomyślnie 75. Strona ISO 27001 zwróciła HTTP 403, a powiązany artykuł Microsoft
Tech Community dotyczący API Management zwrócił HTTP 400; oba te odnośniki są
niezweryfikowane
**nie potwierdzono, że są nieaktywne, ani nie zaliczono ich po cichu jako działających.**, Surowe linki HTML, adresy URL w blokach kodu i niezwiązane kotwice nie
były objęte tą kontrolą.
Testy OAuth symulują zgodę i przekierowania z użyciem wystawcy działającego przez loopback.

Nie są to rzeczywiste testy w przeglądarce z dostawcą tożsamości.
Publiczne hostowanie i pobieranie CIMD przez HTTPS, rzeczywista zgoda użytkownika, ustawienia panelu dostawcy,/zasady dotyczące tokenów odświeżania, wdrożenie w chmurze oraz wymuszanie
ograniczeń ruchu wychodzącego SSRF
pozostają/niezweryfikowane
Korzystaj z utrzymywanego dostawcy autoryzacji **i stosuj**. aktualne wytyczne dotyczące autoryzacji
oraz [wytyczne dotyczące bezpieczeństwa][auth] przed wdrożeniem. [Audyt zależności to wynik działania menedżera pakietów z określonego momentu, a nie][security]
certyfikat bezpieczeństwa, rozwiązanie alertów GitHub ani audyt zachowania każdego

narzędzia. Surowe rekordy alertów i prywatne dane audytowe nie zostały uwzględnione
w tym publicznym raporcie.
—
—

[spec]: https://modelcontextprotocol.io/specification/2026-07-28/
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[security]: https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[factory]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/createMcpHandler.ts
[primitives]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.ts
[oauth]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/client/src/client/auth.ts

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->