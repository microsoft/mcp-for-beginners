# MCP Java számológép-kliens

Ez a lecke a következőre épül: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
A hivatalos MCP Java SDK 2.2.0-t használja, amelyet a Spring AI 2.1.0 kezel,
Spring Boot 4.1.2-n.

## Amit megtanulsz

- Szerver felfedezése és az eszközeinek listázása.
- Az egyes számológépeszközök meghívása típusos SDK-kérésépítőkkel.
- Független HTTP-kérések küldése munkamenet és indítási kézfogás nélkül.

## Előfeltételek

- Java 25 LTS, például Temurin 25.0.5.1+2.
- Maven 3.9.16 vagy a mellékelt Maven wrapper.
- Az [1. fejezet számológépszervere](../../../01-first-server/solution/java/README.md)
  ezen a címen fut: `http://127.0.0.1:8080/mcp` ezzel: `spring.ai.mcp.server.protocol=MODERN`.
- Tekintsd át az [első kliensleckét](../../README.md).

## Fordítás és tesztelés

Ebből a könyvtárból:

```powershell
.\mvnw.cmd clean verify
```

macOS vagy Linux rendszeren használd a következőt: `./mvnw clean verify`.

## Futtatás

Egy másik terminálban hagyd futni a számológépszervert:

```powershell
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

A kliens kiírja a felfedezés eredményét, az eszközök listáját, valamint az összeadás,
kivonás, szorzás, osztás, hatványozás, négyzetgyökvonás és maradékképzés eredményét,
az abszolút értéket és a súgót. Például az összeadás eredménye: `5.00 + 3.00 = 8.00`.
A tizedeselválasztó a területi beállításaidtól függ.

## A kérések működése

`SDKClient.java` a hivatalos SDK modern csomagjait használja:

```java
var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
```

Hozz létre egy szinkron klienst, és fedezd fel a szervert:

```java
var client = McpClient.sync(this.transport).build();
System.out.println("Server = " + client.discover());
```

Eszköz meghívása:

```java
CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
```

Az SDK kérésenként biztosítja a verzió- és képességmetaadatokat, valamint a
`MCP-Protocol-Version`, `Mcp-Method` és `Mcp-Name` HTTP-fejléceket.
A szerver eredményeket ad vissza a következővel: `resultType: "complete"` és gyorsítótár-metaadatokkal
a felfedezéshez és a listákhoz.

## Hibaelhárítás

Ha a kapcsolatot elutasítja a rendszer, először indítsd el az 1. fejezet szerverét. Ha a felfedezés
sikertelen, ellenőrizd, hogy a Spring AI 2.1.0-t és a `MODERN`használja-e, nem pedig az örökölt, munkamenet-alapú
átvitelt. Ez a kliens nem indít beágyazott szervert.

## Ellenőrizd a tudásodat

Miért kell külön elindítani a számológépszervert? Ez a kliens a szerver
Streamable HTTP-végpontjához csatlakozik, nem pedig szerverfolyamatot indít.

## Összefoglalás

A kliens felderít egy futó HTTP-szervert, és meghívja a számológépeszközeit.

## Mi következik?

Folytasd a [LLM-kliens leckével](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->