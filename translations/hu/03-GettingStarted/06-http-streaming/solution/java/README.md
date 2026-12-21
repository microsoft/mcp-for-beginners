# Számítási folyamatjelzés streamelése MCP-n keresztül HTTP-n

Ez a lecke a következő specifikációra épül: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Futtass olyan Java-kiszolgálót és -klienst, amelyek HTTP-n keresztül streamelik a számítás folyamatjelzését.

## Előfeltételek

Használj Java 25 LTS-t (Temurin 25.0.5.1+2), Maven 3.9.16-ot és Spring Boot 4.1.2-t,
Spring AI 2.1.0-t és MCP Java SDK 2.2.0-t.
Először tekintsd át a [Streamable HTTP-leckét](../../README.md) .

## Amit megtanulsz

- Tedd elérhetővé a számtani műveleteket valódi MCP-eszközként Streamable HTTP-n keresztül.
- Küldj folyamatjelzési értesítéseket a számítás befejezése előtt.
- Fogyaszd el a streamelt folyamatjelzéseket és a végső eredményt a hivatalos SDK-val.
- Adj vissza kifejezett eszközhibákat érvénytelen műveletek esetén.

**Megjegyzés a korábbi megoldásról:** A korábbi, ad hoc `GET /calculate` SSE-bemutatót
felváltotta `POST /mcp`. Az SSE továbbra is egy streamelt POST-választ keretez; ez
nem különálló, korábbi átviteli mód, és nem is újracsatlakoztatható GET-kapcsolat.

## Beállítás

A `calculator-server` könyvtárban:

```powershell
mvn clean verify
java -jar target\calculator-server-0.0.1-SNAPSHOT.jar
```

A kiszolgáló a következő címen figyel: `127.0.0.1:8080` és csak loopback Host és Origin fejléceket engedélyez.
Nem igényel munkamenetet vagy inicializálási kézfogást.
Ez a helyi példa nem használ hitelesítést; ne tedd nyilvánosan elérhetővé.

Egy másik terminálban, innen: `calculator-client`:

```powershell
mvn clean verify
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

macOS-en és Linuxon használd ezt: `/` a JAR-fájl elérési útjaiban.

## Hogyan működik a streamelés

`CalculatorController.calculate` egy `@McpTool` metódus. A
`McpSyncNotifier` paraméter arra utasítja a Spring AI-t, hogy streamelje a választ.
`notifier.progress` folyamatjelzési értesítéseket küld, mielőtt az eszköz visszaadna egy
végső MCP-eredményt. Az SDK kezeli a HTTP-keretezést és a kérés metaadatait.

A kliens felderíti a kiszolgálót, majd meghívja:

```java
static CallToolResult calculate(McpSyncClient client) {
    return client.tool("calculate")
        .arguments(Map.of("a", 7, "b", 5, "op", "mul"))
        .progress(progress -> System.out.println(progress.message()))
        .call();
}
```

A következőt fogod látni: `Calculating: 7.0 mul 5.0`, `Calculation complete`, majd végül egy
eszközeredményt, amely a következőt tartalmazza: `35.0`Minden eredmény tartalmazza a(z) `resultType`.

## Műveletek és hibák

Az `calculate` eszközhöz számértékű `a`, számértékű `b`és egy `op` szöveges érték szükséges:
`add`, `sub`, `mul`, vagy `div`. A nullával való osztás és az ismeretlen műveletek
eszközhibát eredményeznek a sikeres `NaN`.

## Tesztek

`mvn clean verify` A kiszolgálóban lévő teszt véletlenszerű helyi portot indít, és futtat egy
hivatalos SDK-klienst. Ellenőrzi a felderítést, az eszközlistát, mind a négy műveletet,
a sorrendbe rendezett folyamatjelzési eseményeket, a hibás eseteket, valamint az üres erőforrás- és/promptlistákat.
Nincs szükség hitelesítő adatokra vagy külső szolgáltatásokra.

A kiszolgáló futása közben vizsgáld meg az eszközt a parancssorból:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 `
  --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern `
  --connect-timeout 15000 --method tools/call --tool-name calculate `
  --tool-arg a=7 b=5 op=mul
```

A protokollverzió explicit megadása elkerüli az Inspector ad hoc
célpontokhoz használt régebbi alapértelmezését. Az eszköz végső tartalma: `35.0`.

A kliens ezt használja `127.0.0.1:8080` rögzített végpontként. Ha a 8080-as port
foglalt, állítsd le a másik szolgáltatást, ha a tiéd, majd indítsd el a kiszolgálót. Állítsd le az
alkalmazásokat a Ctrl+C billentyűkombinációval az azokat futtató terminálokban.

## Hibaelhárítás

Ha a kliens nem tud csatlakozni, ellenőrizd, hogy a kiszolgáló ezen fut-e:
`127.0.0.1:8080`. Ha nem találhatók a Maven-parancsok, telepítsd a Maven 3.9.16-ot, és
ellenőrizd, hogy szerepel-e az elérési útvonalon.

## Ellenőrizd a megértésedet

Mikor kapja meg a kliens a folyamatjelzési értesítéseket? A kérés során,
a végső eszközeredmény előtt.

## Összefoglalás

A kiszolgáló folyamatjelzési értesítéseket streamel, mielőtt visszaadja az eszköz eredményét.

## Mi következik?

Folytasd a következővel: [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->