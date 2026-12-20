# Odkrycie to nie to samo co zaufanie w Pythonie

> Ta lekcja jest zgodna z [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Zweryfikuj lokalny wpis rejestru, przypnij definicje narzędzi zatwierdzone przez użytkownika,
i traktuj wyniki narzędzi jako cytowane dane. Najpierw przeczytaj [przegląd laboratorium](../../README.md)
najpierw.

## Wymagania wstępne i konfiguracja

Użyj Python 3.13.17. W tym katalogu:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

W systemie macOS/Linux aktywuj za pomocą `source .venv/bin/activate` zamiast tego. Jedynym
przypięciem jest MCP SDK 2.3.0. Kontrola schematu używa `jsonschema`, które SDK
już instaluje.

## Uruchom

```powershell
python -W error client.py
```

Klient weryfikuje trzy wykazy w `fixtures`, uruchamia `server.py` za pośrednictwem
stdio trzykrotnie i wyświetla raport JSON. Porównaj go z
[oczekiwanym wynikiem](../../README.md#run-the-lab).

Opcjonalny moduł Beta jest opcjonalny. Każde uruchomienie startuje fixture na wolnym
`127.0.0.1` porcie, a następnie go zatrzymuje:

```powershell
python -W error server_card_elective.py --card accurate
python -W error server_card_elective.py --card drifted
python -W error server_card_elective.py --card invalid
```

## Pliki

| Plik | Cel |
| --- | --- |
| `trust_gate.py` | Walidacja wykazu, uzgadnianie pakietu, lista dozwolonych powiązana z originem, haszowanie definicji, bramka narzędzi i cytowane dane wyjściowe |
| `server.py` | Ta `MCPServer` fixture. Uruchom go za pomocą `--variant trusted` lub `--variant changed` przez stdio. W ramach modułu opcjonalnego `loopback_http` udostępnia go na `127.0.0.1` z AI Catalog i Server Card. |
| `client.py` | Instrukcja przejścia przez trzy uruchomienia |
| `server_card.py` | Pobieranie karty w module opcjonalnym Beta, walidacja i porównanie z `server/discover` |
| `server_card_elective.py` | Uruchamia moduł opcjonalny dla jednego wariantu karty |
| `skill_gate.py` | Bramka po stronie hosta w module Skills: kontrole manifestu, zatwierdzenia powiązane z originem, leniwe, zweryfikowane odczyty i `allowed-tools` nadawanie uprawnień |
| `fixtures/skills.json` | Trzy zapisane `skills/list` migawki: zaufana, z dodanym plikiem i ze zmienionym opisem |
| `test_discover_vs_trust.py` | 37 testów offline |
| `fixtures/` | Poprawny wykaz, niepoprawny wykaz, wykaz z błędną przestrzenią nazw oraz lokalne metadane pakietu wraz z jego `mcp-name` znacznikiem |
| `schema/` | Przypięte schematy rejestru i Server Card, ich licencje oraz [`SOURCE.txt`](../../../../../../06-CommunityContributions/discover-vs-trust/solution/python/schema/SOURCE.txt) z adresami URL, commitami i skrótami SHA-256 |

## Weryfikacja

```powershell
python -W error -m unittest -v test_discover_vs_trust
```

Oczekuj 37 pomyślnie zakończonych testów. Możesz też uruchomić je za pomocą
`python -m pytest -q -p no:cacheprovider test_discover_vs_trust.py`.

Testy nie korzystają z sieci poza `127.0.0.1` i nie wymagają poświadczeń, a fixture
nigdy niczego nie zapisuje. Większość łączy się z serwerem działającym w procesie. Testy modułu opcjonalnego
uruchamiają fixture HTTP na wolnym porcie loopback, a testy udokumentowanych skryptów
uruchamiają `client.py` oraz `server_card_elective.py` jako podprocesy z
ostrzeżeniami traktowanymi jako błędy.

| Klasa testów | Co potwierdza |
| --- | --- |
| `ListingTests` | Poprawny wykaz przechodzi walidację. Niepoprawny wykaz nie przechodzi walidacji przypiętego schematu, a wykaz z błędną przestrzenią nazw nie przechodzi kontroli przestrzeni nazw i własności. Podobne nazwy przestrzeni, niezgodności pakietów, nieprawidłowe znaczniki npm lub OCI, zakresy wersji i zmienione bajty schematu są odrzucane. |
| `DiscoveryIsNotPermissionTests` | Odkryte narzędzie nie może być wywołane, dopóki nie znajdzie się na liście dozwolonych. `readOnlyHint` nie przyznaje zatwierdzenia. Zatwierdzenie zależy od skonfigurowanego originu, a nie od `serverInfo`. |
| `ToolPoisoningTests` | Niezmieniona definicja przechodzi kontrolę. Zmieniony opis, nowe narzędzie lub zmiana wyłącznie adnotacji zostają zablokowane do czasu zatwierdzenia przez użytkownika. Zmienione dane wyjściowe i wstrzyknięty tekst pozostają cytowanymi danymi wraz ze swoim pochodzeniem. |
| `ServerCardElectiveTests` | Opcjonalny moduł Beta: zgodna karta odpowiada `server/discover` i nie przyznaje żadnych uprawnień, karta z rozbieżnościami ustępuje miejsca `server/discover`, nieprawidłowa karta nie przechodzi walidacji schematu, zwykły HTTP poza loopback jest odrzucany, a wpis katalogu musi zawierać dokładnie jedno z `url` lub `data`. |
| `DocumentedScriptsTests` | Oba skrypty uruchamiają się za pomocą `-W error`, nie zapisują niczego na stderr i wyświetlają kluczowe wyniki. |

Wróć do [przeglądu laboratorium](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->