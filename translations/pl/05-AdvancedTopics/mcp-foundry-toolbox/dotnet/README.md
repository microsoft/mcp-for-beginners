# .NET: przykład hostowanego agenta z Foundry Toolbox

**Opcjonalnie — wymagane środowisko chmurowe.** Ten przykład należy do
[lekcji 5.18](../README.md), która nie należy do bezpłatnej ścieżki dla początkujących.

> [!WARNING]
> **Wymaga Azure (i płatnych zasobów).** Potrzebujesz subskrypcji Azure,
> projektu Microsoft Foundry z toolboxem oraz wdrożonego modelu. Te
> zasoby mogą generować koszty, dopóki istnieją. Po zakończeniu wykonaj
> [Czyszczenie](#clean-up) .

<!-- Separate callouts. -->

> Ta lekcja jest zgodna ze specyfikacją [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Uwaga dotycząca hostowanego punktu końcowego:** Ten cel dotyczy lokalnego kodu
i narzędzi używanych w tym kursie, a nie hostowanego punktu końcowego Foundry Toolbox. Ten przykład nie
potwierdza, której wersji MCP używa ten punkt końcowy. Przeczytaj uwagę w
[lekcji 5.18](../README.md) przed poleganiem na jakimkolwiek `2026-07-28` działaniu i
śledź postępy w [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Zawartość

| Projekt | Przeznaczenie |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | Hostowany agent pod adresem `http://localhost:8088`. Pobiera narzędzia z toolboxa o nazwie `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | Wysyła pytanie do agenta i pyta o zgodę przed uruchomieniem każdego narzędzia, które jej wymaga. |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | Sprawdzenie zatwierdzenia. Bez zależności pakietowych, więc łatwo je przetestować. |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | Testy dymne sprawdzające zatwierdzanie w trybie offline. Azure nie jest potrzebne. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | Szablon ustawień. Skopiuj go do `.env`; nigdy nie zatwierdzaj `.env`. |

`HostedAgent` używa `Microsoft.Agents.AI.Foundry` oraz
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`, które są
pakietami w wersji przedpremierowej.

## Wymagania wstępne

- [zestawu .NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- Subskrypcja Azure, projekt Foundry, wdrożony model czatu oraz
  toolbox. Na potrzeby demonstracji zatwierdzania oznacz jedno narzędzie toolboxa jako
  `require_approval=always`. Zobacz
  [Pobieranie punktu końcowego toolboxa](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- Narzędzie [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  zalogowane za pomocą `az login`, z dostępem do projektu.

## Konfiguracja

Uruchom te polecenia z tego `dotnet` katalogu:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Edytuj `.env` i ustaw:

- `FOUNDRY_PROJECT_ENDPOINT`: punkt końcowy projektu,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: nazwę wdrożonego modelu.
- `TOOLBOX_NAME`: nazwę toolboxa.

Agent zgłasza błąd i zatrzymuje się, jeśli brakuje którejkolwiek z tych wartości. `AddFoundryToolboxes`
łączy się z punktem końcowym toolboxa przeznaczonym dla konsumentów, więc ten przykład zawsze korzysta z
domyślnej wersji toolboxa. Aby użyć nowej wersji, ustaw ją jako aktywną; zobacz
[Przypinanie wersji toolboxa](../README.md#pin-a-toolbox-version).

## Uruchamianie testów offline

```bash
dotnet run --project tests
```

Uruchomienie wypisuje `PASS` dla każdego testu i kończy działanie kodem różnym od zera, jeśli którykolwiek
test zakończy się niepowodzeniem.

## Uruchamianie agenta i programu wywołującego

1. Uruchom hostowanego agenta w jednym terminalu:

   ```bash
   dotnet run --project HostedAgent
   ```

2. W drugim terminalu zadaj pytanie wymagające użycia narzędzia, którego użycie musisz zatwierdzić:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Gdy agent chce użyć narzędzia wymagającego zatwierdzenia, program wywołujący wyświetla nazwę narzędzia
   i argumenty, a następnie pyta `Approve this MCP tool call? (y/N):`. Wpisz `n`
   (lub naciśnij Enter,) i potwierdź, że narzędzie nie zostanie uruchomione. Uruchom program wywołujący
   ponownie i wpisz `y` aby zezwolić na uruchomienie narzędzia.

Jeśli przekierujesz dane wejściowe do programu wywołującego, odmówi on każdej prośbie o zatwierdzenie
bez pytania. Program wywołujący nigdy nie wysyła `"store": false`, ponieważ host potrzebuje
zachowanego stanu, aby dopasować Twoją odpowiedź do swojego żądania. Zobacz
[Zatwierdzanie to zadanie Twojego kodu](../README.md#approval-is-your-codes-job).

## Czyszczenie

1. Zatrzymaj agenta za pomocą Ctrl+C i usuń `.env`.
2. Usuń toolbox oraz wszystkie inne utworzone zasoby. Po zakończeniu wykonaj
   [Czyszczenie](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->