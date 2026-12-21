# Lihtne kalkulaatori MCP-teenus

> [!NOTE]
> See õppetund kasutab [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> See kasutab Spring Booti 4.1.2, Spring AI 2.1.0, MCP Java SDK-d 2.2.0 ja Java 25 LTS-i.
> See `MODERN` transport võtab vastu eraldiseisvaid POST-päringuid aadressil `/mcp`.

See teenus pakub Model Context Protocoli kaudu lihtsaid kalkulaatoritoiminguid (MCP) kasutades Spring Booti koos WebFluxi Streamable HTTP transpordiga. See on loodud lihtsa näitena MCP juurutusi õppivatele algajatele.

## Mida õpid

Loo kohalik HTTP-server ning leia selle kalkulaatoritööriistad või kutsu neid.

Lisateavet leiad [MCP Server Boot Starteri](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) viitedokumentatsioonist.


## Teenuse kasutamine

Teenus pakub MCP-protokolli kaudu järgmisi tööriistu:

- `add(a, b)`: liida kaks arvu
- `subtract(a, b)`: lahuta teine arv esimesest
- `multiply(a, b)`: korruta kaks arvu
- `divide(a, b)`: jaga esimene arv teisega (koos nulliga jagamise kontrolliga)
- `power(base, exponent)`: arvuta arvu aste
- `squareRoot(number)`: arvuta ruutjuur (koos negatiivse arvu kontrolliga)
- `modulus(a, b)`: arvuta jagamise jääk
- `absolute(number)`: arvuta absoluutväärtus
- `help()`: loetle saadaolevad kalkulaatoritoimingud

## Eeltingimused

- Java 25 LTS (JDK), näiteks [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2). Kaasasolev Maveni ümbris laadib alla Maveni 3.9.16.
- [Node.js 26.14.0 LTS](https://nodejs.org/) serveri testimiseks `npx`, kasutades
  MCP Inspectorit.

Käivita alltoodud käsud sellest kataloogist.

## Sõltuvused

Projekt vajab järgmisi olulisi sõltuvusi:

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

Transport valitakse failis `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

Server seob end aadressiga `127.0.0.1`. Selle SDK päisevalidaator lubab ainult tagasiside-
Hosti ja Origini väärtusi. See ei nõua seanssi ega lähtestamise
käepigistust: iga päring sisaldab versiooni ja võimalusi.
See kohalik näide ei autentitse helistajaid; ära tee seda avalikult kättesaadavaks.

## Projekti ehitamine

Ehita projekt Maveni ümbrise abil:

```bash
./mvnw clean verify
```

Windowsis kasuta `.\mvnw.cmd clean verify`. Testid käivitavad juhusliku kohaliku pordi,
kasutavad kõigi üheksa tööriista leidmiseks ja kutsumiseks ametlikku SDK klienti ning kontrollivad
juhtmetaseme tulemuste tüüpe, vahemälupoliitikat, versioonide mittevastavust ja Origini tagasilükkamist.

## Serveri käivitamine

### Kasuta Java versiooni

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

Server kuulab aadressil `127.0.0.1:8080`. Jäta see testimise ajaks tööle,
sest Inspector ühendub sellega HTTP kaudu. Kontrolli seda käsuga
`curl http://127.0.0.1:8080/health`; vastus sisaldab `"status":"UP"`.

### MCP Inspectori kasutamine

MCP Inspector on kasulik tööriist MCP-teenustega suhtlemiseks. Selle kasutamiseks selle kalkulaatoriteenusega:

1. **Installi ja käivita MCP Inspector** uues terminaliaknas:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Ava veebiliides** klõpsates rakenduse kuvatud URL-il (tavaliselt http://localhost:6274)

3. **Konfigureeri ühendus**:
   - Määra transporditüübiks „Streamable HTTP”
   - Määra URL-iks töötava serveri MCP lõpp-punkt:
     `http://127.0.0.1:8080/mcp`
   - Klõpsa „Connect”

4. **Kasuta tööriistu**:
   - Klõpsa „List Tools”, et näha saadaolevaid kalkulaatoritoiminguid
   - Vali tööriist ja klõpsa toimingu käivitamiseks „Run Tool”

See ajalooline Inspectori 0.10.2 kuvatõmmis illustreerib tööriista kasutamist. See näitab
aegunud HTTP+SSE transporti, mitte ülaltoodud praeguseid ühenduse seadeid.

![Varasem Inspector, kus on näha jagamise sisendid ja edukas tulemus 0.50.](../../../../../../translated_images/et/tool.40e180a7b0d0fe20.webp)

### MCP Inspectori kasutamine CLI-režiimis

Kui server töötab, saad seda testida ka käsurealt:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

Tulemuse `add` tekst on `5.00 + 3.00 = 8.00`. Muu teave
Inspectori väljundis võib erineda.

Määra `--protocol-era modern` sõnaselgelt: Inspectori ajutised sihtmärgid kasutavad muidu vaikimisi
vanemat protokolliajastut. Inspector ühtlustab oma CLI-väljundi;
serveri algses vastuses on ka `resultType: "complete"`, mida kontrollivad
automaattestid juhtmetasandil.

## Tõrkeotsing

Kui klient ei saa ühendust, kontrolli, kas server töötab pordil 8080.
Kui fikseeritud Inspectori paketti sinu npm-i registris pole, kasuta
[lähtekoodist ehitamise juhiseid](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
ainult CLI-d kasutava alternatiivina.

## Kontrolli oma arusaamist

Miks tuleb Inspectori kasutamise ajal Java-server töös hoida? Inspector ühendub
serveri olemasoleva HTTP-lõpp-punktiga, mitte ei käivita serverit.

## Kokkuvõte

Kohalik server pakub kalkulaatoritööriistu Streamable HTTP kaudu.

## Järgmiseks

Jätka juhendiga [oma esimese kliendi loomine](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->