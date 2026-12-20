# Wejście w wielu rundach w TypeScript

Ta lekcja jest zgodna ze specyfikacją [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Poznaj typowane funkcje pomocnicze do pozyskiwania danych, podpisany stan, jawne dane wejściowe użytkownika i ponowną próbę
z nowym identyfikatorem. Przeczytaj o [tożsamości i granicach ponownego odtwarzania](../../README.md#protect-continuation-state).

## Wymagania wstępne i konfiguracja

Do standardowego test runnera użyj Node.js 26.14.0 i Python 3.13.17.
W tym katalogu:

```powershell
npm ci
npm run build
```

Modularne pakiety klienta/serwera/i core są przypięte do wersji 2.4.0, adapter Node.js do wersji
2.1.2, Zod do wersji 4.6.7, a TypeScript do wersji 6.0.3. Minimalna obsługiwana wersja modularnego SDK
to 2.0.0; ten przykład korzysta z nowszego celu repozytorium.

Wpis `cross-spawn` override przypina zatwierdzenie upstream w wersji 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, zgodnie z konwencją repozytorium
dotyczącą poprawionej zależności do uruchamiania procesów w systemie Windows. npm weryfikuje
integralność archiwum w pliku lock; nie jest potrzebne omijanie weryfikacji TLS.

## Uruchom

```powershell
npm run client
```

Oczekuj `input_required: original request has ended`. Wpisz `brief` gdy
pojawi się monit. Tablica `complete:` zawartości zawiera `brief note about MCP`.
Powtórz z `decline` lub `cancel`; oczekuj wyniku błędu bez notatki.

W przypadku HTTP pozostaw ten serwer uruchomiony:

```powershell
npm start -- --http
```

W drugim terminalu:

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

Interakcja przebiega tak samo. Zatrzymaj serwer, naciskając Ctrl+C.

## Weryfikacja

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

Oczekuj pięciu zaliczonych testów i narzędzia `preview_note` Narzędzie. Testy uruchamiają i zatrzymują
własne serwery. Inspector sprawdza wykrywanie; testy klienta SDK obejmują
pełną wymianę. Zobacz [źródła API i dowody](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->