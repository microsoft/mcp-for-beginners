# MCP Java skaičiuotuvo klientas

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Jis naudoja oficialų MCP Java SDK 2.2.0, valdomą per Spring AI 2.1.0,
ir veikia Spring Boot 4.1.2 pagrindu.

## Ką išmoksite

- Aptikti serverį ir išvardyti jo įrankius.
- Iškviesti kiekvieną skaičiuotuvo įrankį naudojant tipizuotus SDK užklausų kūrimo įrankius.
- Siųsti nepriklausomas HTTP užklausas be sesijos ar pradinio rankos paspaudimo.

## Būtinosios sąlygos

- Java 25 LTS, pavyzdžiui, Temurin 25.0.5.1+2.
- Maven 3.9.16 arba įtrauktas Maven apvalkalas.
- Šis [1 skyriaus skaičiuotuvo serveris](../../../01-first-server/solution/java/README.md)
  veikiantis adresu `http://127.0.0.1:8080/mcp` su `spring.ai.mcp.server.protocol=MODERN`.
- Peržiūrėkite [pirmąją kliento pamoką](../../README.md).

## Sukurkite ir išbandykite

Šiame kataloge:

```powershell
.\mvnw.cmd clean verify
```

Jei naudojate macOS ar Linux, vykdykite `./mvnw clean verify`.

## Paleiskite

Palikite skaičiuotuvo serverį veikiantį kitame terminale:

```powershell
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

Klientas išveda aptikimo informaciją, įrankių sąrašą ir sudėties,
atimties, daugybos, dalybos, kėlimo laipsniu, kvadratinės šaknies, liekanos,
absoliučiosios vertės ir pagalbos rezultatus. Pavyzdžiui, sudėties rezultatas yra `5.00 + 3.00 = 8.00`.
Dešimtainis skirtukas priklauso nuo lokalės.

## Kaip veikia užklausos

`SDKClient.java` naudoja šiuolaikinius oficialiojo SDK paketus:

```java
var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
```

Sukurkite sinchroninį klientą ir aptikite serverį:

```java
var client = McpClient.sync(this.transport).build();
System.out.println("Server = " + client.discover());
```

Iškvieskite įrankį:

```java
CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
```

SDK kiekvienai užklausai pateikia versijos ir galimybių metaduomenis, taip pat
`MCP-Protocol-Version`, `Mcp-Method` ir `Mcp-Name` HTTP antraštes.
Serveris grąžina rezultatus su `resultType: "complete"` ir talpyklos metaduomenimis
aptikimui ir sąrašams.

## Trikčių šalinimas

Jei ryšys atmetamas, pirmiausia paleiskite 1 skyriaus serverį. Jei aptikimas
nepavyksta, įsitikinkite, kad naudojama Spring AI 2.1.0 ir `MODERN`, o ne senoji, sesijomis pagrįsta
transporto priemonė. Šis klientas nepaleidžia įterptojo serverio.

## Pasitikrinkite, ar supratote

Kodėl skaičiuotuvo serverį reikia paleisti atskirai? Šis klientas jungiasi prie jo
Streamable HTTP galinio punkto, o ne paleidžia serverio procesą.

## Santrauka

Klientas aptinka veikiantį HTTP serverį ir iškviečia jo skaičiuotuvo įrankius.

## Kas toliau

Tęskite su [LLM kliento pamoka](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->