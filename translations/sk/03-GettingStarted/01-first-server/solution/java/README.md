# Základná služba kalkulačky MCP

> [!NOTE]
> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Používa Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK 2.2.0 a Java 25 LTS.
> Tento `MODERN` prenos obsluhuje nezávislé požiadavky POST na `/mcp`.

Táto služba poskytuje základné operácie kalkulačky prostredníctvom Model Context Protocol (MCP) pomocou Spring Bootu s prenosom WebFlux Streamable HTTP. Je navrhnutá ako jednoduchý príklad pre začiatočníkov, ktorí sa učia o implementáciách MCP.

## Čo sa naučíte

Vytvorte lokálny HTTP server a objavte alebo zavolajte jeho kalkulačné nástroje.

Pre viac informácií, pozrite si referenčnú dokumentáciu [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html).


## Použite službu

Služba sprístupňuje prostredníctvom protokolu MCP nasledujúce nástroje:

- `add(a, b)`: Sčítať dve čísla
- `subtract(a, b)`: Odčítať druhé číslo od prvého
- `multiply(a, b)`: Vynásobiť dve čísla
- `divide(a, b)`: Vydeliť prvé číslo druhým (s kontrolou delenia nulou)
- `power(base, exponent)`: Vypočítať mocninu čísla
- `squareRoot(number)`: Vypočítať druhú odmocninu (s kontrolou záporného čísla)
- `modulus(a, b)`: Vypočítať zvyšok po delení
- `absolute(number)`: Vypočítať absolútnu hodnotu
- `help()`: Zobraziť dostupné operácie kalkulačky

## Predpoklady

- Java 25 LTS (JDK), napríklad [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2). Priložený Maven wrapper stiahne Maven 3.9.16.
- [Node.js 26.14.0 LTS](https://nodejs.org/) pre `npx`, na otestovanie servera
  pomocou MCP Inspector.

Spustite nižšie uvedené príkazy z tohto adresára.

## Závislosti

Projekt vyžaduje nasledujúce kľúčové závislosti:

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

Prenos sa vyberá v `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

Server počúva na `127.0.0.1`. Jeho validátor hlavičiek SDK povoľuje iba loopbackové
hodnoty Host a Origin. Nevyžaduje reláciu ani inicializačný
handshake: každá požiadavka obsahuje svoju verziu a možnosti.
Tento lokálny príklad neoveruje volajúcich; nevystavujte ho verejne.

## Zostavte projekt

Zostavte projekt pomocou Maven wrappera:

```bash
./mvnw clean verify
```

V systéme Windows použite `.\mvnw.cmd clean verify`. Testy spustia náhodný lokálny port,
použijú oficiálneho klienta SDK na objavenie a volanie všetkých deviatich nástrojov a overia
typy výsledkov na úrovni protokolu, politiku vyrovnávacej pamäte, nesúlad verzií a odmietnutie hlavičky Origin.

## Spustiť server

### Použite Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

Server počúva na `127.0.0.1:8080`. Nechajte ho bežať počas testovania,
pretože Inspector sa k nemu pripája cez HTTP. Overte to pomocou
`curl http://127.0.0.1:8080/health`; odpoveď obsahuje `"status":"UP"`.

### Použite MCP Inspector

MCP Inspector je užitočný nástroj na interakciu s MCP servisami. Pre použitie s týmto kalkulačným servisom:

1. **Nainštalujte a spustite MCP Inspector** v novom okne terminálu:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Otvorte webové rozhranie** kliknutím na URL zobrazenú aplikáciou (zvyčajne http://localhost:6274)

3. **Nakonfigurujte pripojenie**:
   - Nastavte typ prenosu na „Streamable HTTP“
   - Nastavte URL na koncový bod MCP spusteného servera:
     `http://127.0.0.1:8080/mcp`
   - Kliknite na „Connect“

4. **Používajte nástroje**:
   - Kliknutím na „List Tools“ zobrazíte dostupné operácie kalkulačky
   - Vyberte nástroj a kliknutím na „Run Tool“ spustite operáciu

Tento historický obrázok z Inspectoru 0.10.2 znázorňuje volanie nástroja. Zobrazuje
zastaraný prenos HTTP+SSE, nie aktuálne nastavenia pripojenia uvedené vyššie.

![Predchádzajúci Inspector zobrazujúci vstupy operácie delenia a úspešný výsledok 0,50.](../../../../../../translated_images/sk/tool.40e180a7b0d0fe20.webp)

### Použite MCP Inspector v režime CLI

Keď server beží, môžete ho otestovať aj z príkazového riadka:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

Výsledný `add` text je `5.00 + 3.00 = 8.00`. Ostatné polia vo výstupe
Inspectora sa môžu líšiť.

Zadajte `--protocol-era modern` výslovne: ad hoc ciele Inspectora inak
predvolene používajú staršiu generáciu protokolu. Inspector normalizuje výstup svojho CLI;
surová odpoveď servera obsahuje aj `resultType: "complete"`, čo pokrývajú
automatizované testy prenosu.

## Riešenie problémov

Ak sa klient nedokáže pripojiť, skontrolujte, či server beží na porte 8080.
Ak sa balík Inspector s pripnutou verziou nenachádza vo vašom registri npm, použite
[pokyny na zostavenie zo zdrojového kódu](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
ako alternatívu určenú iba pre CLI.

## Overte si svoje porozumenie

Prečo nechať Java server bežať pri používaní Inspectora? Inspector sa pripája k
existujúcemu HTTP koncovému bodu servera namiesto toho, aby spúšťal server.

## Zhrnutie

Lokálny server sprístupňuje nástroje kalkulačky prostredníctvom Streamable HTTP.

## Čo ďalej

Pokračujte s [svojím prvým klientom](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->