# Klient kalkulačky MCP v jazyce Java

Tato lekce cílí na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Používá oficiální MCP Java SDK 2.2.0, spravované prostřednictvím Spring AI 2.1.0,
na Spring Boot 4.1.2.

## Co se naučíte

- Objevit server a vypsat jeho nástroje.
- Volat jednotlivé nástroje kalkulačky pomocí typovaných nástrojů pro sestavení požadavků SDK.
- Odesílat nezávislé požadavky HTTP bez relace nebo úvodního navázání spojení.

## Požadavky

- Java 25 LTS, například Temurin 25.0.5.1+2.
- Maven 3.9.16 nebo přiložený Maven wrapper.
- Spuštěný [kalkulační server z kapitoly 1](../../../01-first-server/solution/java/README.md)
  běžící na `http://127.0.0.1:8080/mcp` s `spring.ai.mcp.server.protocol=MODERN`.
- Projděte si [lekci o prvním klientovi](../../README.md).

## Sestavení a testování

Z tohoto adresáře:

```powershell
.\mvnw.cmd clean verify
```

V systému macOS nebo Linux použijte `./mvnw clean verify`.

## Spusťte

Nechte kalkulační server spuštěný v jiném terminálu:

```powershell
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

Klient vypíše informace o serveru, seznam nástrojů a výsledky sčítání,
odčítání, násobení, dělení, mocniny, druhé odmocniny a zbytku po dělení,
absolutní hodnoty a nápovědy. Například sčítání vrátí `5.00 + 3.00 = 8.00`.
Oddělovač desetinných míst závisí na místním nastavení.

## Jak fungují požadavky

`SDKClient.java` používá moderní balíčky oficiálního SDK:

```java
var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
```

Vytvořte synchronního klienta a zjistěte informace o serveru:

```java
var client = McpClient.sync(this.transport).build();
System.out.println("Server = " + client.discover());
```

Zavolejte nástroj:

```java
CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
```

SDK dodává metadata o verzi a schopnostech pro každý požadavek a také
`MCP-Protocol-Version`, `Mcp-Method` a `Mcp-Name` hlavičky HTTP.
Server vrací výsledky s `resultType: "complete"` a metadaty mezipaměti
pro zjišťování a výpisy.

## Řešení problémů

Pokud je spojení odmítnuto, nejprve spusťte server z kapitoly 1. Pokud se nepodaří zjistit informace o serveru,
ověřte, že používá Spring AI 2.1.0 a `MODERN`, nikoli starší transport založený na relacích
Tento klient nespouští vložený server.

## Ověřte si porozumění

Proč spouštět kalkulační server samostatně? Tento klient se připojuje k jeho
koncovému bodu Streamable HTTP namísto spuštění serverového procesu.

## Shrnutí

Klient zjistí informace o běžícím serveru HTTP a volá jeho nástroje kalkulačky.

## Co dál

Pokračujte [lekcí o klientovi LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->