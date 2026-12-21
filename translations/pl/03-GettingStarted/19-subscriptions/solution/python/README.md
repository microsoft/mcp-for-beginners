# Subskrypcje w Pythonie

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Nasłuchuj zmian na tablicy, ponownie pobieraj dane po każdym zdarzeniu i odzyskuj działanie po tym, jak serwer
zamknie strumień. Najpierw przeczytaj [omówienie lekcji](../../README.md) najpierw.

## Wymagania wstępne i konfiguracja

Użyj Python 3.13.17. W tym katalogu:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Na macOS/Linux, aktywuj za pomocą `source .venv/bin/activate` zamiast tego.
Jedynym przypiętym pakietem jest MCP SDK 2.3.0.

## Uruchom

```powershell
python -W error client.py
```

Klient uruchamia `server.py` za pośrednictwem stdio, przechodzi przez jeden cykl życia subskrypcji
i drukuje raport JSON. Porównaj go z
[oczekiwanym wynikiem](../../README.md#run-the-lab).

## Weryfikacja

```powershell
python -W error -m unittest -v test_subscriptions
```

Oczekuj 14 pomyślnie zakończonych testów. Większość łączy się bezpośrednio z serwerem działającym w procesie.
Test utraty transportu natomiast uruchamia dyspozytor JSON-RPC SDK przez strumienie pamięci,
zamyka wyjście serwera bez wyniku zakończenia i otwiera
nowe połączenie. Sprawdza `SubscriptionLost`, ponowne nasłuchiwanie, nowy stan migawkowy
po pominiętej zmianie, brak ponownego odtwarzania zdarzeń i dostarczanie nowych zdarzeń.
Testy ponawiania kierują serwer przez `recording_relay` z
`wire_recorder.py`, odrzucają pierwszą `add_task` odpowiedź i ponawiają próbę z i bez
jeden `operation_key`.
Test klienta opisanego w dokumentacji uruchamia klienta stdio jako `--record`i sprawdza zarejestrowany ślad.

## Zapisz ślad komunikacji

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Aby zarejestrować dowolny serwer stdio, w dowolnym języku, umieść rejestrator przed jego
poleceniem: `python wire_recorder.py --out trace.jsonl -- <server command>`.
Zobacz [Jak odróżnić strumień nasłuchiwania od strumienia wywołań](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->