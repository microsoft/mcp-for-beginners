# Bezstanowy rdzeń w TypeScript

Ta lekcja jest zgodna ze [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Poznaj nowoczesną negocjację, metadane dla każdego wywołania, jawne uchwyty i rotacyjne
kierowanie. Przeczytaj [lekcję i ostrzeżenie o tożsamości dostępnej tylko lokalnie](../../README.md)
przed uruchomieniem trybu HTTP.

## Wymagania wstępne i konfiguracja

Użyj Node.js 26.14.0 i Python 3.13.17 do uruchomienia standardowego modułu testowego.
W tym katalogu:

```powershell
npm ci
npm run build
```

Modułowe pakiety klienta/i serwera/oraz rdzenia są przypięte do wersji 2.4.0, adapter Node do
2.1.2, Zod do 4.6.7, a TypeScript do 6.0.3. Minimalna obsługiwana wersja modularnego SDK
to 2.0.0; przykład wykorzystuje nowszy cel repozytorium.

To `cross-spawn` nadpisanie przypina zatwierdzenie wydania upstream 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, zgodnie z konwencją repozytorium
dla poprawionej zależności uruchamiającej procesy w systemie Windows. npm weryfikuje
integralność archiwum w pliku blokady; obejście TLS nie jest potrzebne.

## Uruchom

```powershell
npm run client
```

Klient sonduje rzeczywisty serwer STDIO, używając automatycznej negocjacji obsługującej wyłącznie nowoczesny protokół.
Oczekuj wykrywania, dwóch nazw narzędzi i wyniku zawierającego `guide`.

W przypadku HTTP pozostaw ten serwer uruchomiony:

```powershell
npm start -- --http
```

W innym terminalu:

```powershell
npm run client -- --url http://127.0.0.1:8017/mcp
```

Oczekuj `guide` w wyniku. Testy sprawdzają, czy zwrócona replika różni się
od repliki utworzonej. Zatrzymaj serwer za pomocą Ctrl+C.

## Zweryfikuj

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket node build\server.js
```

Oczekuj pięciu pomyślnych testów z `test_protocol.py`następnie jednego pomyślnego testu z
wspólnego `test_transcript.py`, a także dwóch wymienionych narzędzi. Testy uruchamiają i zatrzymują
własne serwery. Informacje o pochodzeniu API i ograniczeniach dowodów znajdziesz w [lekcji](../../README.md#inspector-and-source-provenance).

## Dlaczego serwer opakowuje transport STDIO

Specyfikacja mówi, że serwer **MUST** odpowiadać na żądanie, którego wersji protokołu
nie implementuje, komunikatem `UnsupportedProtocolVersionError` (`-32022`)oraz że
przyjmuje lub odrzuca każde żądanie niezależnie
([Negocjowanie wersji protokołu](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).
W SDK 2.4.0 metoda `serveStdio` sprawdza wersję tylko podczas otwierania połączenia.
Po pierwszym nowoczesnym żądaniu przekazuje kolejne żądania dalej bez sprawdzania.

`server.ts` Dlatego przekazuje niewielki `VersionCheckedStdio` transport do
`serveStdio`. Zwraca `-32022` dla każdego żądania, które deklaruje nieobsługiwaną
wersję, a wszystko inne przekazuje dalej. Krok we wspólnym transkrypcie
`unsupported-version` zawodzi bez tego. Obsługa HTTP sprawdza już każde
żądanie, więc nie potrzebuje opakowania. Szczegóły zawiera
[karta migracji TypeScript](../../../20-migrate-legacy-peer/cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->