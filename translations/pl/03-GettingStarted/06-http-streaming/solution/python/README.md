# Przesyłanie postępu MCP przez HTTP

Ta lekcja dotyczy [specyfikacji MCP z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Uruchom lokalny serwer HTTP i klienta, które raportują postęp podczas wywołania narzędzia.

## Czego się nauczysz

Odbierania powiadomień o postępie przypisanych do konkretnego żądania przez Streamable HTTP.
Te powiadomienia dotyczą żądania narzędzia, które je wywołało.

## Wymagania wstępne

Użyj CPython **3.13.17** i **mcp==2.3.0**.

## Konfiguracja i uruchamianie

W tym katalogu:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

W systemie macOS lub Linux aktywuj środowisko poleceniem `source .venv/bin/activate`.
W drugim terminalu, korzystając z tego samego środowiska, uruchom `python client.py`.
Punkt końcowy to `http://127.0.0.1:8000/mcp`.
Oczekuj rosnących raportów postępu `1.0/3.0`, `2.0/3.0`, `3.0/3.0`, a następnie
nazw przetworzonych plików i komunikatu `hello`.

## Czego się nauczysz

`process_files` symuluje pracę; nie odczytuje plików z dysku.
`ctx.report_progress` wysyła powiadomienia jako zdarzenia Server-Sent Events (SSE) w
odpowiedzi na żądanie HTTP POST. Zwykła trasa FastAPI `/stream` nie jest implementacją MCP
i nie jest tu używana. Dawny `welcome.html` nie jest obsługiwany przez
ten przykład.

Serwer jest bezstanowy: każde żądanie zawiera własny kontekst protokołu. Wiąże się
wyłącznie z interfejsem loopback ((lokalnym komputerem)) i weryfikuje nagłówki Host i Origin
aby ograniczyć adresy i źródła przeglądarki, które akceptuje.
Klient korzysta z nowoczesnego wykrywania i metadanych dla każdego żądania. Nie wysyła
`initialize`, nie używa nagłówka sesji ani nie otwiera samodzielnego strumienia GET.
Nie włączaj `json_response=True` jeśli potrzebujesz strumieniowego przesyłania postępu.
Ta lokalna lekcja bez uwierzytelniania nie jest wdrożeniem internetowym; zanim udostępnisz punkt końcowy innym użytkownikom, przejdź do
lekcji dotyczącej autoryzacji.

Uruchom [wspólne testy w Pythonie](../../../tests/python/README.md) z katalogu głównego repozytorium. Weryfikują one rzeczywisty postęp HTTP, nagłówki routingu, błędy wersji
i odrzucone wartości nagłówków Host
i/Origin.

Przykładowe wzorce: [postęp w SDK](https://py.sdk.modelcontextprotocol.io/handlers/progress/)
i [HTTP strumieniowe](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).

## Rozwiązywanie problemów

Jeśli klient nie może się połączyć, sprawdź, czy serwer nadal działa w
pierwszym terminalu i czy port 8000 nie jest już zajęty. Jeśli importy kończą się błędem,
aktywuj środowisko, w którym zainstalowano wymagane pakiety.

## Sprawdź swoją wiedzę

Czy `process_files` odczytuje pliki z dysku? Nie. Symuluje pracę i raportuje
postęp dla podanych nazw.

## Podsumowanie

Klient odbiera powiadomienia o postępie przypisane do konkretnego żądania, gdy działa lokalny serwer HTTP.

## Co dalej

Kontynuuj naukę z [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->