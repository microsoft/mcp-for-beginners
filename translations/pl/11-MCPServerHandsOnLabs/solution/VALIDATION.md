# Dowody walidacji

Ta lekcja jest zgodna ze specyfikacją [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Data walidacji: **2026-12-03 UTC**. Środowisko: Windows x64, izolowane
**CPython 3.13.17** środowisko wirtualne, oficjalny **mcp 2.3.0**.

## Odtwarzanie kontroli

Z `11-MCPServerHandsOnLabs/solution`użyj:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

Środowisko wirtualne utworzono za pomocą wybranego interpretera
CPython 3.13.17. Zależności zainstalowano pomyślnie przy użyciu zwykłego pip oraz
weryfikacji certyfikatów, po tym jak uzgadnianie TLS przy pobieraniu pakietów przez uv zakończyło się niepowodzeniem.
Nie użyto pakietów globalnych ani flag omijających TLS.

## Zaobserwowane wyniki

| Kontrola | Wynik i zakres |
| --- | --- |
| Odtwarzanie zależności | ZALICZONO w nowym izolowanym środowisku przy użyciu przypiętych wymagań |
| Domyślny zestaw pytest | ZALICZONO: **39 zaliczonych, 1 pominięty**, przy traktowaniu ostrzeżeń jako błędów (`-W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning`); nie występują już ostrzeżenia o przestarzałym SDK |
| Spójność zależności | ZALICZONO: `python -m pip check` nie zgłasza niespełnionych wymagań |
| Kompilacja Pythona | ZALICZONO: kompilacja kodu źródłowego środowiska uruchomieniowego i testów |
| Lint Markdown | ZALICZONO: markdownlint-cli2 0.24.2, 17 plików Markdown, zero problemów; długie wiersze tabeli/kodu są wyłączone przez konfigurację modułu o ograniczonym zakresie |
| Przykłady PowerShell | ZALICZONO: wszystkie bloki PowerShell zostały przeanalizowane natywnym parserem PowerShell; samo poprawne parsowanie nie powoduje wykonania poleceń zewnętrznych |
| Trasowanie narzędzi przez oficjalne SDK | ZALICZONO dla wszystkich pięciu narzędzi, obu trybów wyszukiwania, walidacji, odrzuconych magazynów, anulowania i przypadków błędów zależności; jawne wykrywanie przewodowe weryfikuje/przyjęcie odpowiedzi serwera i sprawdzenie wybranej wersji |
| Stdio JSON-RPC | ZALICZONO: wykrywanie, wymagane typy wyników, błąd nieobsługiwanej wersji `-32022`, błąd brakującego zasobu `-32602`, MRTR, logowanie operatora na stderr oraz brak powiadomienia protokołu z logiem, nawet gdy `logLevel` jest podany |
| Granica bazy danych | ZALICZONO z wstrzykniętą pulą: kontekst dzierżawcy lokalny dla transakcji, parametryzowane wartości SQL, wycofanie transakcji/zwalnianie zasobów w przypadku błędów i anulowania |
| Granica dostawcy | ZALICZONO z rzeczywistym klientem HTTP i wstrzykniętym transportem: wdrożenie, zakres, treść żądania, walidacja wektorów i zredagowane komunikaty o błędach |
| Przykłady dokumentacji | Fragmenty kodu źródłowego Pythona i składnia/konfiguracji SQL/kontrole struktury są uruchamiane w domyślnym zestawie pytest; nie obejmuje to wykonania usług zewnętrznych |
| Inspector 2.17.0 | ZALICZONO: nowoczesne `tools/list` i `tools/call` dla wszystkich pięciu narzędzi w rzeczywistym routerze aplikacji stdio/z zewnętrznymi zależnościami używanymi wyłącznie w testach |

Inspector zbudowano z oficjalnego kodu źródłowego wydania 2.17.0 z
`2069a1a4d8c777360621f4c90c04017012bd5fae`, przy użyciu Node.js **26.14.0**.
To są **dowody interoperacyjności kompilacji ze źródeł,**, a nie twierdzenie, że zainstalowano
opublikowany artefakt npm. Wywołanie CLI korzystało z interpretera Pythona aplikacji i
z
`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern`, oraz
`--connect-timeout 15000`. Następnie każde narzędzie wywołano z `--method tools/call`,
jego `--tool-name`i jawnym `--tool-args-json`.

SDK oznacza pomocniczą funkcję powiadomień o logach jako przestarzałą (SEP-2577). Aplikacja
już jej nie wywołuje: narzędzie raportujące zapisuje zanonimizowaną liczbę wierszy
za pomocą modułu `logging` Pythona na stderr. Przed tą zmianą zestaw testów
emitował cztery `MCPDeprecationWarning` komunikaty po wywołaniu funkcji pomocniczej; teraz, gdy
ostrzeżenia są traktowane jako błędy, testy przechodzą bez problemów. Test przewodowy stdio sprawdza,
że nie jest wysyłany `notifications/message` nawet gdy żądanie zawiera
`io.modelcontextprotocol/logLevel`, że pojawia się wiersz na stderr oraz że nie dochodzi do
trwałej zmiany poziomu logowania.

### Ponowna walidacja zmiany logowania z 2026-12-04

Zestaw testów uruchomiono ponownie 2026-12-04 UTC z CPython 3.13.17, a przypięta wersja
`mcp 2.3.0`. `httpx2` została rozwiązana do **2.16.2** zamiast przypiętej wersji
**2.17.0**: dostępny indeks pakietów kończył się na wersji 2.16.2, a host pliku PyPI
nie ukończył uzgadniania TLS z tej maszyny. `mcp 2.3.0` wymaga jedynie
`httpx2>=2.10.0`, ale dokładne przypięcie do wersji **2.17.0 NIE ZOSTAŁO ZWERYFIKOWANE** w tym środowisku. Nie użyto
flag omijających TLS ani instalacji globalnych. Inspector **nie został** uruchomiony ponownie w związku z
tą zmianą logowania; dowody dotyczące Inspector przedstawione powyżej pochodzą sprzed tej zmiany.

## Regresja wykrywania w trybie jawnym

SDK 2.3.0 wstępnie ładuje syntetyczne wykrywanie dla `Client(mode="2026-07-28")`;
`session.discover()` i może zwrócić je bez wysyłania żądania. Przykład i
testy protokołu wywołują teraz `send_discover("2026-07-28")`, walidują surową odpowiedź
jako `DiscoverResult`, przyjmują ją i sprawdzają `session.protocol_version`.

Nowy test regresji punktu wejścia przykładu nie przechodził z oryginalnym klientem:
nie wykryto w nim żądania wykrywania. Test przechodzi z poprawionym klientem za pośrednictwem
rzeczywistego trasowania SDK. Ukierunkowane kontrole protokołu, stdio i dokumentacji dały wynik
**24 zaliczone** (w tamtym momencie, z czterema ostrzeżeniami dotyczącymi pomocniczej funkcji logowania SDK, które zostały już usunięte):

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py tests\test_documents.py
```

Pełny zestaw testów uruchomiono ponownie; wynik podano powyżej. Wcześniejsze dowody dotyczące Inspector
pozostają niezależne; Inspector nie został ponownie uruchomiony w związku z tą poprawką klienta Pythona.

## Jawnie niezweryfikowane

- **Aktywna baza PostgreSQL/pgvector/RLS:** brak skonfigurowanej testowej bazy danych z danymi.
  `test_live_database.py` jest jawnie pomijany bez `TEST_DATABASE_URL`.
  Testy z atrapami i parser SQL nie są uznawane za dowód działania RLS.
- **Foundry:** brak aktywnego punktu końcowego, wdrożenia ani poświadczeń Azure; rzeczywiste pozyskiwanie danych,
  autoryzacja dostawcy, jakość podobieństwa, opóźnienia i zachowanie limitów pozostają niezweryfikowane.
- **VS Code:** brak interakcji z aplikacją desktopową ani testu interoperacyjności z konkretną kompilacją hosta.
- **Kontenery:** brak kompilacji Dockera/lub uruchomienia obrazu bazowego/ani walidacji platformy.
- **Chmura:** brak wdrożenia Azure, testu bramy/serwera autoryzacji HTTP,
  wysokiej dostępności PostgreSQL/przełączenia awaryjnego, odbioru danych przez Application Insights ani pomiaru kosztów chmury.
- **Obciążenie/kopia zapasowa:** brak testu wydajności na skalę produkcyjną ani testu przywracania/aktywnej kopii zapasowej.

Są to zewnętrzne ćwiczenia akceptacyjne z jasno określonymi wymaganiami wstępnymi, a nie powody,
by pozostawiać działającą aplikację MCP przy starszej wersji protokołu. Mapa
[lekcji/źródeł](../README.md) odróżnia implementację od wskazówek dla
operatorów.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->