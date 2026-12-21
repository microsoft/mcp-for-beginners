# Pierwsze kroki

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Zbuduj swój pierwszy serwer MCP](../../../translated_images/pl/04.0ea920069efd979a.webp)](https://youtu.be/sNDZO9N4m9Y)

_(Kliknij obraz powyżej, aby obejrzeć film z tej lekcji)_

## Twoja ścieżka nauki

Najpierw ukończ [Podstawowe pojęcia](../01-CoreConcepts/README.md). Następnie przejdź przez te
lekcje po kolei. A **serwer** udostępnia narzędzia lub dane; **klient** łączy się z nim
. Duży model językowy (LLM) jest opcjonalny w dwóch pierwszych lekcjach.
Stdio oznacza standardowe wejście i wyjście: strumienie, których host używa do wymiany
wiadomości z lokalnym procesem serwera.

1. [Zbuduj swój pierwszy serwer](01-first-server/README.md).
2. [Utwórz klienta](02-client/README.md).
3. [Dodaj LLM do swojego klienta](03-llm-client/README.md).
4. [Użyj serwera w Visual Studio Code](04-vscode/README.md).
5. [Użyj lokalnego transportu stdio](05-stdio-server/README.md).
6. [Użyj Streamable HTTP](06-http-streaming/README.md).
7. [Sprawdź i debuguj serwer](13-mcp-inspector/README.md).

Następnie poznaj [zabezpieczenia MCP](../02-Security/README.md), a potem
[prostą autentykację](11-simple-auth/README.md),
[OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md)oraz
[zabezpieczenia Microsoft Entra](../05-AdvancedTopics/mcp-security-entra/README.md).
Wróć tutaj, aby zająć się [testowaniem](08-testing/README.md) i
[wdrażaniem](09-deployment/README.md), a następnie przejdź do
[praktycznej implementacji](../04-PracticalImplementation/README.md).

### Ścieżki opcjonalne

Poznaj [Microsoft Foundry Toolkit](07-aitk/README.md) lub
[inne hosty MCP](12-mcp-hosts/README.md) po uruchomieniu lokalnego serwera.
Po ukończeniu podstawowej ścieżki wypróbuj [zaawansowane użycie serwera](10-advanced/README.md),
[bezstanowe żądania i jawne uchwyty](17-stateless-core/README.md),
[wielokrotne rundy interakcji z użytkownikiem](18-multi-round-trip/README.md) (w tym
tryb URL: zadawaj pytania w przeglądarce bez ujawniania danych uwierzytelniających),
[subskrypcje i zdarzenia zmian](19-subscriptions/README.md),
[przeprowadź migrację partnera z listopada i sprawdź, który protokół został użyty](20-migrate-legacy-peer/README.md)lub
[MCP Apps](15-mcp-apps/README.md). Te tematy wykraczają poza ścieżkę dla początkujących.

Samodzielne demonstracje Sampling zostały usunięte. Zobacz
[dokąd przeniesiono lekcję 3.14](14-sampling/README.md): poproś użytkownika o dane w lekcji 3.18 albo wywołaj
model bezpośrednio w lekcji 5.6.

**Opcjonalnie – wymagane środowisko chmurowe:** [Czym jest Foundry Toolbox?](16-foundry-toolbox/README.md)
zawiera listę narzędzi w zestawie narzędzi Microsoft Foundry. Wymaga zasobów platformy Azure (wymagających opłat)
i nie należy do bezpłatnej ścieżki dla początkujących.

Model Context Protocol (MCP) to otwarty protokół, który standaryzuje sposób, w jaki aplikacje dostarczają kontekst modelom LLM. Można myśleć o MCP jak o porcie USB-C dla aplikacji AI — zapewnia on standardowy sposób łączenia modeli AI z różnymi źródłami danych i narzędziami.

## Cele nauki

Po ukończeniu tej lekcji będziesz potrafić:

- Konfigurować środowiska programistyczne MCP w językach C#, Java, Python, TypeScript i JavaScript
- Tworzyć i wdrażać podstawowe serwery MCP z niestandardowymi funkcjami (zasobami, promptami i narzędziami)
- Tworzyć aplikacje hosta łączące się z serwerami MCP
- Testować i debugować implementacje MCP
- Rozumieć typowe problemy z konfiguracją i sposoby ich rozwiązywania
- Łączyć implementacje MCP z popularnymi usługami LLM

## Konfigurowanie środowiska MCP

Zanim rozpoczniesz pracę z MCP, ważne jest przygotowanie środowiska programistycznego i poznanie podstawowego przepływu pracy. W tej sekcji przeprowadzimy Cię przez początkowe kroki konfiguracji, aby zapewnić Ci sprawny start z MCP.

### Wymagania wstępne

Zanim rozpoczniesz programowanie z MCP, upewnij się, że masz:

- **Środowisko programistyczne**: Dla wybranego języka (C#, Java, Python, TypeScript lub JavaScript)
- **IDE/Edytor**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm lub dowolny nowoczesny edytor kodu
- **Menedżery pakietów**: NuGet, Maven/Gradle, pip lub npm/yarn
- **Klucze API**: Tylko w przypadku przykładów wywołujących zewnętrzną usługę AI; pierwszy
  lokalny serwer i klient nie wymagają klucza. Nie umieszczaj kluczy w systemie kontroli wersji.


### Oficjalne pakiety SDK

W kolejnych rozdziałach zobaczysz rozwiązania zbudowane przy użyciu języków Python, TypeScript,
Java i .NET. Oto oficjalne pakiety SDK.

Obsługa MCP przez pakiety SDK `2026-07-28` jest wdrażana niezależnie dla każdego języka.
Przed uruchomieniem przykładu sprawdź wersję pakietu i informacje o wydaniu SDK,
aby poznać obsługiwane wersje protokołu. Zobacz
[oficjalną listę pakietów SDK](https://modelcontextprotocol.io/docs/sdk):
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) — rozwijany we współpracy z Microsoft
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) — rozwijany we współpracy z Spring AI
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) — oficjalna implementacja TypeScript
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) — oficjalna implementacja Python (`MCPServer`, nazywany `FastMCP` przed SDK 2.x)
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) — oficjalna implementacja Kotlin
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) — rozwijany we współpracy z Loopwork AI
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) — oficjalna implementacja Rust
- [Go SDK](https://github.com/modelcontextprotocol/go-sdk) — oficjalna implementacja Go

## Sprawdź swoją wiedzę

1. Czym różni się klient MCP od serwera MCP?
2. Który transport uruchamia lokalny serwer jako podproces?
3. Czego należy się nauczyć, zanim udostępni się serwer innym użytkownikom?

Klient MCP łączy się z serwerem, który udostępnia funkcje, takie jak narzędzia.
Transport stdio korzysta z lokalnego podprocesu. Zanim
udostępnisz serwer innym osobom, zapoznaj się z etapem poświęconym bezpieczeństwu.

## Najważniejsze wnioski

- Konfiguracja środowiska programistycznego MCP jest prosta dzięki pakietom SDK dostosowanym do poszczególnych języków
- Tworzenie serwerów MCP obejmuje tworzenie i rejestrowanie narzędzi z przejrzystymi schematami
- Klienci MCP łączą się z serwerami i modelami, aby korzystać z rozszerzonych możliwości
- Testowanie i debugowanie są niezbędne do tworzenia niezawodnych implementacji MCP
- Opcje wdrażania obejmują zarówno lokalne środowisko programistyczne, jak i rozwiązania chmurowe

## Ćwiczenia praktyczne

Przygotowaliśmy zestaw przykładów uzupełniających ćwiczenia z wszystkich rozdziałów tej sekcji. Ponadto każdy rozdział zawiera własne ćwiczenia i zadania

- [Kalkulator w języku Java](./samples/java/calculator/README.md)
- [Kalkulator w .NET](./samples/csharp/README.md)
- [Kalkulator w JavaScript](./samples/javascript/README.md)
- [Kalkulator w TypeScript](./samples/typescript/README.md)
- [Kalkulator w Pythonie](./samples/python/README.md)

## Dodatkowe materiały

- [Tworzenie agentów przy użyciu Model Context Protocol na platformie Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Co dalej

Zacznij od pierwszej lekcji: [Tworzenie pierwszego serwera MCP](01-first-server/README.md)

Po Inspector przejdź przez etapy poświęcone bezpieczeństwu i testowaniu w
[swojej ścieżce nauki](#your-learning-path) zanim przejdziesz do modułu 4.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->