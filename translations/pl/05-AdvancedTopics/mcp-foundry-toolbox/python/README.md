# Przykład w Pythonie: hostowany agent z Foundry Toolbox

**Opcjonalnie – wymagane środowisko chmurowe.** Ten przykład należy do
[lekcji 5.18](../README.md), która wykracza poza bezpłatny kurs dla początkujących.

> [!WARNING]
> **Wymaga Azure (płatnych zasobów).** Potrzebujesz subskrypcji Azure,
> projektu Microsoft Foundry z zestawem narzędzi i wdrożonym modelem. Te
> zasoby mogą generować koszty, dopóki istnieją. Postępuj zgodnie z instrukcjami
> [Usuwanie zasobów](#clean-up) po zakończeniu.

<!-- Separate callouts. -->

> Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Zastrzeżenie dotyczące hostowanego punktu końcowego:** Ten cel dotyczy lokalnego kodu i narzędzi
w tym kursie, a nie hostowanego punktu końcowego Foundry Toolbox. Ten przykład nie
potwierdza, której wersji MCP używa ten punkt końcowy. Przeczytaj zastrzeżenie w
[lekcji 5.18](../README.md) przed poleganiem na jakimkolwiek `2026-07-28` zachowaniu, a
śledź postępy w [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Zawartość

| Plik | Przeznaczenie |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | Hostowany agent w `http://localhost:8088`. Pobiera narzędzia z zestawu narzędzi, w którym `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | Wysyła pytanie do agenta i pyta Cię o zgodę przed uruchomieniem narzędzia wymagającego zatwierdzenia. |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | Test zatwierdzania: tylko biblioteka standardowa, więc łatwo go przetestować. |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | Testy zatwierdzania działające offline. Nie wymagają Azure. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | Szablon ustawień. Skopiuj go do `.env`; nigdy nie commituj `.env`. |

## Wymagania wstępne

- Python 3.13 lub nowszy.
- Subskrypcja Azure, projekt Foundry, wdrożony model czatu i
  zestaw narzędzi. Na potrzeby demonstracji zatwierdzania oznacz jedno narzędzie zestawu narzędzi jako
  `require_approval=always`. Zobacz
  [Pobieranie punktu końcowego zestawu narzędzi](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- Zalogowany [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  za pomocą `az login`i dostępem do projektu.

## Konfiguracja

Uruchom te polecenia z tego `python` folderu:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Edytuj `.env` i ustaw:

- `FOUNDRY_PROJECT_ENDPOINT`: punkt końcowy projektu,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: nazwę wdrożenia modelu.
- `TOOLBOX_NAME`: nazwę zestawu narzędzi. Agent używa domyślnej
  wersji.
- Opcjonalnie `TOOLBOX_ENDPOINT`: ustaw go na wersjonowany punkt końcowy
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) aby przypiąć konkretną
  wersję. Ma ona pierwszeństwo przed `TOOLBOX_NAME`.

## Uruchamianie testów offline

Te testy sprawdzają reguły zatwierdzania bez Azure:

```bash
python -m pytest -q
```

## Uruchamianie agenta i klienta

1. Uruchom hostowanego agenta w jednym terminalu:

   ```bash
   python main.py
   ```

2. W drugim terminalu (z aktywnym tym samym środowiskiem wirtualnym), zadaj
   pytanie wymagające użycia narzędzia wymagającego zatwierdzenia:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Gdy agent chce użyć narzędzia wymagającego zatwierdzenia, klient wyświetla
   nazwę i argumenty narzędzia oraz pyta `Approve this MCP tool call? (y/N):`Cię o zgodę. Wpisz `n`
   (lub naciśnij Enter) i upewnij się, że narzędzie nie zostanie uruchomione. Uruchom klienta
   ponownie i wpisz `y` aby pozwolić mu działać.

Jeśli przekierujesz dane wejściowe do klienta lub uruchomisz go bez terminala, odrzuci on każde
żądanie zatwierdzenia bez pytania. Klient nigdy nie wysyła `"store": false`,
ponieważ host potrzebuje zapisanych danych, aby dopasować Twoją odpowiedź do swojego żądania. Zobacz
[Za zatwierdzanie odpowiada Twój kod](../README.md#approval-is-your-codes-job).

## Usuwanie zasobów

1. Zatrzymaj agenta, naciskając Ctrl+C, usuń `.env`, a następnie
   dezaktywuj i usuń `.venv` jeśli nie są Ci potrzebne.
2. Usuń zestaw narzędzi i wszystkie inne utworzone zasoby. Postępuj zgodnie z instrukcjami
   [Usuwanie zasobów po zakończeniu](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->