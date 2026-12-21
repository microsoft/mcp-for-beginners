# Zadanie: aplikacja Kamień–papier–nożyce

Ta lekcja jest zgodna ze [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

To projekt startowy korzystający ze stdio, a nie zestaw plików do skopiowania do innego projektu.

## Czego się nauczysz

Rozszerz prezentację wyniku narzędzia w aplikacji MCP.

## Wymagania wstępne

Zapoznaj się z [lekcją MCP Apps](../../README.md) i użyj Node.js 26.14.0 LTS
po sklonowaniu całego repozytorium.

## Budowanie i uruchamianie

W tym katalogu:

```sh
cd my-app
npm ci
npm run build
```

Korzystając z `my-app`, skonfiguruj nowoczesny host obsługujący MCP Apps, aby uruchomić serwer
za pomocą `node --import tsx main.ts`, albo użyj Inspector, aby go uruchomić i wywołać:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node --import tsx main.ts \
  --protocol-era modern --method tools/call --tool-name play-rps \
  --tool-arg choice=rock
```

Wynik informuje o wygranej, przegranej lub remisie; wybór serwera jest losowy.
Host lub Inspector uruchamia serwer przez standardowe wejście i wyjście
(stdio), więc nie uruchamiaj osobnego `npm start` dla tego połączenia.

## Rozszerz aplikację

Narzędzie `play-rps` odsyła do dołączonego `ui://get-time/mcp-app.html` zasobu.
Rozszerz prezentację wyniku w `src/mcp-app.ts`, a następnie przebuduj projekt. Użyj
[pełnego przykładu HTTP](../../code/typescript/README.md) aby połączyć się z dołączonym
hostem przeglądarkowym zamiast konfigurować desktopowy host stdio.

## Rozwiązywanie problemów

Jeśli nie można załadować zasobu interfejsu użytkownika, przebuduj projekt z użyciem `my-app` aby wygenerować jego kod HTML.
Jeśli Inspector nie może zainstalować pakietu z Twojego rejestru, zapoznaj się z
[alternatywną metodą kompilacji ze źródeł](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md).

## Sprawdź swoją wiedzę

Czy ten projekt startowy stdio zawiera hosta przeglądarkowego? Nie. Do testowania w przeglądarce użyj podanego przykładu HTTP
i jego hosta.

## Podsumowanie

Host renderuje zasób aplikacji powiązany z `play-rps` narzędziem.

## Co dalej

Porównaj wprowadzone zmiany z [pełnym przykładem HTTP](../../code/typescript/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->