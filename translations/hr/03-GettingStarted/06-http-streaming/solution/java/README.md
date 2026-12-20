# Strujno prenošenje napretka izračuna preko HTTP-a pomoću MCP-a

Ova je lekcija usmjerena na [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pokrenite Java poslužitelj i klijent koji strujno prenose napredak izračuna preko HTTP-a.

## Preduvjeti

Koristite Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
Spring AI 2.1.0 i MCP Java SDK 2.2.0.
Najprije pregledajte [lekciju o Streamable HTTP-u](../../README.md) .

## Što ćete naučiti

- Izložiti aritmetiku kao pravi MCP alat preko Streamable HTTP-a.
- Slati obavijesti o napretku prije završetka izračuna.
- Službenim SDK-om primati strujno preneseni napredak i konačni rezultat.
- Vraćati izričite pogreške alata za nevaljane operacije.

**Napomena o naslijeđenom:** Ranija ad hoc `GET /calculate` demonstracija SSE-a
zamijenjena je `POST /mcp`. SSE i dalje uokviruje strujno prenesen odgovor POST-a; to
nije zaseban naslijeđeni transport ni GET veza s mogućnošću nastavka.

## Postavljanje

U `calculator-server` direktoriju:

```powershell
mvn clean verify
java -jar target\calculator-server-0.0.1-SNAPSHOT.jar
```

Poslužitelj se veže na `127.0.0.1:8080` i dopušta samo zaglavlja Host i Origin s loopback adresama
. Ne zahtijeva sesiju ni rukovanje inicijalizacijom.
Ovaj lokalni primjer nema autentifikaciju; nemojte ga javno izlagati.

U drugom terminalu, iz `calculator-client`:

```powershell
mvn clean verify
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

Na macOS-u i Linuxu upotrijebite `/` u putanjama JAR-a.

## Kako funkcionira strujanje

`CalculatorController.calculate` je `@McpTool` metoda. Njezin
`McpSyncNotifier` parametar govori Spring AI-ju da strujno prenosi odgovor.
`notifier.progress` emitira obavijesti o napretku prije nego što alat vrati
konačni rezultat MCP-a. SDK obrađuje HTTP uokvirivanje i metapodatke zahtjeva.

Klijent otkriva poslužitelj i poziva:

```java
static CallToolResult calculate(McpSyncClient client) {
    return client.tool("calculate")
        .arguments(Map.of("a", 7, "b", 5, "op", "mul"))
        .progress(progress -> System.out.println(progress.message()))
        .call();
}
```

Vidjet ćete `Calculating: 7.0 mul 5.0`, `Calculation complete`, i konačni
rezultat alata koji sadrži `35.0`. Svaki rezultat sadrži `resultType`.

## Operacije i pogreške

Alat `calculate` zahtijeva numerički `a`, numerički `b`i vrijednost tipa `op` niz:
`add`, `sub`, `mul`, ili `div`. Dijeljenje s nulom i nepoznate operacije uzrokuju
pogreške alata umjesto uspješnog `NaN`.

## Testovi

`mvn clean verify` u poslužitelju pokreće nasumični lokalni port i pokreće
službeni SDK klijent. Provjerava otkrivanje, popis alata, sve četiri operacije,
poredane događaje napretka, slučajeve pogrešaka i prazne popise resursa i/promptova.
Nisu potrebne vjerodajnice ni vanjske usluge.

Dok poslužitelj radi, pregledajte alat iz naredbenog retka:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 `
  --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern `
  --connect-timeout 15000 --method tools/call --tool-name calculate `
  --tool-arg a=7 b=5 op=mul
```

Izričita verzija protokola izbjegava stariju zadanu vrijednost Inspectora za ad hoc
odredišta. Konačni sadržaj alata je `35.0`.

Klijent upotrebljava `127.0.0.1:8080` kao fiksnu krajnju točku. Ako je port 8080
zauzet, zaustavite drugu uslugu ako je vaša, a zatim pokrenite poslužitelj. Zaustavite
aplikacije pomoću Ctrl+C u terminalima iz kojih su pokrenute.

## Rješavanje problema

Ako se klijent ne može povezati, provjerite radi li poslužitelj na
`127.0.0.1:8080`. Ako naredbe Maven nisu pronađene, instalirajte Maven 3.9.16 i
provjerite je li dostupan u putanji.

## Provjerite svoje razumijevanje

Kada klijent prima obavijesti o napretku? Tijekom zahtjeva,
prije konačnog rezultata alata.

## Sažetak

Poslužitelj strujno prenosi obavijesti o napretku prije vraćanja rezultata alata.

## Što slijedi

Nastavite s [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->