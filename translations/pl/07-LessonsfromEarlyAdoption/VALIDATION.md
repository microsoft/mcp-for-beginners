# Dowody walidacji modułu 07

**Sprawdzono:** 2026-12-03. **Zakres:** angielskie źródło i nowy lokalny Python
przykład w środowisku `07-LessonsfromEarlyAdoption` wyłącznie. Ten zapis nie poświadcza
innych modułów, przetłumaczonych kopii, serwerów zewnętrznych ani wdrożeń produkcyjnych.

## Wynik

Zastępczy serwer i klient Python działają w oparciu o oficjalny
`mcp==2.3.0` pakiet. **Dziewięć testów integracyjnych zakończyło się powodzeniem** po przywróceniu
bezpośrednich zależności przypiętych do wersji w świeżym środowisku. Testy sprawdzają rzeczywiste
podprocesy stdio i surowe żądania w nowoczesnym protokole, a nie mockowane SDK.

Trzy scenariusze biznesowe mają charakter poglądowy. Wcześniej podawane wyniki klientów
i zapewnienia dotyczące zgodności nie były poparte dowodami w
artykułach i zostały usunięte. Rzeczywiste wyniki klientów pozostają **NIEZWERYFIKOWANE**.

## Dowody dotyczące ustaleń i rozwiązań zastępczych

Poniższe odnośniki do oryginalnych źródeł są przypięte do sprawdzonej wersji bazowej,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`, a nie do gałęzi, która może się zmieniać.

| Ustalenie | Dowody w oryginale | Rozwiązanie i dowody |
| --- | --- | --- |
| 07-01: Nieudokumentowane wdrożenia i wyniki liczbowe | [Wynik wsparcia](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) stwierdzono redukcję kosztów o 30% i poprawę spójności o 45%; [wynik finansowy](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) stwierdzono wdrożenia szybsze o 40%. Tym liczbom nie towarzyszyło żadne badanie, przypisanie do klienta, zestaw danych ani metoda pomiaru. | **NIEZWERYFIKOWANE**, nie są to zmierzone wyniki. [README.md](README.md) obecnie wskazuje, że scenariusze są fikcyjne, zachowuje ich lekcje dziedzinowe i określa, jak można by mierzyć wyniki. Nie podano zastępczych wartości wydajności. |
| 07-02: Fragment Pythona nie jest działającym przykładem z oficjalnym SDK | [Oryginalne importy i procedury obsługi](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) używają `modelcontextprotocol.create_server`, `ServerConfig`, a także niezdefiniowanych procedur obsługi aplikacji. W czystym środowisku z oficjalnym SDK `find_spec("modelcontextprotocol")` zaimportowano `None`; `mcp.server.mcpserver.MCPServer` pomyślnie. | Zastąpiono je plikami [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) i [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py), opartymi na [oficjalnym przykładzie rejestracji](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py), oraz rzeczywistymi testami stdio. |
| 07-03: Fragment dotyczący ochrony zdrowia i zapewnienie zgodności nie mają działającej podstawy | [Oryginalny fragment C# fragment](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) używa `MCPHostClient`, `EncryptionLevel.Medical`, a także `HIPAACompliantAuthProvider` bez implementacji projektu pakietu, po czym deklaruje pełną zgodność z HIPAA./Zastąpiono go uruchomionym narzędziem korzystającym z syntetycznych danych referencyjnych dotyczących ochrony zdrowia. Przydatność kliniczna i zgodność pozostają | NIEZWERYFIKOWANE **nie przeprowadzono oceny klinicznej ani prawnej. Nie twierdzi się, że usunięty fragment został skompilowany.**; 07-04: Fragment dotyczący finansów nie ma działającej implementacji |
| Oryginalny fragment Java | [odwołuje się do](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) , a także dostawców specyficznych dla aplikacji, bez kodu źródłowego ani manifestu kompilacji. `org.mcp`, `SOCCompliantAccessControl`Zastąpiono go ograniczoną arytmetyką dziesiętną za pośrednictwem MCP. Testy obejmują znany wynik, prawdopodobieństwa równe zero | i pełne, a także odzyskanie środków, maksymalną ekspozycję, zaokrąglanie do połowy centa i nieprawidłowe dane wejściowe. Kompilacja starego fragmentu Java jest/NIEZWERYFIKOWANA **w tym module nie istniał kompletny projekt Java.**; 07-05: Zrekonstruowane przykłady Playwright i Azure nie są wykonywalnymi implementacjami wydawców |
| Oryginalny kod przeglądarkowy | [używa](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) z `createServer` sekcji Azure `modelcontextprotocol`; [przedstawia zarządzany hosting i](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) niestandardowy zasób bez implementacji. `mcp.microsoft.com/v1` Zastąpiono je odnośnikami do źródeł wydawców i konkretnymi granicami eksperymentów. Źródło | Playwright [wskazuje faktyczny pakiet. Źródło](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) Azure [rozróżnia narzędzia usługi od zdalnego hostingu. Nie uruchomiono żadnej z tych zewnętrznych implementacji.](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) 07-06: Instrukcje konfiguracji zawierają niezgodne pakiety i nieaktualne wskazówki dotyczące hosta |
| Oryginalny przewodnik dostawcy | [kieruje konfigurację VS Code do](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) ; w wierszach 278, 319 i 338 podano stare nazwy pakietów MarkItDown, Playwright i Dev Box. `settings.json`Poprawiony przewodnik | [zawiera odnośniki do aktualnych wskazówek dotyczących hosta i przypiętych dowodów od wydawców. Prawidłowe, udokumentowane nazwy to Python](microsoft-mcp-servers.md) , npm `markitdown-mcp`i nazwa z wykazu katalogu `@playwright/mcp`. Instalacja pozostaje `@microsoft/devbox-mcp`NIEZWERYFIKOWANA **nieprzypięte polecenia instalacji jednym kliknięciem usunięto zamiast po cichu zastępować.**; 07-07: Stare polecenie Foundry nie jest aktualną instrukcją dotyczącą usługi |
| Oryginalna konfiguracja Foundry | [instaluje eksperymentalną implementację opartą na Git.](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) Informacja wydawcy | wyraźnie oznacza te informacje jako nieaktualne i kieruje czytelników do zdalnej wersji zapoznawczej. W przewodniku zachowano to rozróżnienie. Dostępność wersji zapoznawczej i obsługa protokołu pozostają [NIEZWERYFIKOWANE](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) 07-08: Opisy serwerów zewnętrznych wyolbrzymiają zgodność i wyniki **Oryginalny przegląd**. |
| przypisuje rzeczywisty wpływ bez pomiarów; | [anegdota dotycząca przeglądarki](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) twierdzi, że wygenerowany test przeszedł za pierwszym razem, bez wykonywalnego artefaktu. [Każda integracja zewnętrzna ma teraz jawnie określoną granicę](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) NIEZWERYFIKOWANE | wykonania protokołu. Opisy źródeł nie są wynikami wykrywania, certyfikatami bezpieczeństwa ani dowodami zmierzonej produktywności. Usunięto brakujące przypisanie do bloga SQL i niepoparte dowodami anegdoty. **Są to ustalenia dotyczące dokumentacji i odtwarzalności przykładów. Ten zapis** nie ujawnia prywatnych informacji o podatnościach ani nie twierdzi, że przeprowadzono wyczerpującą/ocenę bezpieczeństwa. |

Źródła i weryfikacja wersji
Adres URL najnowszej specyfikacji
przekierowywał do

## podczas tego przeglądu. Dziennik zmian z numerami wersji

określa bezstanowe żądania, wykrywanie, metadane wyników, pola pamięci podręcznej i [zmiany kodów błędów wykorzystywane przez testy.](https://modelcontextprotocol.io/specification/latest)
Znacznik oficjalnego pakietu Python SDK `2026-07-28.md` został rozpoznany przez API GitHub do obsługi referencji Git
[jako commit](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
Zainstalowany pakiet zgłaszał wersję
. Odnośniki do źródeł dotyczących rejestracji, promptów,

wykrywania i wdrożenia znajdują się w pliku `v2.3.0` README przykładu
Dane testowe z danej dziedziny i formuła to autorski kod edukacyjny. `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
Opisy zewnętrznych możliwości sprawdzono na podstawie następujących źródeł wydawców: `2.3.0`Repozytorium wydawcy
Sprawdzona rewizja [Źródło](samples/python/README.md).
README.md

Directory

| i | README Azure | README.md |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [README MCP](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) README.md [Informacje dotyczące Dev Box, SQL i Microsoft 365 Agents Toolkit przypisano](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [katalogowi Microsoft, a nie analizie ich implementacji.](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [Nie twierdzi się, że uruchomiono którąkolwiek z dziesięciu zewnętrznych integracji.](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [Odtwarzanie lokalnych kontroli](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [W katalogu głównym repozytorium, w PowerShell:](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [W odnotowanym przebiegu środowisko wirtualne umieszczono w magazynie](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [artefaktów sesji, a nie w repozytorium. Polecenia używały bezwzględnej ścieżki](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

do pliku wykonywalnego Pythona z tego środowiska; pokazana wyżej wersja ze ścieżką
względną odpowiada równoważnemu przepływowi pracy współtwórcy.
Kontrola

## Zaobserwowany wynik

Środowisko uruchomieniowe

```powershell
python -m venv 07-LessonsfromEarlyAdoption\samples\python\.venv
$python = ".\07-LessonsfromEarlyAdoption\samples\python\.venv\Scripts\python.exe"
& $python -m pip install -r 07-LessonsfromEarlyAdoption\samples\python\requirements-test.txt
& $python -m pip check
& $python -m compileall -q `
  07-LessonsfromEarlyAdoption\samples\python\server.py `
  07-LessonsfromEarlyAdoption\samples\python\client.py `
  07-LessonsfromEarlyAdoption\samples\python\tests
& $python -m pytest 07-LessonsfromEarlyAdoption\samples\python\tests -q
& $python 07-LessonsfromEarlyAdoption\samples\python\client.py
npx --yes markdownlint-cli2 "07-LessonsfromEarlyAdoption/**/*.md"
```

Windows x64, CPython
Przywrócenie świeżych zależności
Kod wyjścia 0;
Kod wyjścia 0;

| Kompilacja Pythona | Kod wyjścia 0 |
| --- | --- |
| Pytest | Kod wyjścia 0; `3.13.17` |
| Udokumentowany klient | Kod wyjścia 0; poniżej zaobserwowane pola `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | Lint Markdown `No broken requirements found.` |
| Kod wyjścia 0; CLI | , silnik |
| Zaobserwowane pola klienta | fragment, nie pełny wynik `9 passed` |
| Testy integracyjne | wykazują: |
| Rzeczywiste wykrywanie przez serwer z wyłączonym buforowaniem, a następnie typowane | kontrole możliwości, narzędzia, zasoby i prompty. `0.24.2`Oba tematy wsparcia i znaczniki wymagające weryfikacji przez człowieka, ustalone dane testowe dotyczące ochrony zdrowia `0.42.2` |

oraz (oczekiwany wynik straty.):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

Pięć przypadków brzegowych finansowych, w tym straty o wartości zero [i pełne, maksymalna](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) ekspozycja oraz zaokrąglanie w górę przy połowie centa.

- Jawne błędy dla nieznanych
  brakujących argumentów danych testowych i czternastu nieprawidłowych
- wartości finansowych, w tym nieskończonych, ujemnych, poza zakresem,
  o nadmiernej precyzji, nieprawidłowego typu, zapisu naukowego i końcowego znaku nowego wiersza. `"12.00"` JSON-RPC dla brakującego zasobu
- Kompletny udokumentowany klient działający w osobnym procesie./Surowe wykrywanie i wykazy przez stdio
  bez wymaganego inicjowania
- wymagane pola wyniku/i pamięci podręcznej, metadane tożsamości serwera oraz nieobsługiwana wersja
  Surowe żądania są niezależne od serializacji klienta wysokiego poziomu.
  Nie jest to wyczerpujący test zgodności z protokołem.
- Niezależna kontrola za pomocą Inspector CLI `-32602`.
- 2026-12-03 oficjalny Inspector CLI zgłaszał wersję
- i **pomyślnie wyświetlił listę narzędzi nowego serwera i wywołał je w trybie**, nowoczesnym
  . Sprawdzono tylko do odczytu kopię kodu źródłowego w wersji `-32022`.

Node.js zgłaszał wersję
. Stanowi to dowód dotyczący tego

## CLI zbudowanego ze źródeł,

a nie opublikowanego pakietu npm, interfejsu przeglądarkowego ani audytu drzewa Inspector. `2.17.0` Oba wywołania zakończyły się kodem zero.
zwróciło trzy narzędzia: **, oraz** Wywołanie
zwróciło
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
, oraz `v26.14.0`Poniższe polecenia używają tego samego środowiska Python co wyżej. Ustaw **na**,
plik wykonywalny Node,

na `tools/list` ścieżkę
`lookup_support_article`, `get_training_case`kompilacji ze źródeł, a `estimate_demo_expected_loss`.
na istniejący prywatny katalog `estimate_demo_expected_loss` tymczasowy `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`zawierający `formula_version="demo-el-v1"`.

oraz `$node` . Konfiguracja i stan pozostają
w tym katalogu tymczasowym, a nie w konfiguracji Inspector innego użytkownika. `$inspector` zachowuje wejściowe wartości dziesiętne jako ciągi znaków zamiast polegać na
`clients\cli\build\index.js`konwersji wartości `$artifacts` klucza. Każde polecenie uruchamia własny proces serwera stdio.
zachowuje wejściowe wartości dziesiętne jako ciągi znaków zamiast polegać na `inspector-client.json` konwersji wartości `{}`klucza. Każde polecenie uruchamia własny proces serwera stdio.
W odnotowanym przebiegu zapisano kompletne pliki JSON z wynikami oraz odpowiadające im

```powershell
$env:XDG_CONFIG_HOME = "$artifacts\inspector-config"
$env:XDG_STATE_HOME = "$artifacts\inspector-state"
$server = (Resolve-Path `
  "07-LessonsfromEarlyAdoption\samples\python\server.py").Path
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/list --output "$artifacts\module07-inspector-tools.json" `
  -- $python $server
$arguments = '{"exposure_usd":"1000.00",' +
  '"default_probability":"0.02","recovery_rate":"0.40"}'
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/call --tool-name estimate_demo_expected_loss `
  --tool-args-json $arguments `
  --output "$artifacts\module07-inspector-loss.json" -- $python $server
```

`--tool-args-json` , oraz
w magazynie artefaktów sesji. Przeanalizowane/wyniki sprawdzono pod kątem obecności dokładnie trzech narzędzi i pomyślnego, syntetycznego
wyniku oczekiwanej straty równego
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`To dostarcza dodatkowych dowodów z użyciem różnych klientów, ale tylko dla lokalnego serwera. Nie weryfikuje
`module07-inspector-loss.stderr.log` integracji zewnętrznych, HTTP, przepływów pracy interfejsu ani pełnej zgodności z protokołem.
Ograniczenia i bieżąca walidacja
NIEZWERYFIKOWANE `"12.00"`.

Transport HTTP i nagłówki, zdalna autoryzacja OAuth
wdrożenie w chmurze

## przepływy pracy w przeglądarce, integracje z bazami

**danych EHR, wywołania dostawców,:** skuteczność kliniczna, trafność modelu ryzyka, zgodność,/rewizje serwerów zewnętrznych, uruchamianie w systemie innym niż Windows oraz wersje środowiska uruchomieniowego inne niż CPython
. Żadne z nich nie było wymagane ani testowane w lokalnych testach danych testowych./Zależności mają przypięte bezpośrednie wersje, ale nie stanowią kompletnego pliku blokady zależności przechodnich.
Dostępność pakietów w przyszłości i przyszłe czyste przywrócenia wymagają nowych dowodów.
Pomyślne przejście tych kontroli nie potwierdza przyszłej aktualności ani bezpieczeństwa.
`3.13.17`Umowa walidacyjna obejmuje

, polecenie pytest
powyżej oraz udokumentowane polecenie klienta. Przekazano ją
koordynującemu właścicielowi głównego CI; ta zmiana ograniczona do modułu nie modyfikuje głównych przepływów pracy

ani nie twierdzi, że zostały uruchomione. `requirements-test.txt`Zmiany w języku angielskim wymagające standardowego automatycznego ponownego tłumaczenia:
, oraz
Nie zmieniono żadnych plików w katalogach
ani

.
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`Nie zmieniono żadnych plików w katalogach
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
ani `translations/` . `translated_images/` .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->