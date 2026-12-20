# Zadania w Pythonie

Ta lekcja jest zgodna ze specyfikacją [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Włącz opcję `io.modelcontextprotocol/tasks` rozszerzenia, zapisz uchwyt zadania,
uruchom ponownie serwer i odpytuj o wynik, używając tego samego uchwytu. Najpierw przeczytaj
[przegląd lekcji](../../README.md) najpierw.

## Wymagania wstępne i konfiguracja

Użyj Pythona 3.13.17. W tym katalogu:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

W systemie macOS/Linuxie aktywuj środowisko za pomocą `source .venv/bin/activate` zamiast tego.
Jedyną przypiętą zależnością jest MCP SDK 2.3.0. SQLite jest dostarczane z Pythonem.

## Pliki

| Plik | Do czego służy |
| --- | --- |
| `server.py` | Serwer raportów. `TasksExtension` udostępnia kontrakt Tasks na poziomie protokołu i przechowuje zadania w SQLite. |
| `client.py` | Modele Tasks, `TaskClient`, `TasksClientExtension`, oraz demonstrację stdio, która uruchamia się ponownie w trakcie zadania. |
| `wire_trace.py` | Uruchamia serwer przez Streamable HTTP w pamięci, z dwoma demonstracyjnymi klientami, i zapisuje przebieg komunikacji. |
| `fixtures/wire-trace-2026-07-28.json` | Ślad komunikacji zapisany w repozytorium. |
| `test_tasks.py` | 21 testów, po jednym dla każdego zachowania opisanego w [lekcji](../../README.md#verify-the-behavior). |

## Uruchom

```powershell
python -W error client.py
```

Klient uruchamia `server.py` trzykrotnie przez stdio. Każdy proces serwera
korzysta z tego samego pliku SQLite, więc trzeci proces może wznowić zadanie utworzone przez
drugi. Klient wyświetla raport JSON. Porównaj go z
[oczekiwanym wynikiem](../../README.md#run-the-lab).

Klient usuwa swój katalog stanu (`.task-state`) po zakończeniu działania. Aby zachować
`tasks.db` i `handle.json` do sprawdzenia, uruchom
`python -W error client.py --keep-state`.

## Sprawdź ślad komunikacji

```powershell
python -W error wire_trace.py --check
```

Oczekuj wiersza zaczynającego się od `Checked 8 exchanges` i kończącego się na
`every request sent 2026-07-28.` Test sprawdza również, czy każde
`tasks/*` żądanie zawierało identyfikator zadania w `Mcp-Name` nagłówku.

Plik fixture zawiera własną nazwę klienta i wersję SDK. Po uaktualnieniu
SDK wygeneruj go ponownie za pomocą `python -W error wire_trace.py` i przejrzyj
diff przed zatwierdzeniem.

## Weryfikacja

```powershell
python -W error -m unittest -v test_tasks
```

Oczekuj 21 zaliczonych testów. Większość działa z serwerem Streamable HTTP działającym w pamięci
i używa fałszywego zegara, więc nic nie czeka i nic nie nasłuchuje na porcie. Test
wznowienia zamyka jeden serwer i klienta, a następnie uruchamia nowy serwer i klienta
na tym samym pliku SQLite. Test klienta opisanego w dokumentacji uruchamia się `client.py` jako
podproces.

Te same testy możesz uruchomić również za pomocą pytest:

```powershell
python -m pytest -q -p no:cacheprovider
```

Oczekuj `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->