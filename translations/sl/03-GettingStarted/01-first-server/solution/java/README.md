# Osnovna storitev MCP za kalkulator

> [!NOTE]
> Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Uporablja Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK 2.2.0 in Java 25 LTS.
> Ta `MODERN` transport obravnava neodvisne zahteve POST na `/mcp`.

Ta storitev omogoča osnovne operacije kalkulatorja prek protokola Model Context Protocol (MCP) z uporabo Spring Boota s prenosom WebFlux Streamable HTTP. Zasnovana je kot preprost primer za začetnike, ki se učijo o implementacijah MCP.

## Kaj se boste naučili

Vzpostavite lokalni strežnik HTTP in odkrijte ali pokličite njegova kalkulatorska orodja.

Za več informacij poglejte referenčno dokumentacijo [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html).


## Uporabite storitev

Storitev prek protokola MCP ponuja naslednja orodja:

- `add(a, b)`: Seštej dve števili
- `subtract(a, b)`: Od prvega števila odštej drugo
- `multiply(a, b)`: Pomnoži dve števili
- `divide(a, b)`: Prvo število deli z drugim (s preverjanjem deljenja z nič)
- `power(base, exponent)`: Izračunaj potenco števila
- `squareRoot(number)`: Izračunaj kvadratni koren (s preverjanjem negativnega števila)
- `modulus(a, b)`: Izračunaj ostanek pri deljenju
- `absolute(number)`: Izračunaj absolutno vrednost
- `help()`: Prikaži razpoložljive operacije kalkulatorja

## Predpogoji

- Java 25 LTS (JDK), na primer [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2). Priloženi Mavenov ovoj prenese Maven 3.9.16.
- [Node.js 26.14.0 LTS](https://nodejs.org/) za `npx`, za testiranje strežnika
  z MCP Inspectorjem.

Spodnje ukaze zaženite iz tega imenika.

## Odvisnosti

Projekt zahteva naslednje ključne odvisnosti:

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

Prenos se izbere v `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

Strežnik posluša na `127.0.0.1`. Njegov validator glave SDK-ja dovoljuje samo vrednosti Host in Origin za povratno zanko
Vrednosti Host in Origin. Ne zahteva seje ali inicializacijskega
rokovanja: vsaka zahteva vsebuje svojo različico in zmožnosti.
Ta lokalni primer ne preverja pristnosti klicateljev; ne izpostavljajte ga javnosti.

## Zgradite projekt

Zgradite projekt z uporabo Mavenovega ovijalnika:

```bash
./mvnw clean verify
```

V sistemu Windows uporabite `.\mvnw.cmd clean verify`. Testi zaženejo naključna lokalna vrata,
uporabijo uradnega odjemalca SDK za odkrivanje in klic vseh devetih orodij ter preverijo
vrste rezultatov na ravni protokola, pravilnik predpomnilnika, neujemanje različic in zavrnitev glave Origin.

## Zaženite strežnik

### Uporabite Javo

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

Strežnik posluša na `127.0.0.1:8080`. Med testiranjem naj ostane zagnan,
ker se Inspector z njim poveže prek HTTP. Preverite ga z
`curl http://127.0.0.1:8080/health`; odgovor vključuje `"status":"UP"`.

### Uporabite MCP Inspector

MCP Inspector je uporabno orodje za delo z MCP storitvami. Za uporabo s to kalkulatorsko storitvijo:

1. **Namestite in zaženite MCP Inspector** v novem terminalskem oknu:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Odprite spletni uporabniški vmesnik** tako, da kliknete URL, ki ga prikaže aplikacija (običajno http://localhost:6274)

3. **Konfigurirajte povezavo**:
   - Nastavite vrsto prenosa na »Streamable HTTP«
   - Nastavite URL na končno točko MCP svojega delujočega strežnika:
     `http://127.0.0.1:8080/mcp`
   - Kliknite »Connect«

4. **Uporabite orodja**:
   - Kliknite »List Tools«, da si ogledate razpoložljive operacije kalkulatorja
   - Izberite orodje in kliknite »Run Tool«, da izvedete operacijo

Ta zgodovinska slika orodja Inspector 0.10.2 ponazarja klic orodja. Prikazuje
zastarel prenos HTTP+SSE, ne pa zgornjih trenutnih nastavitev povezave.

![Prejšnji pregledovalnik, ki prikazuje vhode za deljenje in uspešen rezultat 0,50.](../../../../../../translated_images/sl/tool.40e180a7b0d0fe20.webp)

### Uporabite MCP Inspector v načinu CLI

Ko strežnik deluje, ga lahko preizkusite tudi v ukazni vrstici:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

Ta `add` je besedilo rezultata `5.00 + 3.00 = 8.00`. Druga polja v
izpisu Inspectorja se lahko razlikujejo.

Posredujte `--protocol-era modern` izrecno: sicer cilji ad hoc za Inspector
privzeto uporabljajo starejšo generacijo protokola. Inspector normalizira svoj izhod CLI-ja;
surovi odziv strežnika vsebuje tudi `resultType: "complete"`, kar pokrivajo
avtomatizirani testi komunikacijskega protokola.

## Odpravljanje težav

Če se odjemalec ne more povezati, preverite, ali strežnik deluje na vratih 8080.
Če paketa Inspector z zaklenjeno različico ni v vašem registru npm, uporabite
[navodila za gradnjo iz izvorne kode](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
kot alternativo, ki uporablja samo CLI.

## Preverite svoje razumevanje

Zakaj med uporabo Inspectorja pustiti strežnik Java zagnan? Inspector se poveže z
obstoječo končno točko HTTP strežnika, namesto da bi zagnal strežnik.

## Povzetek

Lokalni strežnik prek Streamable HTTP izpostavlja orodja kalkulatorja.

## Kaj sledi

Nadaljujte [s svojo prvo stranko](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->