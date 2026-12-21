# Osnovna MCP usluga kalkulatora

> [!NOTE]
> Ova je lekcija usmjerena na [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Koristi Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK 2.2.0 i Java 25 LTS.
> Taj `MODERN` prijenos obrađuje neovisne POST zahtjeve na `/mcp`.

Ova usluga pruža osnovne kalkulatorske operacije putem protokola Model Context Protocol (MCP) koristeći Spring Boot s prijenosom WebFlux Streamable HTTP. Osmišljena je kao jednostavan primjer za početnike koji uče o implementacijama MCP-a.

## Što ćete naučiti

Pokrenite lokalni HTTP poslužitelj i otkrijte ili pozovite njegove alate kalkulatora.

Za više informacija, pogledajte [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) referentnu dokumentaciju.


## Koristite uslugu

Usluga izlaže sljedeće alate putem protokola MCP:

- `add(a, b)`: Zbrojite dva broja
- `subtract(a, b)`: Oduzmite drugi broj od prvog
- `multiply(a, b)`: Pomnožite dva broja
- `divide(a, b)`: Podijelite prvi broj drugim (uz provjeru je li djelitelj nula)
- `power(base, exponent)`: Izračunajte potenciju broja
- `squareRoot(number)`: Izračunajte kvadratni korijen (uz provjeru negativnog broja)
- `modulus(a, b)`: Izračunajte ostatak pri dijeljenju
- `absolute(number)`: Izračunajte apsolutnu vrijednost
- `help()`: Navedite dostupne operacije kalkulatora

## Preduvjeti

- Java 25 LTS (JDK), na primjer [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2). Uključeni Mavenov omotač preuzima Maven 3.9.16.
- [Node.js 26.14.0 LTS](https://nodejs.org/) za `npx`, za testiranje poslužitelja
  pomoću MCP Inspectora.

Pokrenite naredbe u nastavku iz ovog direktorija.

## Ovisnosti

Projekt zahtijeva sljedeće ključne ovisnosti:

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

Transport se odabire u `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

Poslužitelj sluša na `127.0.0.1`. Njegov SDK validator zaglavlja dopušta samo povratne
vrijednosti zaglavlja Host i Origin. Ne zahtijeva sesiju ni inicijalizacijsko
rukovanje: svaki zahtjev sadrži svoju verziju i mogućnosti.
Ovaj lokalni primjer ne autentificira pozivatelje; nemojte ga izlagati javnosti.

## Izgradite projekt

Izgradite projekt pomoću Maven wrappera:

```bash
./mvnw clean verify
```

U sustavu Windows upotrijebite `.\mvnw.cmd clean verify`. Testovi pokreću nasumični lokalni priključak,
koriste službeni SDK klijent za otkrivanje i pozivanje svih devet alata te provjeravaju
vrste rezultata na razini protokola, pravila predmemoriranja, neusklađenost verzija i odbijanje zaglavlja Origin.

## Pokrenite poslužitelj

### Koristite jezik Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

Poslužitelj osluškuje na `127.0.0.1:8080`. Ostavite ga pokrenutim dok ga testirate,
jer se Inspector s njim povezuje putem HTTP-a. Provjerite ga pomoću
`curl http://127.0.0.1:8080/health`; odgovor uključuje `"status":"UP"`.

### Koristite MCP Inspector

MCP Inspektor je koristan alat za interakciju s MCP uslugama. Za korištenje s ovom uslugom kalkulatora:

1. **Instalirajte i pokrenite MCP Inspector** u novom prozoru terminala:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Pristupite web-sučelju** klikom na URL koji prikazuje aplikacija (obično http://localhost:6274)

3. **Konfigurirajte vezu**:
   - Postavite vrstu prijenosa na "Streamable HTTP"
   - Postavite URL na MCP krajnju točku pokrenutog poslužitelja:
     `http://127.0.0.1:8080/mcp`
   - Kliknite "Poveži se"

4. **Upotrijebite alate**:
   - Kliknite "Popis alata" da biste vidjeli dostupne operacije kalkulatora
   - Odaberite alat i kliknite "Pokreni alat" da biste izvršili operaciju

Ova povijesna slika Inspectora 0.10.2 prikazuje poziv alata. Prikazuje
zastarjeli prijenos HTTP+SSE, a ne trenutačne postavke povezivanja iznad.

![Raniji Inspector koji prikazuje ulaze za dijeljenje i uspješan rezultat od 0,50.](../../../../../../translated_images/hr/tool.40e180a7b0d0fe20.webp)

### Koristite MCP Inspector u načinu rada naredbenog retka

Dok je poslužitelj pokrenut, možete ga testirati i iz naredbenog retka:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

Taj `add` tekst rezultata je `5.00 + 3.00 = 8.00`. Ostala polja u izlazu alata Inspector
mogu se razlikovati.

Proslijedite `--protocol-era modern` izričito: ciljevi Inspectora za ad hoc upotrebu inače
prema zadanim postavkama koriste stariju generaciju protokola. Inspector normalizira svoj CLI izlaz;
sirovi odgovor poslužitelja također sadrži `resultType: "complete"`, što pokrivaju
automatizirani testovi na razini protokola.

## Rješavanje problema

Ako se klijent ne može povezati, provjerite radi li poslužitelj na portu 8080.
Ako paket Inspector s fiksnom verzijom nije dostupan u vašem npm registru, upotrijebite
[upute za izgradnju iz izvornog koda](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
kao alternativu koja koristi samo CLI.

## Provjerite svoje razumijevanje

Zašto ostaviti Java poslužitelj pokrenut dok koristite Inspector? Inspector se povezuje s
postojećom HTTP krajnjom točkom poslužitelja, umjesto da pokreće poslužitelj.

## Sažetak

Lokalni poslužitelj izlaže alate kalkulatora putem Streamable HTTP-a.

## Što slijedi

Nastavite s [vašim prvim klijentom](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->