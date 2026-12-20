# Praktyczny serwer TypeScript

Ta lekcja jest zgodna ze [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Użyj Node.js `26.14.0`, `@modelcontextprotocol/server` `2.4.0`, a także Zod
`4.6.7`. To jedna z opcji w
[praktycznej lekcji wdrożeniowej](../../README.md), której realizacja zajmuje około 60–120
minut, nie licząc konfiguracji i pobierania plików. Znaj podstawy TypeScriptu i narzędzi MCP.
Zbudujesz i uruchomisz serwer, przetestujesz jego narzędzie i zasób z typowaniem oraz
ustalisz, które odpowiedzi są symulowane.
SDK to biblioteka używana do budowania serwera. Szablon zasobu definiuje
adresy ze zmienną częścią, a walidacja sprawdza typy argumentów narzędzia.
Zdarzenia monitorowania to komunikaty emitowane przez program, aby rejestrować przebieg jego działania.

[src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts) pokazuje rejestrację narzędzi z typowaniem, walidację,
zdarzenia monitorowania oraz `test://{query}` szablon zasobu. Jego `demo-model`
uzupełnianie i wyniki wyszukiwania są symulowane; dane uwierzytelniające dostawcy nie są
wymagane. Opcje uzupełniania nie stanowią rzeczywistej implementacji strumieniowania ani
generowania tekstu przez model.

## Instalacja, budowanie i uruchamianie

W tym katalogu:

```powershell
npm ci
npm run build
npm start
```

serwer czeka na klienta przez standardowe wejście/wyjście (stdio). Używa
`serveStdio` do obsługi bieżącej wersji protokołu i odrzucania prób połączenia ze starszymi wersjami
Połączenia są zapisywane w standardowym strumieniu błędów (stderr), a nie w standardowym strumieniu wyjściowym (stdout),
, który przenosi komunikaty protokołu.
Naciśnij Ctrl+C, aby zatrzymać serwer. Aby przetestować go bez Inspector, zatrzymaj go i uruchom
poniższe wspólne testy; uruchamiają one własny serwer.

## Przetestuj obie implementacje Node

Wspólny zestaw testów znajduje się w
[../javascript/protocol.test.mjs](../../../../../04-PracticalImplementation/samples/javascript/protocol.test.mjs).
Zainstaluj również zależność klienta:

```powershell
Push-Location ..\javascript
npm ci
Pop-Location
npm ci
npm run build
npm test
```

Odkrywanie pozwala klientowi poznać możliwości serwera. Cztery testy uruchamiają
oba serwery i obejmują odkrywanie, operacje na narzędziu i zasobie, nieprawidłowe modele
oraz nieobsługiwane wersje. Sprawdzają też
metadane wyniku i pamięci podręcznej: metadane pamięci podręcznej określają, czy wynik można
przechowywać i ponownie wykorzystywać.
Oczekuj czterech zaliczonych testów i żadnych błędów. Jeśli brakuje zależności, sprawdź,
czy `npm ci` zakończyło się powodzeniem w obu katalogach. Jeśli brakuje kompilacji, ponownie uruchom
`npm run build` w tym katalogu.

## Sprawdź skompilowany serwer

Najpierw wykonaj instrukcje [konfiguracji Inspector CLI](../../README.md#inspector-cli-setup) :

```powershell
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Przykład nie ma odbiornika HTTP ani implementacji OAuth. OAuth to
platforma umożliwiająca przyznawanie dostępu do usług. Nie udostępniaj tego transportu podprocesu
jako zdalnej usługi bez uwierzytelniania.

## Sprawdź i kontynuuj

Znajdź rejestrację narzędzia z typowaniem `completion` w [src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts).
Co zwraca bez kontaktowania się z modelem?

Serwer korzysta z rejestracji narzędzi z typowaniem i waliduje dane wejściowe. Jego uzupełnianie
i wyniki zasobów są symulowane; żaden dostawca nie jest wywoływany. Wróć do
[ćwiczenia z lekcji](../../README.md#exercise) lub wypróbuj
[paginację](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->