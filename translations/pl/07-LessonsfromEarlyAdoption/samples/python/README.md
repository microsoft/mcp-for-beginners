# Uruchamianie przykładowych scenariuszy

Ta lokalna aplikacja testuje wyszukiwanie materiałów referencyjnych dla obsługi klienta,
wyszukiwanie szkoleniowych przypadków medycznych oraz obliczenia finansowe za pomocą
oficjalnego SDK MCP dla Pythona. Wszystkie dane testowe są fikcyjne. Aplikacja nie wywołuje modelu,
nie wysyła zgłoszenia ani nie uzyskuje dostępu do elektronicznej dokumentacji medycznej (EHR), nie podejmuje decyzji finansowej
ani nie korzysta z usług zewnętrznych.

Ta lekcja dotyczy [specyfikacji MCP z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

To lokalne ćwiczenie do lekcji [Wnioski z wczesnego wdrażania](../../README.md).
Uruchomienie i sprawdzenie zajmie 10–15 minut, nie licząc instalacji Pythona i
pobierania zależności.

Lekcja nadrzędna wyjaśnia pojęcia związane ze stdio, JSON-RPC, schematami i innymi elementami MCP.
W Pythonie dekorator rejestruje funkcję na serwerze, a model Pydantic opisuje i
weryfikuje dane strukturalne.

## Cele nauki

- Uruchom klienta i rozpoznaj wyniki trzech syntetycznych narzędzi.
- Wyjaśnij, dlaczego pobrany prompt sam w sobie nie wymusza weryfikacji przez człowieka.

## Wymagania

- Python 3.10 lub nowszy; bazą przykładu jest CPython `3.13.17`.
- `mcp==2.3.0`, przypięty w `requirements.txt`.
- `pytest==9.2.0` do testów, przypięty w `requirements-test.txt`.

Wersje SDK i protokołu są od siebie niezależne.

## Instalacja i uruchomienie

Otwórz terminal w katalogu głównym repozytorium, a następnie przejdź do katalogu przykładu:

```powershell
cd 07-LessonsfromEarlyAdoption\samples\python
```

W PowerShell w systemie Windows:

```powershell
python -m venv .venv
$env:PYTHONUNBUFFERED = "1"
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe client.py
.\.venv\Scripts\python.exe -m pytest tests -q
```

W systemie macOS lub Linux przejdź do `07-LessonsfromEarlyAdoption/samples/python`,
użyj `python3` do utworzenia środowiska, uruchom `export PYTHONUNBUFFERED=1`, a następnie
zastąp `.\.venv\Scripts\python.exe` przez `./.venv/bin/python`.
Nie są wymagane żadne dane uwierzytelniające. Klient uruchamia i zamyka podproces stdio;
nie uruchamia nasłuchującej usługi sieciowej.

Po pomyślnym uruchomieniu klient zwraca kod JSON zawierający między innymi następujące wartości:
pozostałe pola:

| Pole | Oczekiwana wartość |
| --- | --- |
| `protocol_version` | `"2026-07-28"` |
| `support.article_id` | `"KB-DEMO-001"` |
| `healthcare.case_id` | `"DEMO-001"` |
| `healthcare.synthetic` | `true` |
| `finance.expected_loss_usd` | `"12.00"` |
| `catalog.external_systems` | `[]` |

Polecenie testowe powinno zakończyć się niezerową liczbą zaliczonych testów i bez
błędów. Klient wywołuje trzy narzędzia, odczytuje zasób i pobiera prompt do weryfikacji w jednym uruchomieniu;
nie wywołuje modelu.

Uruchamiaj `server.py` bezpośrednio wyłącznie wtedy, gdy podłączasz klienta MCP korzystającego ze stdio. Proces oczekuje na
JSON-RPC na stdin; nie jest interaktywną aplikacją terminalową. Nigdy nie wypisuj
komunikatów diagnostycznych na stdout, ponieważ ten strumień przenosi komunikaty protokołu.

## Rozwiązywanie problemów

- **Nie można znaleźć Pythona:** Zainstaluj Pythona i ponownie otwórz terminal; użyj
  `python --version` (lub `python3 --version` w systemie macOS//Linux) aby to sprawdzić.
- **Nie można zainstalować zależności:** Sprawdź połączenie z siecią i dostępność pakietu,
  a następnie ponownie uruchom polecenie instalacji w katalogu przykładu. Pliki
  wymagań przypinają bezpośrednie zależności, ale nie wszystkie zależności przechodnie.
- **Nie można znaleźć modułu:** Uruchom polecenia instalacji i klienta za pomocą interpretera Pythona z
  wirtualnego środowiska, a nie interpretera systemowego.
- **Wygląda na to, że serwer czeka:** Zatrzymaj bezpośrednio uruchomiony `server.py` za pomocą
  Ctrl+C i uruchom `client.py` zamiast tego. Serwer oczekuje komunikatów protokołu na
  stdin, a nie wpisywanych poleceń.
- **`server/discover` przekracza limit czasu:** Sprawdź, czy `PYTHONUNBUFFERED=1` jest ustawione w
  terminalu, a następnie ponownie uruchom klienta. Nie wiadomo, czy to pomoże: SDK nie
  przekazuje tej zmiennej do podprocesu serwera, a przekroczenia limitu czasu zdarzały się nawet
  gdy była ustawiona. Jeśli problem nie ustąpi, zapisz pełny komunikat błędu, wersję Pythona
  i wersje zainstalowanych pakietów. Nieprzypięte zależności przechodnie mogą się różnić
  w zależności od instalacji.
- **Test kończy się niepowodzeniem lub wyniki są inne:** Sprawdź wersje Pythona i zainstalowanego SDK,
  a także zapoznaj się ze zgłoszonym błędem.

## Analiza implementacji

[server.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/server.py) rejestruje narzędzia, zasób i prompt za pomocą
`MCPServer` dekoratorów. Modele Pydantic generują schematy danych strukturalnych dla wyników narzędzi.
Typy `Literal` w Pythonie ograniczają dane wejściowe dla obsługi klienta i opieki zdrowotnej do określonych
wartości; schematy z ciągami dziesiętnymi ograniczają dane wejściowe dotyczące finansów. Serwer zwraca
jawne błędy narzędzi dla nieprawidłowych danych wejściowych. Adnotacje narzędzi opisują ich działanie,
ale nie nadają uprawnień ani ich nie egzekwują.

[client.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/client.py) korzysta z własnego środowiska `sys.executable` do
podprocesu. W tym SDK tylko tryb przypiętego klienta zapewnia syntetyczne wykrywanie,
dlatego jawnie wysyła `server/discover`, weryfikuje zwrócone wersje
i przyjmuje rzeczywisty wynik. Żadne buforowane wykrywanie nie jest uznawane za dowód.

[testy/test_scenarios.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) obejmują oba tematy związane z obsługą klienta,
przypadek medyczny, wszystkie reklamowane prymitywy, dokładne granice strat i zaokrągleń,
nieprawidłowe argumenty, brakujący zasób `-32602`, udokumentowanego
klienta, surowe metadane nowoczesnego wyniku oraz nieobsługiwane wersje. `-32022`.

## Pochodzenie i ograniczenia

Rejestracja opiera się na oficjalnym kodzie źródłowym dostępnym pod adresem
`modelcontextprotocol/python-sdk@2118f14f8a19bc158d8a1cf90af58d85d187f849`:

- [Przykład narzędzia i zasobu](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py).
- [Przykład promptu](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/prompts/tutorial001.py).
- [Implementacja klienta](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/client.py).
- [Implementacja wykrywania i przyjmowania](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/session.py).

Dane domenowe i przykłady obliczeń zostały przygotowane na potrzeby nauczania; nie są skopiowane z
wdrożeń klientów ani modeli klinicznych lub/finansowych. Przetestowano wyłącznie lokalne stdio.
Nie testowano HTTP, uwierzytelniania, wdrażania, kierowania do modeli, zgodności z przepisami, serwerów zewnętrznych
ani uruchamiania w systemach innych niż Windows. Zgodność wsteczna SDK
nie jest wyłączona ani objęta tymi testami.

## Podsumowanie i kolejne kroki

Wróć do [trzech scenariuszy](../../README.md#three-illustrative-scenarios)
i porównaj ich opisy z wynikami. Przykład pobiera syntetyczne
dane i prompt do weryfikacji; nie wymusza zatwierdzenia ani nie wywołuje modelu. Następnie
rozwiąż test sprawdzający wiedzę z lekcji nadrzędnej.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->