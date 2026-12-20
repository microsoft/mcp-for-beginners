# Projektowanie narzędzi w Pythonie

> Ta lekcja jest zgodna ze [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Zbuduj punkt obsługi zamówień, którego narzędzia model może wybierać, a klient może
sprawdzać, zanim im zaufa. Najpierw przeczytaj [omówienie lekcji](../../README.md) najpierw.

## Wymagania wstępne i konfiguracja

Użyj Pythona 3.13.17. W tym katalogu:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

W systemie macOS/Linux aktywuj za pomocą `source .venv/bin/activate` zamiast tego.
`requirements.txt` przypina MCP SDK 2.3.0, a także Pydantic i `jsonschema`
wersje wybrane przez mechanizm rozwiązywania zależności, dzięki czemu wygenerowane schematy i hashe w
`tool_pins.json` pozostają niezmienne.

## Uruchamianie

```powershell
python -W error demo.py
python pin_tools.py --check
```

Demo łączy się z `server.py` oraz `untrusted_server.py` w tym samym procesie i wyświetla
raport JSON. Porównaj go z [oczekiwanym wynikiem](../../README.md#run-the-lab).
Kontrola przypiętych wersji wyświetla `All 4 tool definitions match their pins.` i kończy działanie kodem
0. Kończy działanie kodem 1, jeśli zmieniła się definicja któregokolwiek narzędzia lub ich kolejność.

Aby uruchomić punkt obsługi zamówień przez stdio, na przykład za pomocą MCP Inspector, użyj:

```powershell
python server.py
```

Jeśli celowo zmienisz nazwę narzędzia, tytuł, opis, schematy lub adnotacje,
sprawdź nową definicję, a następnie uruchom `python pin_tools.py` aby zaktualizować
`tool_pins.json`.

## Weryfikacja

```powershell
python -W error -m unittest -v test_tool_design
```

Oczekuj 37 zaliczonych testów. Większość łączy się bezpośrednio z serwerem działającym w tym samym procesie. Jeden
uruchamia `server.py` dwukrotnie jako podproces stdio, aby sprawdzić, czy lista narzędzi jest taka sama po ponownym uruchomieniu. Test sieciowy blokuje zapytania DNS i połączenia gniazdowe spoza interfejsu loopback
oraz pobieranie adresów URL podczas sprawdzania zdalnych
wartości. `$ref` wartości.

Jeśli masz `pytest` zainstalowany, uruchamia ten sam zestaw testów:

```powershell
python -m pytest -q test_tool_design.py
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->