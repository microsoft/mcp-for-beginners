# Czym jest Foundry Toolbox?

**Opcjonalnie – wymagana chmura.** Ta lekcja nie należy do bezpłatnej ścieżki dla początkujących.

**Poziom:** Średnio zaawansowany; opcjonalnie. **Szacowany czas:** 15 minut na
ćwiczenia praktyczne, jeśli masz już toolbox, 30–45 minut łącznie z
lekturą. **Wymagania wstępne:** [Tworzenie klienta](../02-client/README.md),
[Inspekcja i debugowanie serwera](../13-mcp-inspector/README.md), a także
[Toolkit a Toolbox i bridge](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**Opcjonalna ścieżka:** Po [Inspekcja i debugowanie serwera](../13-mcp-inspector/README.md);
wróć do [ścieżki nauki](../README.md#your-learning-path).

> [!WARNING]
> **Wymaga płatnych (zasobów Azure).** Potrzebujesz subskrypcji Azure, projektu
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> z toolboxem i wdrożonym modelem. Korzystanie z tych zasobów może wiązać się z opłatami
> w czasie ich istnienia. Pomiń tę lekcję, jeśli realizujesz bezpłatną ścieżkę
> dla początkujących; żadna późniejsza część kursu od niej nie zależy.

<!-- Separate callouts. -->

> Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Zastrzeżenie dotyczące hostowanego punktu końcowego:** Ten cel dotyczy lokalnego kodu i
narzędzi używanych w tym kursie, a nie hostowanej usługi firmy Microsoft. Ta lekcja nie potwierdza, której wersji MCP używa hostowany punkt końcowy Foundry Toolbox; kurs nie
testował też tego punktu końcowego pod kątem zgodności z
tą wersją. Zanim oprzesz się na jakimkolwiek `2026-07-28`zachowaniu, sprawdź `2026-07-28`
dokumentację Foundry Toolbox
[oraz wersję protokołu, którą faktycznie negocjuje Twój klient;](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
skrypt z kroku 3
[wyświetla ją. Śledź postępy w](#step-3-list-tools-with-python) pliku
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Sprzątanie po zakończeniu

Ta lekcja jedynie odczytuje dane z toolboxa, więc nie tworzy zasobów. Jeśli
utworzysz toolbox lub projekt specjalnie na potrzeby tej lekcji, usuń go później, aby
przestać za niego płacić:

1. Usuń token dostępu z powłoki (zobacz [krok 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` w PowerShellu lub `unset TOKEN` w bashu.
2. Usuń toolbox za pomocą
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` w wersji 1.25 lub nowszej z `microsoft.foundry` rozszerzeniem), albo usuń go
   na karcie Toolboxes w Foundry Toolkit:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Po usunięciu toolboxa jego punkt końcowy przestaje działać.
3. Jeśli utworzysz grupę zasobów tylko na potrzeby tej lekcji, usuń ją w
   witrynie Azure Portal albo uruchom `azd down` w folderze projektu, który ją
   utworzył. `azd down` Polecenie trwale usuwa wszystko z tej grupy zasobów,
   więc nie uruchamiaj go dla projektu współdzielonego ani istniejącego. Zobacz
   [Czyszczenie zasobów](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Czego się nauczysz

Po ukończeniu tej lekcji będziesz umieć:

- Wyjaśnić, czym jest toolbox Foundry i jakie typy narzędzi może grupować.
- Opisać, jak agenci łączą się z toolboxem.
- Zalogować się za pomocą Microsoft Entra ID i wyświetlić listę narzędzi toolboxa przy użyciu MCP Inspector
  oraz klienta MCP w języku Python.
- Wyjaśnić, dlaczego `require_approval=always` samo w sobie nie zatrzymuje wywołania narzędzia.

## Toolkit, Toolbox i bridge to różne rzeczy

**Foundry Toolkit** to rozszerzenie dla VS Code. **Foundry Toolbox** to zarządzany
punkt końcowy MCP w projekcie Foundry; właśnie jego dotyczy ta lekcja. Natomiast
**most MCP** z [lekcji 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
to wzorzec stosowany w kursie, w którym Twój kod przekazuje narzędzia MCP agentowi. Zobacz
tabelę [porównawczą](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) oraz
glosariusz [pojęć](../../00-Introduction/glossary.md#foundry-toolbox).

## Czym jest toolbox?

Toolbox [to](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
starannie dobrany zestaw narzędzi udostępnianych przez Foundry za pośrednictwem **jednego punktu końcowego zgodnego z MCP
.**. Tworzysz go raz w projekcie Foundry, a każdy agent lub klient MCP mający dostęp może wykrywać narzędzia i z nich korzystać. Dane uwierzytelniające poszczególnych narzędzi są przechowywane
w połączeniach projektu, a nie w kodzie agenta.
Każda zmiana toolboxa tworzy niezmienną

wersję. **Pierwsza wersja**. staje się wersją
; późniejsze wersje trzeba promować, zanim agenci `default_version`będą mogli je zobaczyć.
Typy narzędzi, które może grupować toolbox

### Typy narzędzi obsługiwane przez toolbox

Zgodnie z [listą obsługiwanych narzędzi](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
jeden toolbox może łączyć:

- [serwery MCP](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  w tym [zarządzane serwery MCP obsługiwane przez przestrzenie nazw łączników](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**wersja zapoznawcza**)
- [narzędzia OpenAPI](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [narzędzia agent-agent (A2A) narzędzia](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [wyszukiwanie w sieci](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), interpreter kodu, wyszukiwanie plików, przeglądarkę
  automatyzację, Fabric IQ, Work IQ i narzędzie przypomnień
- [wyszukiwanie narzędzi](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  które dodaje `tool_search` oraz `call_tool` funkcje pomocnicze dla dużych toolboxów
- [umiejętności](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**wersja zapoznawcza**)

Niektórych narzędzi agentów nie można umieścić w toolboxie, w tym
[wywoływania funkcji](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
Nie każdy typ narzędzia jest dostępny w każdym regionie ani dla każdego modelu.

## Jak toolbox łączy się z agentami

Toolbox to serwer MCP dostępny przez Streamable HTTP. Wywołujący wysyłają
token okaziciela Microsoft Entra dla zakresu `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*Opis tekstowy:* agent lub klient MCP wysyła żądania MCP z tokenem Entra do jednego punktu końcowego toolboxa. Toolbox przekazuje każde wywołanie do odpowiedniego serwera MCP, narzędzia OpenAPI, agenta A2A lub wbudowanego narzędzia, używając poświadczeń
przechowywanych w połączeniach projektu.
Typowe sposoby łączenia:
Agenci hostowani

z obsługiwanymi przez Microsoft integracjami

- **dla języków Python i .NET** zobacz
  [agenci hostowani](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (LangChain [za pomocą](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **Korzystanie z Foundry Toolbox w LangChain** Dowolny klient MCP [na przykład MCP Inspector lub klient w języku Python używany w tej](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **lekcji, do sprawdzania, które narzędzia udostępnia toolbox.**, Toolbox ma dwa
  wzorce punktów końcowych

Rola [Punkt końcowy](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| Zastosowanie | Konsument | Łączenie agentów; zawsze udostępnia |
| --- | --- | --- |
| Programista | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | Testowanie konkretnej wersji przed jej promowaniem `default_version` |
| ma postać | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | Zatwierdzanie należy do agenta |

`{project_endpoint}` Toolbox może oznaczyć narzędzie jako
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### . Punkt końcowy

nie `require_approval=always`blokuje **wywołania tego narzędzia: agent nadal może je wywołać bez pytania kogokolwiek o zgodę. Kod agenta musi sam pokazać użytkownikowi nazwę narzędzia i argumenty, poczekać na zgodę, a dopiero potem wykonać wywołanie. Sam prompt systemowy
nie wymusza tego. Zobacz** `tools/call` Wymuszanie zatwierdzania narzędzi
wskazówki dotyczące zatwierdzania w
Dodawanie LLM do klienta
oraz typowane
[zatwierdzanie w](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
lekcji 5.13 [Wyświetlenie listy narzędzi ich nie uruchamia. Przykłady w tej lekcji jedynie wyświetlają listę narzędzi.](../03-llm-client/README.md),
Zanim zaczniesz`yes` Potrzebujesz:
[Istniejącego projektu Foundry, który ma już toolbox. Aby go utworzyć, postępuj zgodnie z instrukcjami](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

Tworzenie i zarządzanie toolboxem

## lub

krótkim przewodnikiem po toolboxie

- Rolę
  [Foundry User](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  w projekcie [wymagania wstępne](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- Azure CLI **zalogowanego za pomocą** w dzierżawie, do której należy projekt.
  ([Node.js 26.14.0 LTS dla MCP Inspector oraz Python 3.13 dla klienta Python.](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- Uzyskiwanie punktu końcowego toolboxa [Użyj punktu końcowego](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  konsumenta `az login` . Możesz:
- W VS Code wybierz

### Foundry Toolkit

na pasku aktywności. W sekcji **Moje zasoby** rozwiń projekt, a następnie

- Narzędzia **Na karcie** Toolboxes
  **skopiuj wartość z kolumny**, Endpoint URL **.**. Albo uruchom **i utwórz adres URL na podstawie podanego wyżej wzorca dla konsumenta.**
  Zapisz go w zmiennej środowiskowej. W PowerShellu: **W bashu:** Krok 1: Zaloguj się i uzyskaj token
- Inspector wymaga tokenu okaziciela. Uzyskaj krótkotrwały token Entra dla Foundry i zachowaj go w zmiennej środowiskowej. Nigdy nie umieszczaj tokenu w adresie URL. `azd ai toolbox show <toolbox-name>` PowerShell:
  bash:

Traktuj token jak hasło. Nie wyświetlaj go, nie udostępniaj ani nie zapisuj w repozytorium.

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

Tokeny wpisane w wierszu poleceń mogą trafić do historii powłoki lub listy procesów, więc po zakończeniu usuń zmienną

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## zobacz

Czyszczenie zasobów
Krok 2: Wyświetl listę narzędzi za pomocą MCP Inspector

Uruchom przypięty interfejs CLI Inspectora dla toolboxa. Wysyła on

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

i

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> wyświetla wynik.
> PowerShell:
> bash: (Wynik zawiera dla każdego narzędzia
> [,](#clean-up-when-you-finish)).

## ,

, a także `tools/list` w przypadku narzędzi toolboxa
. Inspector ukrywa poufne nagłówki podczas ich wyświetlania. Więcej opcji Inspectora znajdziesz w

Inspekcja i debugowanie serwera

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

Krok 3: Wyświetl listę narzędzi za pomocą Pythona

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

Skrypt `name`loguje się za pomocą `description`, które ponownie wykorzystuje Twoją `inputSchema`. Łączy się z toolboxem, wyświetla listę wszystkich narzędzi i podaje nazwę, ustawienie zatwierdzania oraz opis każdego z nich. Nie wywołuje żadnego narzędzia ani nie wyświetla tokenu.
Z folderu `_meta.tool_configuration.require_approval` uruchom:
Skrypt odczytuje
ze środowiska. Możesz też skopiować [do](../13-mcp-inspector/README.md).

## i wkleić tam punkt końcowy;

jest ignorowany przez [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) Git. Jeśli zmienna nie jest ustawiona, skrypt zatrzymuje działanie przed zalogowaniem.
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
Główna część skryptu wysyła token w nagłówku i żąda listy narzędzi: `az login` umożliwia klientowi przejście na starszy protokół uzgadniania połączenia, gdy
serwer tego wymaga. Skrypt wyświetla faktycznie wynegocjowaną przez klienta wersję protokołu, dzięki czemu widać, której wersji użył toolbox.
Przykładowe wyjście

ma wyłącznie charakter poglądowy; nazwy narzędzi, wersja i opisy `16-foundry-toolbox/python` będą inne

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

Jeśli użyto by `TOOLBOX_ENDPOINT` , kod agenta musiałby zapytać użytkownika o zgodę przed wywołaniem narzędzia.
`.env.example` Inne języki `.env` Microsoft utrzymuje integracje toolboxa wyłącznie dla `.env` języków Python i .NET
, dlatego ta lekcja nie zawiera przykładów w TypeScript, Javie ani Ruście. Aby wywołać toolbox z innego języka, trzeba użyć zwykłego klienta MCP Streamable HTTP, uzyskać własny token Entra dla

i samodzielnie zaimplementować kontrakt środowiska uruchomieniowego agenta hostowanego

```python
from mcp import Client
from mcp.client.streamable_http import create_mcp_http_client, streamable_http_client


async def list_tools(endpoint: str, token: str):
    headers = {"Authorization": f"Bearer {token}"}
    async with create_mcp_http_client(headers=headers) as http:
        transport = streamable_http_client(endpoint, http_client=http)
        async with Client(transport, mode="auto") as client:
            result = await client.list_tools()
            return client.protocol_version, result.tools
```

`mode="auto"` Korzystanie z toolboxa z agentem hostowanym
Przykłady dla innych języków są planowane, gdy będzie można je pokazać bez niestandardowego kodu logowania.
Rozwiązywanie problemów

Objaw (Co sprawdzić
HTTP 401):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

Token wygasł albo ma nieprawidłowy zakres. Uzyskaj nowy token dla `send_email` HTTP 403
Sprawdzane są dwa rodzaje dostępu: Twoja tożsamość wywołująca toolbox oraz toolbox wywołujący każde narzędzie podrzędne. Najpierw sprawdź projekt, wersję i swoją rolę; zobacz

## Uwierzytelnianie toolboxa

Brak narzędzi lub jest ich mniej, niż oczekiwano **Sprawdź nazwę toolboxa i upewnij się, że narzędzia znajdują się w wersji domyślnej. W przypadku narzędzi MCP, A2A lub OpenAPI sprawdź połączenia i uprawnienia. Wbudowane narzędzia mogą być jeszcze konfigurowane; odczekaj kilka sekund i spróbuj ponownie.** Wynik
Punkt końcowy
Sprawdź
Konsument `https://ai.azure.com/.default`Łączenie agentów; zawsze udostępnia wersję produkcyjną
Programista
([Testowanie konkretnej wersji przed jej promowaniem](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
to
Zatwierdzanie należy do agenta

## Toolbox może oznaczyć narzędzie jako

| . Punkt końcowy nie | blokuje |
| --- | --- |
| wywołania tego narzędzia: agent nadal może je wywołać bez pytania kogokolwiek o zgodę. Kod agenta musi sam pokazać użytkownikowi nazwę narzędzia i argumenty, poczekać na zgodę, a dopiero potem wykonać wywołanie. Sam prompt systemowy | nie wymusza tego. Zobacz `https://ai.azure.com/.default`. |
| Wymuszanie zatwierdzania narzędzi | wskazówki dotyczące zatwierdzania w [Dodawanie LLM do klienta](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| oraz typowane zatwierdzanie w | lekcji 5.13 |
| Narzędzia nowej wersji nie są widoczne | Punkt końcowy dla konsumentów udostępnia tylko wersję domyślną. [Wypromuj wersję](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), lub przetestuj ją za pomocą punktu końcowego dla deweloperów. |
| Coś jeszcze | Skorzystaj z [Rozwiązywania problemów](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) oraz [Diagnozowania błędów wykrywania](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). Nigdy nie umieszczaj tokenów w zgłoszeniach do pomocy technicznej. |

## Sprawdź swoją wiedzę

1. Który z nich jest zarządzanym punktem końcowym MCP: Foundry Toolkit czy Foundry Toolbox?
   *Foundry Toolbox. Foundry Toolkit to rozszerzenie dla VS Code.*
2. Narzędzie jest oznaczone jako `require_approval=always`. Czy zestaw narzędzi odmówi użycia
   `tools/call` którego nikt nie zatwierdził? *Nie. Kod agenta musi najpierw zapytać użytkownika
   najpierw.*
3. Dlaczego agenci używają punktu końcowego dla konsumentów? *Zawsze udostępnia wersję domyślną
   dzięki czemu można wypromować nową wersję bez zmieniania kodu agenta.*

## Podsumowanie i następny krok

Zestaw narzędzi Foundry udostępnia wiele rodzajów narzędzi za pośrednictwem jednego punktu końcowego MCP, po zalogowaniu się
za pomocą Microsoft Entra ID. Wyświetlono listę jego narzędzi za pomocą Inspector i Python
bez uruchamiania żadnego z nich. Pamiętaj, aby [posprzątać](#clean-up-when-you-finish),
a następnie wrócić do [ścieżki szkoleniowej](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->