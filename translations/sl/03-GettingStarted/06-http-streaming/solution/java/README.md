# Pretakanje napredka izračuna MCP prek HTTP

Ta lekcija sledi [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Zaženite strežnik in odjemalca Java, ki prek HTTP pretakata napredek izračuna.

## Predpogoji

Uporabite Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
Spring AI 2.1.0 in MCP Java SDK 2.2.0.
Najprej preglejte [lekcijo o Streamable HTTP](../../README.md) .

## Kaj se boste naučili

- Aritmetiko izpostavite kot pravo orodje MCP prek Streamable HTTP.
- Pred dokončanjem izračuna pošljite obvestila o napredku.
- Pretakani napredek in končni rezultat prejmite z uradnim SDK-jem.
- Za neveljavne operacije vrnite izrecne napake orodja.

**Opomba o zastareli rešitvi:** Prejšnji ad hoc `GET /calculate` prikaz SSE je bil
nadomeščen z `POST /mcp`. SSE še vedno uokvirja pretakani odgovor POST; to
ni ločen zastarel prenos ali povezava GET, ki bi jo bilo mogoče nadaljevati.

## Nastavitev

V `calculator-server` imeniku:

```powershell
mvn clean verify
java -jar target\calculator-server-0.0.1-SNAPSHOT.jar
```

Strežnik se veže na `127.0.0.1:8080` in dovoljuje samo glave Host in Origin z naslovom zanke
. Ne zahteva seje ali rokovanja za inicializacijo.
Ta lokalni primer nima preverjanja pristnosti; ne izpostavljajte ga javnosti.

V drugem terminalu iz `calculator-client`:

```powershell
mvn clean verify
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

V sistemih macOS in Linux uporabite `/` v poteh do datotek JAR.

## Kako deluje pretakanje

`CalculatorController.calculate` je `@McpTool` metoda
`McpSyncNotifier` parameter pove Spring AI, naj pretaka odgovor.
`notifier.progress` pošilja obvestila o napredku, preden orodje vrne
končni rezultat MCP. SDK poskrbi za uokvirjanje HTTP in metapodatke zahteve.

Odjemalec odkrije strežnik in pokliče:

```java
static CallToolResult calculate(McpSyncClient client) {
    return client.tool("calculate")
        .arguments(Map.of("a", 7, "b", 5, "op", "mul"))
        .progress(progress -> System.out.println(progress.message()))
        .call();
}
```

Videli boste `Calculating: 7.0 mul 5.0`, `Calculation complete`, in končni
rezultat orodja, ki vsebuje `35.0`. Vsak rezultat vsebuje `resultType`.

## Operacije in napake

Orodje `calculate` zahteva številsko vrednost `a`, številsko vrednost `b`in `op` niz:
`add`, `sub`, `mul`, ali `div`. Deljenje z nič in neznane operacije povzročijo
napake orodja namesto uspešnega `NaN`.

## Preizkusi

`mvn clean verify` v strežniku zažene naključna lokalna vrata in poganja odjemalca
uradnega SDK-ja. Preveri odkrivanje, seznam orodij, vse štiri operacije,
urejene dogodke napredka, primere napak in prazne sezname virov/in pozivov.
Poverilnice ali zunanje storitve niso potrebne.

Ko strežnik deluje, orodje preglejte v ukazni vrstici:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 `
  --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern `
  --connect-timeout 15000 --method tools/call --tool-name calculate `
  --tool-arg a=7 b=5 op=mul
```

Izrecna različica protokola prepreči uporabo starejše privzete nastavitve Inspectorja za ad hoc
cilje. Končna vsebina orodja je `35.0`.

Odjemalec uporablja `127.0.0.1:8080` kot svojo fiksno končno točko. Če so vrata 8080
zasedena, ustavite drugo storitev, če je vaša, nato zaženite strežnik. Ustavite
aplikacije s Ctrl+C v terminalih, v katerih se izvajajo.

## Odpravljanje težav

Če se odjemalec ne more povezati, preverite, ali strežnik deluje na
`127.0.0.1:8080`. Če ukazov Maven ni mogoče najti, namestite Maven 3.9.16 in
preverite, ali je Maven v vaši poti.

## Preverite svoje razumevanje

Kdaj odjemalec prejme obvestila o napredku? Med zahtevo,
pred končnim rezultatom orodja.

## Povzetek

Strežnik pretaka obvestila o napredku, preden vrne rezultat orodja.

## Kaj sledi

Nadaljujte z [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->