# MCP Java kalkulatorski klijent

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Koristi službeni MCP Java SDK 2.2.0, kojim upravlja Spring AI 2.1.0,
na Spring Bootu 4.1.2.

## Što ćete naučiti

- Otkriti poslužitelj i izlistati njegove alate.
- Pozvati svaki alat kalkulatora pomoću tipiziranih graditelja zahtjeva SDK-a.
- Slati neovisne HTTP zahtjeve bez sesije ili početnog rukovanja.

## Preduvjeti

- Java 25 LTS, primjerice Temurin 25.0.5.1+2.
- Maven 3.9.16 ili uključeni Mavenov omotač.
- Pokrenite [poslužitelj kalkulatora iz 1. poglavlja](../../../01-first-server/solution/java/README.md)
  na adresi `http://127.0.0.1:8080/mcp` s `spring.ai.mcp.server.protocol=MODERN`.
- Pogledajte [prvu lekciju o klijentu](../../README.md).

## Izrada i testiranje

Iz ovog direktorija:

```powershell
.\mvnw.cmd clean verify
```

Na macOS-u ili Linuxu upotrijebite `./mvnw clean verify`.

## Pokrenite

Ostavite poslužitelj kalkulatora pokrenut u drugom terminalu:

```powershell
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

Klijent ispisuje otkrivanje, popis alata i rezultate zbrajanja,
oduzimanja, množenja, dijeljenja, potenciranja, kvadratnog korijena i modulo operacije,
apsolutne vrijednosti i pomoći. Primjerice, zbrajanje vraća `5.00 + 3.00 = 8.00`.
Decimalni separator ovisi o vašim lokalnim postavkama.

## Kako zahtjevi funkcioniraju

`SDKClient.java` koristi moderne pakete službenog SDK-a:

```java
var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
```

Izradite sinkronog klijenta i otkrijte poslužitelj:

```java
var client = McpClient.sync(this.transport).build();
System.out.println("Server = " + client.discover());
```

Pozovite alat:

```java
CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
```

SDK pruža metapodatke o verziji i mogućnostima za svaki zahtjev te
`MCP-Protocol-Version`, `Mcp-Method` i `Mcp-Name` HTTP zaglavlja.
Poslužitelj vraća rezultate s `resultType: "complete"` i metapodacima predmemorije
za otkrivanje i popise.

## Rješavanje problema

Ako je veza odbijena, najprije pokrenite poslužitelj iz 1. poglavlja. Ako otkrivanje
ne uspije, provjerite upotrebljava li Spring AI 2.1.0 i `MODERN`, a ne zastarjeli transport koji se temelji na sesijama
Ovaj klijent ne pokreće ugrađeni poslužitelj.

## Provjerite svoje razumijevanje

Zašto poslužitelj kalkulatora treba pokrenuti zasebno? Ovaj se klijent povezuje s njegovom
krajnjom točkom Streamable HTTP umjesto pokretanja poslužiteljskog procesa.

## Sažetak

Klijent otkriva pokrenuti HTTP poslužitelj i poziva njegove alate kalkulatora.

## Što slijedi

Nastavite s [lekcijom o LLM klijentu](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->