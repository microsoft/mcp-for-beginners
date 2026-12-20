# Skaičiavimo eigos srautinis perdavimas per HTTP naudojant MCP

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Paleiskite Java serverį ir klientą, kurie srautiniu būdu perduoda skaičiavimo eigą per HTTP.

## Būtinosios sąlygos

Naudokite Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
Spring AI 2.1.0 ir MCP Java SDK 2.2.0.
Pirmiausia peržiūrėkite [Streamable HTTP pamoką](../../README.md) .

## Ko išmoksite

- Atverkite aritmetiką kaip tikrą MCP įrankį per Streamable HTTP.
- Siųskite eigos pranešimus prieš baigiant skaičiavimą.
- Naudodami oficialų SDK gaukite srautiniu būdu perduodamą eigą ir galutinį rezultatą.
- Grąžinkite aiškias įrankio klaidas, kai operacijos netinkamos.

**Pastaba apie senąją versiją:** Ankstesnė ad hoc `GET /calculate` SSE demonstracija buvo
pakeista į `POST /mcp`. SSE vis dar naudojamas srautiniam POST atsakymui perduoti; tai
nėra atskiras senasis transportas ar atnaujinamas GET ryšys.

## Paruošimas

Aplanke `calculator-server` :

```powershell
mvn clean verify
java -jar target\calculator-server-0.0.1-SNAPSHOT.jar
```

Serveris susiejamas su `127.0.0.1:8080` ir leidžia tik vietinio kompiuterio Host ir Origin
antraštes. Jam nereikia seanso ar inicializavimo rankos paspaudimo.
Šiame vietiniame pavyzdyje nėra autentifikavimo; neatverkite jo viešai.

Kitame terminale, iš `calculator-client`:

```powershell
mvn clean verify
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

„macOS“ ir „Linux“ sistemose JAR failų keliuose naudokite `/` .

## Kaip veikia srautinis perdavimas

`CalculatorController.calculate` yra `@McpTool` metodas. Jo
`McpSyncNotifier` parametras nurodo Spring AI srautiniu būdu perduoti atsakymą.
`notifier.progress` prieš įrankiui grąžinant
galutinį MCP rezultatą, siunčia eigos pranešimus. SDK tvarko HTTP kadravimą ir užklausos metaduomenis.

Klientas aptinka serverį ir iškviečia:

```java
static CallToolResult calculate(McpSyncClient client) {
    return client.tool("calculate")
        .arguments(Map.of("a", 7, "b", 5, "op", "mul"))
        .progress(progress -> System.out.println(progress.message()))
        .call();
}
```

Matysite `Calculating: 7.0 mul 5.0`, `Calculation complete`, o tada galutinį
įrankio rezultatą, kuriame yra `35.0`. Kiekviename rezultate pateikiama `resultType`.

## Operacijos ir klaidos

Įrankiui `calculate` reikalingas skaitinis `a`ir skaitinis `b`bei `op` eilutė:
`add`, `sub`, `mul`arba `div`. Dalyba iš nulio ir nežinomos operacijos sukelia
įrankio klaidas, o ne sėkmingą `NaN`.

## Testai

`mvn clean verify` serveryje paleidžia atsitiktinį vietinį prievadą ir oficialų SDK klientą.
Jis patikrina aptikimą, įrankių sąrašą, visas keturias operacijas,
nuosekliai pateikiamus eigos įvykius, klaidų atvejus ir tuščius išteklių/užklausų sąrašus.
Nereikia prisijungimo duomenų ar išorinių paslaugų.

Veikiant serveriui, patikrinkite įrankį komandinėje eilutėje:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 `
  --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern `
  --connect-timeout 15000 --method tools/call --tool-name calculate `
  --tool-arg a=7 b=5 op=mul
```

Nurodyta protokolo era leidžia išvengti senesnio Inspector numatytojo ad hoc
taikinių nustatymo. Galutinis įrankio turinys yra `35.0`.

Klientas naudoja `127.0.0.1:8080` kaip fiksuotą galinį tašką. Jei 8080 prievadas
užimtas, sustabdykite kitą paslaugą, jei ji priklauso jums, tada paleiskite serverį. Sustabdykite
programas paspausdami Ctrl+C jas paleidusiame terminale.

## Trikčių šalinimas

Jei klientui nepavyksta prisijungti, patikrinkite, ar serveris veikia adresu
`127.0.0.1:8080`. Jei Maven komandos nerandamos, įdiekite Maven 3.9.16 ir
patikrinkite, ar jo kelias įtrauktas į PATH.

## Pasitikrinkite, ar supratote

Kada klientas gauna eigos pranešimus? Užklausos metu,
prieš galutinį įrankio rezultatą.

## Santrauka

Serveris srautiniu būdu siunčia eigos pranešimus prieš grąžindamas įrankio rezultatą.

## Kas toliau

Tęskite su [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->