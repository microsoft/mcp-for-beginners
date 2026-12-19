# Základní služba MCP kalkulačky

> [!NOTE]
> Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Používá Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK 2.2.0 a Java 25 LTS.
> Transport `MODERN` obsluhuje nezávislé požadavky POST na `/mcp`.

Tato služba poskytuje základní operace kalkulačky prostřednictvím protokolu Model Context Protocol (MCP) s využitím Spring Bootu a přenosu WebFlux Streamable HTTP. Je navržena jako jednoduchý příklad pro začátečníky, kteří se učí implementovat MCP.

## Co se naučíte

Vytvořte lokální HTTP server a vyhledejte nebo volejte jeho kalkulační nástroje.

Pro více informací viz referenční dokumentaci [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html).


## Použijte službu

Služba zpřístupňuje prostřednictvím protokolu MCP následující nástroje:

- `add(a, b)`: Sečíst dvě čísla
- `subtract(a, b)`: Odečíst druhé číslo od prvního
- `multiply(a, b)`: Vynásobit dvě čísla
- `divide(a, b)`: Vydělit první číslo druhým (s kontrolou nulového dělitele)
- `power(base, exponent)`: Umocnit číslo
- `squareRoot(number)`: Vypočítat druhou odmocninu (s kontrolou záporného čísla)
- `modulus(a, b)`: Vypočítat zbytek po dělení
- `absolute(number)`: Vypočítat absolutní hodnotu
- `help()`: Zobrazit dostupné operace kalkulačky

## Předpoklady

- Java 25 LTS (JDK), například [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2). Přiložený Maven wrapper stáhne Maven 3.9.16.
- [Node.js 26.14.0 LTS](https://nodejs.org/) pro `npx`, abyste otestovali server
  pomocí MCP Inspectoru.

Spusťte následující příkazy z tohoto adresáře.

## Závislosti

Projekt vyžaduje následující klíčové závislosti:

```xml
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>2.1.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>
```

Transport se vybírá v `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

Server se váže na `127.0.0.1`. Jeho validátor hlaviček SDK povoluje pouze hodnoty
Host a Origin pro loopback. Nevyžaduje relaci ani inicializační
handshake: každý požadavek obsahuje svou verzi a možnosti.
Tento místní příklad neověřuje volající; nezpřístupňujte jej veřejně.

## Sestavení projektu

Sestavte projekt pomocí wrapperu Maven:

```bash
./mvnw clean verify
```

V systému Windows použijte `.\mvnw.cmd clean verify`. Testy spustí na náhodném místním portu,
použijí oficiálního klienta SDK k nalezení a zavolání všech devíti nástrojů a ověří
typy výsledků na úrovni přenosové vrstvy, zásady mezipaměti, nesoulad verzí a odmítnutí hlavičky Origin.

## Spustit server

### Použijte Javu

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

Server naslouchá na `127.0.0.1:8080`. Nechte jej běžet, zatímco ho testujete,
protože se k němu Inspector připojuje přes HTTP. Ověřte to pomocí
`curl http://127.0.0.1:8080/health`; odpověď obsahuje `"status":"UP"`.

### Použijte MCP Inspector

MCP Inspector je užitečný nástroj pro interakci se službami MCP. Pro použití s touto kalkulační službou:

1. **Nainstalujte a spusťte MCP Inspector** v novém okně terminálu:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Otevřete webové rozhraní** kliknutím na URL zobrazenou aplikací (obvykle http://localhost:6274)

3. **Nakonfigurujte připojení**:
   - Nastavte typ přenosu na „Streamable HTTP“
   - Nastavte URL na koncový bod MCP spuštěného serveru:
     `http://127.0.0.1:8080/mcp`
   - Klikněte na „Connect“

4. **Použijte nástroje**:
   - Kliknutím na „List Tools“ zobrazíte dostupné operace kalkulačky
   - Vyberte nástroj a kliknutím na „Run Tool“ spusťte operaci

Tento historický obrázek Inspectoru 0.10.2 ilustruje volání nástroje. Zobrazuje
zastaralý přenos HTTP+SSE, nikoli aktuální nastavení připojení uvedené výše.

![Dřívější Inspector zobrazující vstupy dělení a úspěšný výsledek 0,50.](../../../../../../translated_images/cs/tool.40e180a7b0d0fe20.webp)

### Použijte MCP Inspector v režimu CLI

Se spuštěným serverem jej můžete také otestovat z příkazového řádku:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

Výsledný `add` text je `5.00 + 3.00 = 8.00`. Ostatní pole ve
výstupu Inspectoru se mohou lišit.

Předejte `--protocol-era modern` explicitně: cíle Inspectoru vytvořené ad hoc jinak
standardně používají starší verzi protokolu. Inspector normalizuje svůj výstup CLI;
nezpracovaná odpověď serveru obsahuje také `resultType: "complete"`, což pokrývají
automatizované testy na úrovni protokolu.

## Řešení problémů

Pokud se klient nemůže připojit, zkontrolujte, zda server běží na portu 8080.
Pokud připnutý balíček Inspector není ve vašem registru npm, použijte
[pokyny k sestavení ze zdrojových kódů](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
jako alternativu pouze s CLI.

## Ověřte si své porozumění

Proč ponechat Java server spuštěný při používání Inspectoru? Inspector se připojuje k
existujícímu HTTP endpointu serveru, místo aby server spouštěl.

## Shrnutí

Lokální server zpřístupňuje nástroje kalkulačky prostřednictvím Streamable HTTP.

## Co dál

Pokračujte s [svým prvním klientem](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->