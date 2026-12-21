# Odjemalec kalkulatorja MCP za Javo

Ta lekcija sledi [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Uporablja uradni SDK MCP za Javo 2.2.0, ki ga upravlja Spring AI 2.1.0,
v Spring Boot 4.1.2.

## Kaj se boste naučili

- Odkriti strežnik in izpisati njegova orodja.
- Poklicati vsako orodje kalkulatorja z gradniki zahtev SDK-ja s tipiziranimi podatki.
- Pošiljati neodvisne zahteve HTTP brez seje ali začetnega rokovanja.

## Predpogoji

- Java 25 LTS, na primer Temurin 25.0.5.1+2.
- Maven 3.9.16 ali priloženi Mavenov ovoj.
- strežnik [kalkulatorja iz 1. poglavja](../../../01-first-server/solution/java/README.md)
  ki deluje na `http://127.0.0.1:8080/mcp` z `spring.ai.mcp.server.protocol=MODERN`.
- Preglejte [lekcijo o prvem odjemalcu](../../README.md).

## Gradnja in testiranje

V tem imeniku:

```powershell
.\mvnw.cmd clean verify
```

V sistemu macOS ali Linux uporabite `./mvnw clean verify`.

## Zagon

Strežnik kalkulatorja naj bo še naprej zagnan v drugem terminalu:

```powershell
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

Odjemalec izpiše odkrivanje, seznam orodij in rezultate seštevanja,
odštevanja, množenja, deljenja, potenciranja, kvadratnega korena, ostanka,
absolutne vrednosti in pomoči. Seštevanje na primer vrne `5.00 + 3.00 = 8.00`.
Ločilo za decimalke je odvisno od vaših področnih nastavitev.

## Kako delujejo zahteve

`SDKClient.java` uporablja sodobne pakete uradnega SDK-ja:

```java
var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
```

Ustvarite sinhronega odjemalca in odkrijte strežnik:

```java
var client = McpClient.sync(this.transport).build();
System.out.println("Server = " + client.discover());
```

Pokličite orodje:

```java
CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
```

SDK zagotavlja metapodatke o različici in zmožnostih za vsako zahtevo ter
`MCP-Protocol-Version`, `Mcp-Method` in `Mcp-Name` glave HTTP.
Strežnik vrača rezultate z `resultType: "complete"` in metapodatki predpomnilnika
za odkrivanje in sezname.

## Odpravljanje težav

Če je povezava zavrnjena, najprej zaženite strežnik iz 1. poglavja. Če odkrivanje
ne uspe, preverite, ali uporablja Spring AI 2.1.0 in `MODERN`, ne zastarelega transporta, ki temelji na sejah
Ta odjemalec ne zažene vdelanega strežnika.

## Preverite svoje razumevanje

Zakaj je treba strežnik kalkulatorja zagnati ločeno? Ta odjemalec se poveže z njegovo
končno točko Streamable HTTP, namesto da bi zagnal strežniški proces.

## Povzetek

Odjemalec odkrije delujoč strežnik HTTP in pokliče njegova orodja kalkulatorja.

## Kaj sledi

Nadaljujte z [lekcijo o odjemalcu LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->