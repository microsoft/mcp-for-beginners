# Macierz możliwości: co potwierdza każdy język

Ta lekcja jest zgodna z [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ta strona pokazuje, które `2026-07-28` zachowania MCP są potwierdzone w tym kursie dla każdego
języka i w jaki sposób. Każda komórka ma jeden z następujących statusów:

- **Przetestowano**: test w przykładowym CI sprawdza zachowanie i kończy się niepowodzeniem z
  właściwego powodu. W komórce podano nazwę testu.
- **Oczekiwany brak obsługi**: przypięty pakiet SDK nie udostępnia tej funkcji. To
  znane ograniczenie, a nie błąd.
- **Nie zaimplementowano**: kurs nie zawiera przykładu dla tej pary. W komórce podano
  powód.
- **NIEZWERYFIKOWANO**: istnieje przykład lub fragment kodu, ale żaden test w tym repozytorium
  nie wykonuje tego zachowania. W komórce podano powód.

Go jest tylko kolumną referencyjną. Kurs nie obejmuje ścieżki Go, więc żadna komórka Go nie jest
oceniana. Zobacz [uwagi referencyjne dotyczące Go i Ruby](cards/reference-go-ruby.md).

Ostatnia weryfikacja: 2026-12-05, na podstawie przypiętych wersji w [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, TypeScript 2.4.0 z adapterem Node 2.1.2, C# 2.4.1, Java
2.2.0 i Rust `rmcp` 3.12.1. Wszystkie komórki ze statusem „Przetestowano” przeszły w lokalnym przykładowym przebiegu CI
z 2026-12-04 i 2026-12-05.

> [!IMPORTANT]
> Ta macierz nie gwarantuje obsługi każdej funkcji. Nowoczesne API Java 2.2.0 nie obsługuje Tasks,
> dwa hostowane punkty końcowe Foundry nie potwierdzają wersji protokołu, a
> kurs nie zawiera modułu Go. Ponownie ustal wersję bazową tej strony wyłącznie na podstawie oznaczonej stabilnej
> wersji MCP.

## Protokół podstawowy

| Zachowanie | Python | TypeScript | C# | Java | Rust | Go (odniesienie) |
| --- | --- | --- | --- | --- | --- | --- |
| Wspólny, dziewięcioetapowy przebieg protokołu: wykrywanie, `_meta`, `-32022`, `tools/list` jako pierwsze nowoczesne żądanie, opcjonalna tożsamość | Przetestowano: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) wobec `solution/python` | Przetestowano: `npm test` działa `test_transcript.py` wobec `solution/typescript` | Przetestowano: `test_transcript.py` wobec `solution/dotnet` | Przetestowano: `test_transcript.py` wobec `solution/java` | Przetestowano: `test_transcript.py` wobec `solution/rust` | Tylko jako punkt odniesienia |
| Bezstanowe uchwyty powiązane z wywołującym, także między replikami (M1) | Przetestowano: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | Przetestowano: ten sam skrypt za pośrednictwem `npm test` | Przetestowano: ten sam skrypt wobec `solution/dotnet` | Przetestowano: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | Przetestowano: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | Tylko jako punkt odniesienia |
| Sprawdzanie wersji przy każdym żądaniu przez stdio (M2) | Przetestowano: `17 test_protocol.py` | Przetestowano, z opisanym obejściem: SDK 2.4.0 `serveStdio` sprawdza tylko pierwsze żądanie. Zobacz [kartę TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | Przetestowano: `17 test_protocol.py` | Przetestowano: `17 test_protocol.py` | Przetestowano: `17 test_protocol.py` | Tylko jako punkt odniesienia |
| Klient SDK przypina wersję protokołu (`ProtocolVersion`, nullable structured output, adnotowana zawartość) | Przetestowano: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | Przetestowano: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | Przetestowano: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | NIEZWERYFIKOWANO: karta Java pokazuje nowoczesnego klienta, ale testy obejmują tylko serwer i klienta URL | Przetestowano: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | Tylko jako punkt odniesienia |
| Obsługa starszego peera, ochrona przed cichym obniżeniem wersji, brak obsługi a błąd (lekcja 3.20) | Przetestowano: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), 25 testów, w tym kontrole z datowanymi dowodami zdalnymi | Przetestowano: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` przypadki, w tym błąd uprawnień, który nigdy nie powoduje obniżenia wersji, oraz nieprawidłowy `structuredContent` | Przetestowano: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 7 kontroli; SDK przechodzi na tryb stdio po błędzie sondy, `-32010` więc opakowanie laboratoryjne odmawia użycia tego rozwiązania | Przetestowano: [`solution/java`](solution/java/README.md), 19 testów JUnit dla nowoczesnego API SDK 2.2.0; brak automatycznego przejścia awaryjnego, więc obniżenie wersji wymaga jawnej zgody, a rygorystyczny klient zgłasza błąd | Przetestowano: [`solution/rust`](solution/rust/README.md), 13 `cargo test` przypadki; `Discover` odmawia `-32010`, `Auto` przechodzi awaryjnie | Tylko jako punkt odniesienia |
| Zgodność z upstreamem, `0.2.0-alpha.12` przy `c37eec8` | Przetestowano: 32 wymagane scenariusze klienta SDK i kontrole negatywne dla obu ról w [`conformance.yml`](../../../../.github/workflows/conformance.yml). Referencyjna konfiguracja testowa zalicza 37/37 wymaganych scenariuszy serwera bez konfiguracji bazowej; nie stanowi to certyfikacji kanonicznego serwera basket, który nadal ma 29 kontroli oznaczonych jako `not implemented in lesson scope`. [Jeden mock w uprzednim teście klienta jest jawnie starszego typu](../../.github/conformance/README.md#sdk-client-and-negative-client) | Nie zaimplementowano: z założenia istnieje jeden kanoniczny język | Nie zaimplementowano: z założenia istnieje jeden kanoniczny język | Nie zaimplementowano: z założenia istnieje jeden kanoniczny język | Nie zaimplementowano: z założenia istnieje jeden kanoniczny język | Tylko jako punkt odniesienia |

## Wzorce interakcji

| Zachowanie | Python | TypeScript | C# | Java | Rust | Go (odniesienie) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, nowy identyfikator żądania, nieprzejrzysty powiązany stan (M7) | Przetestowano: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | Przetestowano: `npm test` działa `18 test_protocol.py` | Przetestowano: `18 test_protocol.py` wobec `solution/dotnet` | Nie zaimplementowano: przykład Java 3.18 to wyłącznie klient działający w trybie URL | Nie zaimplementowano: brak przykładu Rust 3.18; [karta Rust](cards/rust.md) wymienia typy odpowiedzi obsługujące MRTR | Tylko jako punkt odniesienia |
| Nieznana `resultType` odrzucana; brak oznacza ukończenie tylko w przypadku wcześniejszych peerów (M8) | Przetestowano: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Nie zaimplementowano | Nie zaimplementowano | Przetestowano: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) przepisuje jedno `resultType` | Nie zaimplementowano | Tylko jako punkt odniesienia |
| Elicytacja w trybie URL: dokładny cel, zgoda, brak pobierania z wyprzedzeniem, ponowienie w celu uzyskania wyniku (m11) | Przetestowano: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Nie zaimplementowano | Nie zaimplementowano | Przetestowano (zgodność klientów): `UrlClientTest` i `parity_check.py` | Nie zaimplementowano | Tylko jako punkt odniesienia |
| `subscriptions/listen`: potwierdzenie, filtr, ponowne nasłuchiwanie, brak odtwarzania; postęp w strumieniu wywołania (M4, M9) | Przetestowano: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Nie zaimplementowano: wymaganie dotyczy TS lub Pythona | Nie zaimplementowano | Nie zaimplementowano | Nie zaimplementowano | Tylko jako punkt odniesienia |
| Prywatna pamięć podręczna współdzielona między kontekstami autoryzacji; `listChanged` unieważniana raz (m5) | Przetestowano: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | Przetestowano: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Nie zaimplementowano | Nie zaimplementowano | Nie zaimplementowano | Tylko jako punkt odniesienia |

## Rozszerzenia

| Zachowanie | Python | TypeScript | C# | Java | Rust | Go (odniesienie) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (Stabilne) z tekstowym rozwiązaniem zastępczym | Nie zaimplementowano | Przetestowano: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | Nie zaimplementowano | Nie zaimplementowano | Nie zaimplementowano | Tylko jako punkt odniesienia |
| Tasks (Beta): opt-in, odpytywanie, `tasks/update`, anulowanie, powiązanie z wywołującym, ponowne uruchomienie (M6) | Przetestowano: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | Nie zaimplementowano | Przetestowano: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) z `ModelContextProtocol.Extensions.Tasks` | Oczekiwany brak obsługi: nowoczesne API Java SDK 2.2.0 nie obsługuje Tasks | Nie zaimplementowano | Tylko jako punkt odniesienia |
| Negocjowanie rozszerzenia z nim i bez niego (m1) | Przetestowano: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | Nie zaimplementowano | Przetestowano: `SelfTest.cs` | Oczekiwany brak obsługi: żaden przykład rozszerzenia Java nie wykonuje | Nie zaimplementowano | Tylko jako punkt odniesienia |
| Zdarzenia (Beta) opcjonalne | Przetestowano: `test_events.py` | Nie zaimplementowano | Nie zaimplementowano | Nie zaimplementowano | Nie zaimplementowano | Tylko jako punkt odniesienia |
| Autoryzacja zarządzana przez przedsiębiorstwo i dane uwierzytelniające klienta (Stabilne) | Przetestowano: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Przetestowano: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), tylko podstawowy kontrakt | Nie zaimplementowano | Nie zaimplementowano | Nie zaimplementowano | Tylko jako punkt odniesienia |

## Transport, brama i autoryzacja

| Zachowanie | Python | TypeScript | C# | Java | Rust | Go (odniesienie) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` zgodność z treścią; `400` z `-32020` (m4) | Przetestowano: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | Przetestowano: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Nie zaimplementowano | Nie zaimplementowano | Nie zaimplementowano | Tylko jako punkt odniesienia |
| Nagłówki z projekcją nigdy nie autoryzują; odmowa zakresu i podniesienie poziomu | Przetestowano: `test_gateway.py` | Przetestowano: `gateway.test.ts` | Nie zaimplementowano | Nie zaimplementowano | Nie zaimplementowano | Tylko jako punkt odniesienia |
| Kontekst śledzenia W3C przekazywany przez kolejne etapy (m2) | Przetestowano: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Przetestowano: `gateway.test.ts` | Nie zaimplementowano | Nie zaimplementowano | Nie zaimplementowano | Tylko jako punkt odniesienia |
| RFC 9207 `iss` kontrola przed żądaniem tokenu (m7) | Przetestowano: `test_gateway.py` testy podniesienia poziomu; `test_enterprise_auth.py` | Przetestowano: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | Nie zaimplementowano | Nie zaimplementowano | Nie zaimplementowano | Tylko jako punkt odniesienia |
| Najpierw CIMD, DCR jako rozwiązanie zastępcze zapewniające zgodność (D4, m8) | Przetestowano: `test_enterprise_auth.py` testy rejestracji | Przetestowano: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | Nie zaimplementowano | Nie zaimplementowano | Nie zaimplementowano | Tylko jako punkt odniesienia |

## Obserwacje zdalne

Dnia **2026-12-05 o 01:47 UTC**, Python `mcp==2.3.0` zaobserwował publiczny punkt końcowy Microsoft
Learn. Zrzuty [z datami oraz instrukcje odtworzenia](remote-observations/README.md)
pozwalają odróżnić nieudaną próbę użycia nowoczesnego protokołu od jawnie wybranego połączenia starszego typu.

| Zachowanie zdalne | Dowody i status |
| --- | --- |
| Lipiec `server/discover` | Zaobserwowano brak obsługi: odpowiedź HTTP 200 zawierała `-32601`. Rygorystyczny klient odmówił obniżenia wersji; nie potwierdzono obsługi z lipca. |
| Inicjalizacja starszego typu i wyświetlenie katalogu | Zaobserwowano: osobne połączenie wynegocjowało **2025-06-18** i wyświetliło trzy publiczne narzędzia. Nie wywołano żadnego narzędzia. |
| Autoryzacja, subskrypcje, rozszerzenia i wykonywanie narzędzi | NIEZWERYFIKOWANO: tylko metadane; reklamowanych możliwości nie sprawdzono. |
| Hostowane punkty końcowe Foundry Toolbox | NIEZWERYFIKOWANO: nie użyto punktu końcowego projektu ani danych uwierzytelniających. [3.16](../16-foundry-toolbox/README.md) i [Foundry Toolbox 5.x](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) zachowują swoje zastrzeżenia; ich klienci używają lokalnych zestawów testowych w CI. |
| Inspector, VS Code i inne interaktywne hosty | NIEZWERYFIKOWANO na podstawie tej obserwacji: używa ona klienta Python SDK, a nie tych hostów. |

Lokalne `RemoteObservationTests` sprawdza te zrzuty bez nawiązywania połączenia z
Microsoft Learn, w tym negatywne stwierdzenie, które nie dowodzi lipcowej
obsługi. Hostowany punkt końcowy może zmieniać się niezależnie od swojego SDK lub tych
zrzutów; nie podnoś obserwacji do rangi gwarancji protokołu.

## Jak zaktualizować tę stronę

1. Dodaj lub zmień komórkę tylko wraz z testem uruchamianym przez CI przykładów albo z podanym
   powodem oznaczenia jako NIEZWERYFIKOWANE.
2. Zapisz datę i przypięte wersje SDK, które sprawdzono.
3. Jeśli SDK doda funkcję, która była **uznawana za nieobsługiwaną**, zmień komórkę
   dopiero po pomyślnym przejściu testu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->