# Uruchamianie przykładowej aplikacji MCP

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Uruchom lokalny serwer MCP udostępniający interaktywne interfejsy aplikacji zgodne z
hostem.

## Czego się nauczysz

Uruchom serwer, połącz hosta i sprawdź wynik narzędzia oraz jego interfejs.

## Wymagania wstępne

Ukończ lekcję [MCP Apps](../../README.md), używaj Node.js 26.14.0 LTS i
zacznij od pełnego klonu repozytorium. Potrzebujesz VS Code z Copilotem albo
dołączonego podstawowego hosta i przeglądarki.

## Instalacja

1. Przejdź do folderu *my-app* folder
1. Uruchom `npm ci` aby zainstalować zablokowane zależności frontendu i backendu.

Przed uruchomieniem serwera zbuduj deklaracje backendu i interfejs użytkownika frontendu:

```sh
npm run build
```

Kompilacja sprawdza typy backendu i zapisuje pakiet UI w `dist/mcp-app.html`.
Wygenerowane pliki nie są zatwierdzane w repozytorium. Uruchom `npm test` aby ponownie zbudować i uruchomić
serwer bez hosta obsługującego interfejs użytkownika.

## Uruchamianie backendu

`npm start` uruchamia dwa procesy: Vite ponownie buduje interfejs aplikacji (`mcp-app.html`)
po wprowadzeniu zmian, a `tsx` uruchamia serwer (`main.ts`). Skrypt działa również w systemie
Windows.

Ta aplikacja składa się z dwóch części: backendu i hosta.

Uruchom backend, wywołując:

```sh
npm start
```

Uruchamia to backend pod adresem `http://127.0.0.1:3001/mcp`. Udostępnia `get-time`,
`get-faq`, `play-rps`, `get-app-info`, `simple-click`, a także narzędzie aplikacji
o nazwie `ping` (a nie usuniętą metodę ping protokołu). Wszystkie oprócz `ping`
łączą się z zasobem interfejsu użytkownika (`ui://...`) renderowanym przez hosta.

Przykładowa aplikacja działa wyłącznie na interfejsie loopback i zezwala na źródła przeglądarki `http://127.0.0.1:8080`
oraz `http://localhost:8080`. Nie udostępniaj publicznie przekierowanego portu. Zdalne
wdrożenie wymaga jawnych, zaufanych ustawień nagłówków Host/i Origin, HTTPS oraz
uwierzytelniania; wdrażanie nie jest częścią tego lokalnego ćwiczenia.

## Opcja 1: Przetestuj aplikację w Visual Studio Code

Gdy backend działa, wybierz **Copilot** jako cel sesji VS Code.
Uruchom **MCP: Add Server**, wybierz **HTTP**, i wpisz
`http://127.0.0.1:3001/mcp`. Nadaj serwerowi nazwę i wybierz **Global** >
**Copilot Global**, oraz zapoznaj się z ewentualnymi monitami dotyczącymi zaufania.

Poproś Copilota o użycie narzędzia serwera `get-faq` i sprawdź wynik działania narzędzia.
Host obsługujący MCP Apps może renderować powiązany interfejs, tak jak w tym
wcześniejszym przykładzie z VS Code:

![Interfejs FAQ pokazujący odpowiedź dotyczącą gwarancji i pole zapytania.](../../../../../../translated_images/pl/vscode-ui.f2771dcfce25ca0f.webp)

## Opcja 2: Przetestuj aplikację za pomocą hosta

Ta lekcja zawiera kopię podstawowego hosta z
<https://github.com/modelcontextprotocol/ext-apps> w repozytorium
[*ext-apps/examples/basic-host*](../../ext-apps/examples/basic-host/README.md).
Jest on instalowany i budowany samodzielnie, więc nie musisz klonować repozytorium
repozytorium nadrzędnego. Zawiera ono więcej hostów, jeśli chcesz wypróbować inne.

Pozostaw uruchomiony backend z poprzedniego kroku, a następnie otwórz osobny terminal:

1. Przejdź do folderu *03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host*.

1. Zainstaluj zależności:

    ```sh
    npm ci
    ```

1. Zbuduj i uruchom hosta:

    ```sh
    npm start
    ```

    Host jest dostępny pod adresem `http://localhost:8080` (a jego piaskownica na porcie
    8081). Otwórz go w przeglądarce; połączy się z backendem pod adresem
    `http://127.0.0.1:3001/mcp`. Host wyświetla selektor serwera i narzędzia:

    ![Basic host with get-time selected and a Call Tool button.](../../../../../../translated_images/pl/mcp-app.50dd20a779bea32f.webp)

Dołączony host jest przypięty do `2026-07-28` i nie ponawia próby przy użyciu starszego transportu SSE
Używaj Node.js 26.14.0 LTS oraz hosta MCP Apps obsługującego tę
wersję protokołu.

## Przetestuj aplikację

Wypróbuj aplikację w następujący sposób:

- Wybierz **Call Tool** przycisk z zaznaczonym `get-time` . Zwrócony
  znacznik czasu jest różny:

    ![Wynik narzędzia wyświetlający znacznik czasu i wskaźnik ładowania interfejsu.](../../../../../../translated_images/pl/tool-result.cfec4814ce8e0146.webp)

Sprawdź wynik narzędzia i wyrenderowany interfejs, zanim przejdziesz dalej.

## Rozwiązywanie problemów

Jeśli host nie może się połączyć, sprawdź, czy backend nadal działa pod adresem
`http://127.0.0.1:3001/mcp`. Jeśli interfejs się nie pojawia, upewnij się, że
Twój host obsługuje MCP Apps, i sprawdź wynik narzędzia.

## Sprawdź swoją wiedzę

Czy przykład lokalnej aplikacji zapewnia uwierzytelnianie produkcyjne? Nie. Aplikacja nasłuchuje na
interfejsie loopback i wymaga dodatkowych zabezpieczeń przed zdalnym wdrożeniem.

## Podsumowanie

Host MCP Apps może renderować zasób interfejsu użytkownika powiązany z narzędziem.

## Co dalej

Zapoznaj się z [podstawowym hostem](../../ext-apps/examples/basic-host/README.md) aby dowiedzieć się,
jak renderuje interfejsy aplikacji.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->