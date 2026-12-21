# Studium przypadku: Udostępnianie interfejsu API REST w API Management jako serwera MCP

Ta lekcja dotyczy [specyfikacji MCP z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Poziom:** Średnio zaawansowany. **Czas:** 20–40 minut, bez konfiguracji konta i
aprovisionowania zasobów w chmurze. Najpierw zapoznaj się z [dokumentacją przypadku](./docs-mcp/README.md)
i przejrzyj [zagadnienia bezpieczeństwa](../02-Security/README.md) Ćwiczenie bezpłatne
poniżej wymaga jedynie przykładowego scenariusza; opcjonalny przewodnik po portalu
wymaga subskrypcji platformy Azure, wystąpienia usługi API Management, zaimportowanego interfejsu API
REST, VS Code i dostępu do Copilota. Zasoby platformy Azure mogą generować opłaty.

Punkt końcowy API to adres operacji. Brama znajduje się przed
interfejsem API i stosuje skonfigurowane reguły do żądań. Token internetowy JSON (JWT) może zawierać
oświadczenia używane do autoryzacji; limit szybkości ogranicza liczbę żądań w danym przedziale czasu.

## Cele edukacyjne

- Wyjaśnij, jak operacja API staje się narzędziem MCP za pośrednictwem bramy.
- Wybierz operację tylko do odczytu i określ jej wymagania dotyczące dostępu oraz limitu szybkości.

Azure API Management umieszcza bramę przed interfejsami API. W zależności od
konfiguracji może sprawdzać poświadczenia, ograniczać częstotliwość żądań i kierować
żądania do punktów końcowych zaplecza. Oferuje także
[funkcje bramy AI](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## Dlaczego MCP i Azure API Management?

Narzędzie MCP może korzystać z istniejącej operacji API. API Management udostępnia wybrane
operacje za pośrednictwem serwera MCP, stosując skonfigurowane zasady bramy.

## Omówienie

W tym przypadku pokazano, jak udostępnić wybrane operacje API jako narzędzia MCP.

Opcjonalny proces w portalu przebiega zgodnie z
[instrukcjami dotyczącymi API Management](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
Obsługę docelowej wersji przez wdrożenie należy przetestować osobno.
Aby sprawdzić obsługę MCP 2026-07-28 przez punkt końcowy Streamable HTTP,
użyj nowoczesnego klienta SDK z rygorystycznymi wymaganiami
do przesyłania `server/discover`inspekcji `supportedVersions`i testowania
`tools/list` oraz tylko do odczytu `tools/call`.
[Klient opisany w dokumentacji](./docs-mcp/solution/python/README.md) pokazuje granicę
odkrywania; wdrożenie APIM wymaga również własnej konfiguracji uwierzytelniania.

## Najważniejsze funkcje

- Wybierz, które operacje mają być udostępniane jako narzędzia.
- Skonfiguruj zasady, takie jak limit szybkości, dla tych operacji.

## Ćwiczenie bez wdrażania

Wyobraź sobie API z operacjami `GET /orders/{id}` i `DELETE /orders/{id}`. Wybierz operację
tylko do odczytu `GET` jako pierwsze narzędzie. Zapisz wymagany identyfikator zamówienia,
wymagane uprawnienia wywołującego oraz oczekiwane działanie w przypadku
braku zamówienia. Limit szybkości chroni wydajność, ale nie autoryzuje dostępu; nie
udostępniaj operacji usuwania bez wyraźnej potrzeby biznesowej i zgody.

## Opcjonalnie: Importowanie interfejsu API

Jeśli wystąpienie usługi API Management nie zawiera interfejsu API, skorzystaj z instrukcji
[Importowanie i publikowanie interfejsu API zaplecza](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## Opcjonalnie: Udostępnianie interfejsu API jako serwera MCP

Aby udostępnić punkty końcowe API, wykonaj następujące kroki:

1. Przejdź do portalu Azure pod następującym adresem <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
Przejdź do wystąpienia usługi API Management.

1. W menu po lewej stronie wybierz pozycję APIs > MCP Servers > + Create new MCP Server.

1. W obszarze API wybierz interfejs API REST, który chcesz udostępnić jako serwer MCP.

1. Wybierz co najmniej jedną operację API do udostępnienia jako narzędzia. Możesz wybrać wszystkie operacje albo tylko określone.

    ![Wybierz metody do udostępnienia](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. Wybierz **Create**.

1. Przejdź do opcji menu **APIs** i **MCP Servers**, powinna być widoczna następująca pozycja:

    ![Serwer MCP widoczny w głównym panelu](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    Serwer MCP został utworzony, a operacje API udostępniono jako narzędzia. Serwer MCP znajduje się w panelu MCP Servers. Kolumna URL zawiera punkt końcowy serwera MCP, którego można użyć do testowania lub w aplikacji klienckiej.

## Opcjonalnie: Konfigurowanie zasad

Zasady to reguły XML stosowane do żądań. Poniższy przykład ogranicza liczbę wywołań
na podstawie adresu IP klienta. Limit szybkości nie zastępuje uwierzytelniania ani autoryzacji.

Oto jak skonfigurować limit szybkości dla serwera MCP:

1. W portalu, w obszarze APIs, wybierz **MCP Servers**.

1. Wybierz utworzony serwer MCP.

1. W menu po lewej stronie, w obszarze MCP, wybierz **Policies**.

1. W edytorze zasad dodaj lub zmodyfikuj zasady, które mają być stosowane do narzędzi serwera MCP. Zasady są definiowane w formacie XML. Możesz na przykład dodać zasadę ograniczającą liczbę wywołań narzędzi serwera MCP (w tym przykładzie: 5 wywołań na 30 sekund z jednego adresu IP klienta). Poniżej znajduje się kod XML, który ustawi taki limit szybkości:

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    Poniżej znajduje się obraz edytora zasad:

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## Wypróbuj

Sprawdźmy, czy nasz serwer MCP działa zgodnie z oczekiwaniami.

> [!NOTE]
> Azure API Management udostępnia obecnie ten serwer za pośrednictwem punktu końcowego
> HTTP `/mcp` . Starszy transport HTTP+SSE `/sse` jest przestarzały i
> powinien być używany tylko ze starszymi klientami.

Aplikacją hosta jest VS Code z GitHub Copilot; tworzy ona klienta MCP
dla każdego skonfigurowanego serwera. Aby skonfigurować serwer natywnie, użyj polecenia **MCP: Add Server** i zapisz
serwer w lokalizacji **Copilot Global** lub, jeśli taka opcja jest dostępna, w katalogu głównym obszaru roboczego `.mcp.json`.
Te natywne lokalizacje używają schematu `mcpServers` :

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp"
    }
  }
}
```

Nie używaj `.vscode/mcp.json` przy konfigurowaniu nowego Copilota. Ten plik zarządzany przez edytor
korzysta ze `servers` schematu przestarzałego lokalnego mechanizmu. Zobacz
[przewodnik konfiguracji MCP w VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
— zawiera aktualne lokalizacje i informacje o zgodności.

Jeśli produkt APIM wymaga klucza subskrypcji, skonfiguruj
**Ocp-Apim-Subscription-Key**. . Ten mechanizm dostępu specyficzny dla APIM nie jest
tokenem okaziciela OAuth. Podaj klucz bez `Bearer` prefiksu i nie zapisuj go
we współdzielonym pliku konfiguracyjnym. W konfiguracji natywnej można odwołać się do
zmiennej środowiskowej:

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp",
      "headers": {
        "Ocp-Apim-Subscription-Key": "${APIM_KEY}"
      }
    }
  }
}
```

Ustaw `APIM_KEY` w środowisku dostępnym dla hosta Copilot. W przypadku
wdrożenia MCP chronionego przez OAuth skorzystaj z
[wytycznych APIM dotyczących zabezpieczeń MCP](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
oraz [aktualnej specyfikacji autoryzacji MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
; klucz subskrypcji nie zastępuje autoryzacji użytkownika.

Zrzuty ekranu APIM pod podanymi odnośnikami pokazują wcześniejszą konfigurację zarządzaną przez edytor i mogą nie
odpowiadać obecnemu interfejsowi Copilot. Kroki dotyczące interfejsu VS Code i zdalnego punktu końcowego nie zostały
przetestowane w tej lekcji.

### Używanie trybu Agent

Po dodaniu serwera w natywnej lokalizacji Copilot otwórz tryb Agent
i sprawdź, czy narzędzia są na liście. Obecny interfejs może różnić się od
interfejsu na podlinkowanych zrzutach ekranu, które pokazują wcześniejszy proces konfiguracji.

Powinna być widoczna ikona Narzędzia, jak poniżej, z listą narzędzi udostępnionych przez serwer:

![Narzędzia z serwera](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. Kliknij ikonę narzędzi, aby wyświetlić ich listę, jak poniżej:

    ![Narzędzia](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. Wpisz polecenie na czacie, aby wywołać narzędzie. Jeśli na przykład wybrano narzędzie pobierające informacje o zamówieniu, możesz zapytać agenta o zamówienie. Przykładowe polecenie:

    ```text
    get information from order 2
    ```

    Pojawi się ikona narzędzi z prośbą o zgodę na wywołanie narzędzia. Wybierz ją, aby kontynuować jego uruchamianie. Powinien pojawić się wynik podobny do poniższego:

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## Sprawdzanie i rozwiązywanie problemów

W przypadku narzędzia do odczytu zamówień oczekuj odpowiedzi dotyczącej zamówienia, do którego odczytu wywołujący jest
upoważniony, albo jawnego błędu, jeśli zamówienie nie istnieje. Dokładna odpowiedź
zależy od zaplecza; nie ma gwarancji, że przykładowy identyfikator zamówienia będzie istnieć.
Jeśli serwer nie jest widoczny w VS Code, sprawdź adres URL i konfigurację zgodnie z
[przewodnikiem konfiguracji MCP w VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
. W przypadku odrzuconego żądania sprawdź subskrypcję APIM i zasady autoryzacji;
nigdy nie wklejaj kluczy do plików śledzonych przez kontrolę wersji. Jeśli wykrywanie nie działa, sprawdź
obsługiwaną wersję protokołu wdrożonej bramy, zamiast zakładać, że punkt końcowy HTTP
jest aktualny.

## Podsumowanie

Brama udostępnia wybrane operacje API jako narzędzia i stosuje skonfigurowane
zasady. Wybór operacji, autoryzacja i ograniczanie szybkości to odrębne decyzje.
Gdy zasoby utworzone na potrzeby tego ćwiczenia nie będą już potrzebne, usuń je zgodnie z
zasadami organizacji dotyczącymi czyszczenia i przechowywania zasobów.


## Materiały referencyjne

Więcej informacji można znaleźć tutaj:

- [Samouczek dotyczący Azure API Management i MCP](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Przykład w języku Python: zabezpieczanie zdalnych serwerów MCP za pomocą Azure API Management (eksperymentalny)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [Laboratorium autoryzacji klienta MCP](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [Importowanie interfejsów API i zarządzanie nimi za pomocą rozszerzenia Azure API Management dla VS Code](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [Rejestrowanie i wykrywanie zdalnych serwerów MCP w Azure API Center](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [Brama AI](https://github.com/Azure-Samples/AI-Gateway) Świetne repozytorium prezentujące wiele funkcji AI dostępnych w Azure API Management
- [Warsztaty dotyczące bramy AI](https://azure-samples.github.io/AI-Gateway/)  Zawierają warsztaty z użyciem portalu Azure — to świetny sposób na rozpoczęcie oceny funkcji AI.

## Co dalej

- Poprzedni opcjonalny przypadek: [Azure DevOps i YouTube](./UpdateADOItemsFromYT.md)
- Następny opcjonalny przypadek: [Publikowanie w mediach społecznościowych](./publora-social-publishing.md)
- Powrót do: [Przegląd studiów przypadku](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->