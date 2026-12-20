# Bezstanowy rdzeń w Pythonie

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Poznaj wykrywanie, metadane poszczególnych wywołań, jawne uchwyty oraz
autoryzację między replikami. Przeczytaj [lekcję i ostrzeżenie dotyczące tożsamości dostępnej wyłącznie lokalnie](../../README.md)
przed uruchomieniem trybu HTTP.

## Wymagania wstępne i konfiguracja

Użyj Pythona 3.13.17. W tym katalogu utwórz i aktywuj środowisko wirtualne,
a następnie zainstaluj dokładnie przypięte wersje:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

W systemie macOS/Linux, aktywuj za pomocą `source .venv/bin/activate` zamiast tego.
Przypięte wersje to MCP SDK 2.3.0, Uvicorn 0.54.0 i httpx2 2.17.0.
Minimalna obsługiwana wersja SDK to 2.0.0; wersją docelową repozytorium jest 2.3.0.

## Uruchom

```powershell
python -W error client.py
```

Oczekuj wykrycia `2026-07-28`, odrzucenia celowo nieobsługiwanej
wersji (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`, a także
`Documents: guide`. Oba wywołania STDIO zgłaszają replikę `stdio`.

W trybie HTTP pozostaw ten serwer uruchomiony:

```powershell
python -W error server.py --http
```

W drugim terminalu, używając tego samego środowiska:

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

Oczekuj różnych replik przy tworzeniu i kontynuacji; ponadto `Documents: guide`.
zatrzymaj serwer za pomocą Ctrl+C.

Brama natychmiast przekazuje fragmenty odpowiedzi, w tym potwierdzenia subskrypcji. Jedynie
tylko `subscriptions/listen` nie ma limitu czasu odczytu; zwykłe
wywołania zachowują pięciosekundowy limit czasu dla żądań do serwera nadrzędnego. Brama zamyka odpowiedź z serwera nadrzędnego
po zakończeniu strumienia odbiorcy. Zobacz [lekcję 3.19](../../../19-subscriptions/README.md)
poświęconą zdarzeniom zmian i ponownemu nasłuchiwaniu; katalog tego zestawu się nie zmienia.
Jawnie określona wersja serwera dostarcza zalecane metadane tożsamości odpowiedzi
. Ta tożsamość nigdy nie zastępuje poświadczenia dydaktycznego.

## Weryfikacja

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

Oczekuj pięciu zaliczonych testów i dwóch wymienionych narzędzi. Testy uruchamiają i zatrzymują własne
serwery. Informacje o pochodzeniu API i ograniczeniach dowodów znajdują się w [lekcji](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->