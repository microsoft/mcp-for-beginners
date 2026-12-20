# Klient kalkulatora MCP w Javie

Ta lekcja jest zgodna z [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Korzysta z oficjalnego SDK MCP dla Javy w wersji 2.2.0, zarządzanego przez Spring AI 2.1.0,
na Spring Boot 4.1.2.

## Czego się nauczysz

- Odkrywać serwer i wyświetlać listę jego narzędzi.
- Wywoływać każde narzędzie kalkulatora za pomocą typowanych konstruktorów żądań SDK.
- Wysyłać niezależne żądania HTTP bez sesji ani uzgadniania połączenia przy uruchamianiu.

## Wymagania wstępne

- Java 25 LTS, na przykład Temurin 25.0.5.1+2.
- Maven 3.9.16 lub dołączony wrapper Maven.
- Serwer [kalkulatora z rozdziału 1](../../../01-first-server/solution/java/README.md)
  działający pod adresem `http://127.0.0.1:8080/mcp` z użyciem `spring.ai.mcp.server.protocol=MODERN`.
- Zapoznaj się z [pierwszą lekcją o kliencie](../../README.md).

## Budowanie i testowanie

Z tego katalogu:

```powershell
.\mvnw.cmd clean verify
```

W systemie macOS lub Linux użyj `./mvnw clean verify`.

## Uruchom

Pozostaw serwer kalkulatora uruchomiony w innym terminalu:

```powershell
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

Klient wyświetla wyniki wyszukiwania, listę narzędzi oraz rezultaty dodawania,
odejmowania, mnożenia, dzielenia, potęgowania, pierwiastkowania i modulo,
wartości bezwzględnej oraz pomocy. Na przykład dodawanie zwraca `5.00 + 3.00 = 8.00`.
Separator dziesiętny zależy od ustawień regionalnych.

## Jak działają żądania

`SDKClient.java` korzysta z nowoczesnych pakietów oficjalnego SDK:

```java
var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
```

Utwórz klienta synchronicznego i odkryj serwer:

```java
var client = McpClient.sync(this.transport).build();
System.out.println("Server = " + client.discover());
```

Wywołaj narzędzie:

```java
CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
```

SDK dostarcza metadane wersji i możliwości dla każdego żądania, a także
`MCP-Protocol-Version`, `Mcp-Method` oraz `Mcp-Name` nagłówki HTTP.
Serwer zwraca wyniki wraz z `resultType: "complete"` i metadanymi pamięci podręcznej
dotyczącymi odkrywania i list.

## Rozwiązywanie problemów

Jeśli połączenie zostanie odrzucone, najpierw uruchom serwer z rozdziału 1. Jeśli odkrywanie
nie powiedzie się, upewnij się, że serwer korzysta ze Spring AI 2.1.0 i `MODERN`, a nie ze starszego transportu opartego na sesjach
. Ten klient nie uruchamia wbudowanego serwera.

## Sprawdź swoją wiedzę

Dlaczego serwer kalkulatora należy uruchomić osobno? Ten klient łączy się z jego
punktem końcowym Streamable HTTP zamiast uruchamiać proces serwera.

## Podsumowanie

Klient odkrywa działający serwer HTTP i wywołuje jego narzędzia kalkulatora.

## Co dalej

Przejdź do [lekcji o kliencie LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->