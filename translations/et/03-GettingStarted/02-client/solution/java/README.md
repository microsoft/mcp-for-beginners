# MCP Java kalkulaatori klient

See õppetund on mõeldud [MCP spetsifikatsioonile 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Selles kasutatakse ametlikku MCP Java SDK-d 2.2.0, mida haldab Spring AI 2.1.0,
Spring Boot 4.1.2 peal.

## Mida õpid

- Avastad serveri ja loetled selle tööriistad.
- Kutsud iga kalkulaatoritööriista, kasutades tüübistatud SDK päringukoostureid.
- Saadad sõltumatuid HTTP-päringuid ilma seansi või käivitusläbirääkimiseta.

## Eeldused

- Java 25 LTS, näiteks Temurin 25.0.5.1+2.
- Maven 3.9.16 või kaasasolev Maven Wrapper.
- Peatüki 1 [kalkulaatoriserver](../../../01-first-server/solution/java/README.md)
  töötab aadressil `http://127.0.0.1:8080/mcp` kasutades `spring.ai.mcp.server.protocol=MODERN`.
- Vaata üle [esimene kliendiõppetund](../../README.md).

## Ehitamine ja testimine

Sellest kataloogist:

```powershell
.\mvnw.cmd clean verify
```

macOS-is või Linuxis kasuta `./mvnw clean verify`.

## Käivitamine

Jäta kalkulaatoriserver teises terminalis tööle:

```powershell
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

Klient kuvab avastamise, tööriistade loendi ja liitmise,
lahutamise, korrutamise, jagamise, astendamise, ruutjuure, jäägi
ja absoluutväärtuse tulemused ning abiteabe. Näiteks liitmise tulemus on `5.00 + 3.00 = 8.00`.
Kümnendkoha eraldaja sõltub sinu lokaadist.

## Kuidas päringud töötavad

`SDKClient.java` kasutab ametliku SDK tänapäevaseid pakette:

```java
var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
```

Loo sünkroonne klient ja avasta server:

```java
var client = McpClient.sync(this.transport).build();
System.out.println("Server = " + client.discover());
```

Tööriista kutsumine:

```java
CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
```

SDK lisab iga päringu juurde versiooni- ja võimekuse metaandmed ning
`MCP-Protocol-Version`, `Mcp-Method` ja `Mcp-Name` HTTP-päised.
Server tagastab tulemused koos `resultType: "complete"` ning vahemälu metaandmetega
avastamise ja loendite jaoks.

## Tõrkeotsing

Kui ühendusest keeldutakse, käivita esmalt peatüki 1 server. Kui avastamine
ebaõnnestub, veendu, et see kasutab Spring AI 2.1.0 ja `MODERN`, mitte pärandlikku seansipõhist
transporti. See klient ei käivita manustatud serverit.

## Kontrolli, kas said aru

Miks tuleb kalkulaatoriserver eraldi käivitada? See klient loob ühenduse selle
Streamable HTTP lõpp-punktiga, selle asemel et serveriprotsess käivitada.

## Kokkuvõte

Klient avastab töötava HTTP-serveri ja kutsub selle kalkulaatoritööriistu.

## Mis järgmiseks

Jätka [LLM-i kliendi õppetunniga](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->