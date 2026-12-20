# Klient kalkulačky MCP v Jave

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Používa oficiálne Java SDK MCP 2.2.0, spravované prostredníctvom Spring AI 2.1.0,
na Spring Boot 4.1.2.

## Čo sa naučíte

- Objaviť server a zobraziť zoznam jeho nástrojov.
- Zavolať každý nástroj kalkulačky pomocou typovaných tvorcov požiadaviek SDK.
- Odosielať nezávislé požiadavky HTTP bez relácie alebo úvodného nadviazania spojenia.

## Predpoklady

- Java 25 LTS, napríklad Temurin 25.0.5.1+2.
- Maven 3.9.16 alebo priložený Maven wrapper.
- Server kalkulačky z [kapitoly 1](../../../01-first-server/solution/java/README.md)
  spustený na adrese `http://127.0.0.1:8080/mcp` s `spring.ai.mcp.server.protocol=MODERN`.
- Pozrite si [prvú lekciu o klientovi](../../README.md).

## Zostavenie a testovanie

V tomto adresári:

```powershell
.\mvnw.cmd clean verify
```

V systéme macOS alebo Linux použite `./mvnw clean verify`.

## Spustenie

Server kalkulačky nechajte spustený v inom termináli:

```powershell
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

Klient vypíše zistené informácie, zoznam nástrojov a výsledky sčítania,
odčítania, násobenia, delenia, umocňovania, odmocňovania a výpočtu zvyšku po delení,
absolútnej hodnoty a pomocníka. Napríklad sčítanie vráti `5.00 + 3.00 = 8.00`.
Oddeľovač desatinných miest závisí od miestneho nastavenia.

## Ako fungujú požiadavky

`SDKClient.java` používa moderné balíky oficiálneho SDK:

```java
var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
```

Vytvorte synchrónneho klienta a objavte server:

```java
var client = McpClient.sync(this.transport).build();
System.out.println("Server = " + client.discover());
```

Zavolajte nástroj:

```java
CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
```

SDK dodáva metadáta verzie a možností pre každú požiadavku, ako aj
`MCP-Protocol-Version`, `Mcp-Method` a `Mcp-Name` hlavičky HTTP.
Server vracia výsledky s `resultType: "complete"` a metadátami vyrovnávacej pamäte
pre zisťovanie a zoznamy.

## Riešenie problémov

Ak sa spojenie odmietne, najprv spustite server z kapitoly 1. Ak zisťovanie
zlyhá, skontrolujte, či používa Spring AI 2.1.0 a `MODERN`, nie zastaraný prenos založený na reláciách
Tento klient nespúšťa vstavaný server.

## Overte si porozumenie

Prečo treba spúšťať server kalkulačky samostatne? Tento klient sa pripája k jeho
koncovému bodu Streamable HTTP namiesto spustenia serverového procesu.

## Zhrnutie

Klient objaví spustený server HTTP a zavolá jeho nástroje kalkulačky.

## Čo ďalej

Pokračujte lekciou o [klientovi LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->