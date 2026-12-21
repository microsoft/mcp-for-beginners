# Pagrindinė skaičiuotuvo MCP paslauga

> [!NOTE]
> Ši pamoka skirta [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Naudokite Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 ir LangChain4j 1.24.1.
> Šis `MODERN` aptarnauja nepriklausomas POST užklausas adresu `/mcp`.

Ši paslauga teikia pagrindines skaičiuotuvo operacijas per Model Context Protocol (MCP) naudodama Spring Boot ir WebFlux Streamable HTTP transportą. Tai paprastas pavyzdys pradedantiesiems, besimokantiems apie MCP realizacijas.

Daugiau informacijos rasite [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) informacinėje dokumentacijoje.

## Ko išmoksite

Sukurti vietinį skaičiuotuvo serverį, rasti jo įrankius ir atskirti
protokolo bandymą neprisijungus nuo kliento, naudojančio modelį.

## Būtinosios sąlygos

Peržiūrėkite [pirmojo serverio pamoką](../../../01-first-server/README.md) ir
įdiekite Java 25. Jei reikia, įtrauktas Maven wrapper atsisiunčia Maven.
Inspector reikalinga Node.js 26.14.0 versija; pasirenkamam modelio klientui taip pat reikia
Microsoft Foundry diegimo ir prisijungimo duomenų.

## Apžvalga

Ši paslauga demonstruoja:
- Streamable HTTP transporto palaikymą (`/mcp` galiniam taškui)
- Automatinę įrankių registraciją naudojant Spring AI `@Tool` anotaciją
- Pagrindines skaičiuotuvo funkcijas:
  - Sudėtį, atimtį, daugybą ir dalybą
  - Kėlimą laipsniu ir kvadratinės šaknies traukimą
  - Liekana (dalybos) ir absoliučiąją vertę
  - Pagalbos funkciją, aprašančią operacijas

## Naudojimasis paslauga

Paslauga per MCP protokolą pateikia šiuos API galinius taškus:

- `add(a, b)`: Sudėti du skaičius
- `subtract(a, b)`: Iš pirmojo skaičiaus atimti antrąjį
- `multiply(a, b)`: Padauginti du skaičius
- `divide(a, b)`: Pirmąjį skaičių padalyti iš antrojo (su nulio patikra)
- `power(base, exponent)`: Apskaičiuoti skaičiaus laipsnį
- `squareRoot(number)`: Apskaičiuoti kvadratinę šaknį (su neigiamo skaičiaus patikra)
- `modulus(a, b)`: Apskaičiuoti dalybos liekaną
- `absolute(number)`: Apskaičiuoti absoliučiąją vertę
- `help()`: Gauti informaciją apie galimas operacijas

## Kliento bandymas

Paprastas testavimo klientas įtrauktas į `com.microsoft.mcp.sample.client` paketą. Klasė `SDKClient` demonstruoja galimas skaičiuotuvo paslaugos operacijas.

## LangChain4j kliento naudojimas

Projekte pateiktas LangChain4j kliento pavyzdys faile
`com.microsoft.mcp.sample.client.LangChain4jClient` ir parodo, kaip
integruoti skaičiuotuvo paslaugą su Microsoft Foundry modeliu.

### Būtinosios sąlygos

1. Sukurkite Microsoft Foundry išteklių ir įdiekite aktyvų modelį, pvz.,
   `gpt-5.1`.
2. Nustatykite modelio galinį tašką, API raktą ir diegimo pavadinimą:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   PowerShell naudokite:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. Prieš pasirinkdami diegimą, patikrinkite
   [Microsoft Foundry modelių palaikymo pabaigos tvarkaraštį](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   prieš pasirinkdami diegimą.
4. Įsitikinkite, kad skaičiuotuvo serveris veikia adresu `localhost:8080`.

### Paleiskite LangChain4j klientą

Šiame pavyzdyje demonstruojama:
- Prisijungimas prie skaičiuotuvo MCP serverio per Streamable HTTP transportą (`http://localhost:8080/mcp`)
- LangChain4j naudojimas pokalbių robotui, kuris pasitelkia skaičiuotuvo operacijas, sukurti
- Integravimas su įdiegtu Microsoft Foundry modeliu

Klientas siunčia šias pavyzdines užklausas funkcijoms demonstruoti:
1. Dviejų skaičių sumos apskaičiavimas
2. Skaičiaus kvadratinės šaknies radimas
3. Pagalbos informacijos apie galimas skaičiuotuvo operacijas gavimas

Veikiant serveriui, atidarykite antrą terminalą šiame projekto kataloge ir
paleiskite klientą. Klientas yra testų šaltiniuose, todėl jam reikia testų
klasės kelio:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

PowerShell naudokite:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

Peržiūrėkite konsolės išvestį, kad pamatytumėte, kaip modelis naudoja skaičiuotuvo įrankius.
Atsakymai priklauso nuo įdiegto modelio. Klientas registruoja užklausas ir
atsakymus, todėl nesidalykite žurnalais, kuriuose yra slaptos informacijos.

### Microsoft Foundry modelio konfigūracija

LangChain4j klientas naudoja Microsoft Foundry teikiamą su Azure OpenAI v1 suderinamą galinį tašką:
Microsoft Foundry:

```java
String endpoint = System.getenv("AZURE_OPENAI_ENDPOINT");
ChatModel model = OpenAiOfficialChatModel.builder()
   .baseUrl(endpoint.replaceAll("/+$", "") + "/openai/v1/")
   .apiKey(System.getenv("AZURE_OPENAI_API_KEY"))
   .isMicrosoftFoundry(true)
   .modelName(System.getenv().getOrDefault("AZURE_OPENAI_DEPLOYMENT", "gpt-5.1"))
    .timeout(Duration.ofSeconds(60))
    .build();
```

`AZURE_OPENAI_DEPLOYMENT` turi sutapti su modelio priskyrimo metu nurodytu pavadinimu
kuris gali skirtis nuo bazinio modelio pavadinimo.

## Priklausomybės

Projektui reikalingos šios pagrindinės priklausomybės:

```xml
<!-- Pinned BOMs manage the Spring AI and LangChain4j module versions -->
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>2.1.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
        <dependency>
            <groupId>dev.langchain4j</groupId>
            <artifactId>langchain4j-bom</artifactId>
            <version>${langchain4j.version}</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<!-- For MCP Server -->
<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>

<!-- For LangChain4j integration (version managed by the BOM) -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-mcp</artifactId>
</dependency>

<!-- For Microsoft Foundry's OpenAI-compatible endpoint -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-open-ai-official</artifactId>
</dependency>
```

Serveris pereina prie Streamable HTTP transporto faile `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## Projekto kūrimas

Sukurkite projektą naudodami Maven:
```bash
./mvnw clean verify
```

Windows sistemoje paleiskite `.\mvnw.cmd clean verify`. Testai paleidžia atsitiktinį vietinio ciklo adreso
prievadą ir naudoja MCP Java SDK 2.2.0 bei LangChain4j 1.24.1, kad rastų ir iškviestų
kiekvieną skaičiuotuvo įrankį.
Debesijos prisijungimo duomenų nereikia. Tiesioginiams Microsoft Foundry iškvietimams reikia
atskirų prisijungimo duomenų.

Serveris susiejamas su `127.0.0.1` ir tikrina Host bei Origin antraštes pagal
vietinio ciklo adreso leidžiamų reikšmių sąrašus. Kiekviena užklausa turi savo versiją ir galimybes.

## Serverio paleidimas

### Naudokite Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### Naudokite MCP Inspector

MCP Inspector yra patogus įrankis sąveikauti su MCP paslaugomis. Norėdami jį naudoti su šia skaičiuotuvo paslauga:

1. **Įdiekite ir paleiskite MCP Inspector** naujame terminalo lange:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Atidarykite žiniatinklio sąsają** spustelėję programos parodytą URL (paprastai http://localhost:6274)

3. **Konfigūruokite ryšį**:
   - Nustatykite transporto tipą „Streamable HTTP“
   - Nustatykite veikiančio serverio MCP galinio taško URL: `http://127.0.0.1:8080/mcp`
   - Spustelėkite „Connect“

4. **Naudokite įrankius**:
   - Spustelėkite „List Tools“, kad pamatytumėte galimas skaičiuotuvo operacijas
   - Pasirinkite įrankį ir spustelėkite „Run Tool“, kad atliktumėte operaciją

Toliau pateiktoje istorinėje Inspector v0.10.2 ekrano kopijoje pavaizduotas tik `divide`
rezultatas. Jo SSE transportas ir `/sse` URL nėra tokie, kokie naudojami dabartinėje sąrankoje pirmiau.

![Senoje Inspector versijoje rodoma sėkminga dalybos 1 iš 2 operacija, kurios rezultatas – 0,50.](../../../../../../translated_images/lt/tool.c75a0b2380efcf1a.webp)

Norėdami patikrinti dabartinį protokolą deterministiniu CLI būdu, aiškiai nurodykite protokolo laikotarpį:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

Įrankis grąžina `5.00 + 3.00 = 8.00`. Laikinai nurodyti Inspector tikslai kitu atveju
pagal numatytuosius nustatymus naudoja senesnį protokolo laikotarpį.

### Docker naudojimas

Projekte yra Dockerfile, skirtas diegti konteineryje:

1. **Sukurkite Docker atvaizdą**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Paleiskite Docker konteinerį**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

Taip bus:
- Sukurtas kelių etapų Docker atvaizdas naudojant Maven 3.9.16 ir Eclipse Temurin 25
- Sukurtas optimizuotas konteinerio atvaizdas
- Paslauga pateikta per 8080 prievadą
- Konteineryje paleista MCP skaičiuotuvo paslauga

Paslaugą galite pasiekti adresu `http://localhost:8080` kai konteineris veikia.
`SERVER_ADDRESS` leidžia persiųsti konteinerio prievadą; paskelbtas pagrindinio kompiuterio prievadas
lieka pasiekiamas tik per vietinio ciklo adresą. Prieš diegdami ne vietiniame tinkle, peržiūrėkite leidžiamų reikšmių sąrašus ir autorizavimą.
Konteinerio vykdymas nepriklauso nuo Maven testų.

## Trikčių šalinimas

### Dažniausios modelio ryšio problemos

1. **Autentifikavimo klaidos**: Patikrinkite, ar `AZURE_OPENAI_API_KEY` priklauso ištekliui, nurodytam adresu
   ištekliui, nurodytam adresu `AZURE_OPENAI_ENDPOINT`.
2. **Diegimas nerastas**: Patikrinkite, ar `AZURE_OPENAI_DEPLOYMENT` tiksliai sutampa su
   Microsoft Foundry nurodytu diegimo pavadinimu.
3. **Užklausų dažnio ribojimas**: Peržiūrėkite diegimo kvotą ir bandykite dar kartą praėjus laikotarpiui,
   kurį nurodė paslauga.
4. **Nepavyksta prisijungti prie skaičiuotuvo**: Patikrinkite, ar serveris veikia prievade
   8080. LangChain4j klientas naudoja `localhost`, o serveris klausosi
   IPv4 vietinio ciklo adreso (`127.0.0.1`). Jei `localhost` jūsų kompiuteryje nurodo IPv6 adresą,
   prieš paleisdami Maven klientą sukonfigūruokite Java naudoti IPv4:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   POSIX apvalkale naudokite
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` vietoj jo.

Daugiau pagalbos rasite
[LangChain4j dokumentacijoje](https://github.com/langchain4j/langchain4j) ir
[Microsoft Foundry dokumentacijoje](https://learn.microsoft.com/azure/ai-foundry/).

## Pasitikrinkite, ką išmokote

Ar sėkmingam vietiniam testui būtinas veikiantis modelio diegimas? Ne. Maven testai
naudoja vietinius bandymo duomenis; tiesioginiams modelio iškvietimams reikia atskirų prisijungimo duomenų ir diegimo.

## Santrauka

Skaičiuotuvas vietiniu Streamable HTTP ryšiu pateikia aritmetinius įrankius. Bandymai neprisijungus
tikrina MCP paslaugą atskirai nuo pasirenkamo modelio kliento.

## Kas toliau

Tęskite mokydamiesi apie [savo pirmąjį klientą](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->