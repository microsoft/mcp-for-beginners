# Paprasta skaičiuotuvo MCP paslauga

> [!NOTE]
> Ši pamoka skirta [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Ji naudoja Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK 2.2.0 ir Java 25 LTS.
> Transportas `MODERN` aptarnauja nepriklausomas POST užklausas adresu `/mcp`.

Ši paslauga teikia pagrindines skaičiuotuvo operacijas per Model Context Protocol (MCP) naudodama Spring Boot su WebFlux Streamable HTTP transportu. Tai paprastas pavyzdys pradedantiesiems, besimokantiems diegti MCP.

## Ko išmoksite

Sukurkite vietinį HTTP serverį ir raskite jo skaičiuotuvo įrankius arba juos iškvieskite.

Daugiau informacijos rasite [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) žinyno dokumentacijoje.


## Naudokitės paslauga

Paslauga per MCP protokolą pateikia šiuos įrankius:

- `add(a, b)`: Sudėti du skaičius
- `subtract(a, b)`: Iš pirmojo skaičiaus atimti antrąjį
- `multiply(a, b)`: Sudauginti du skaičius
- `divide(a, b)`: Pirmąjį skaičių padalyti iš antrojo (su dalybos iš nulio patikra)
- `power(base, exponent)`: Apskaičiuoti skaičiaus laipsnį
- `squareRoot(number)`: Apskaičiuoti kvadratinę šaknį (su neigiamo skaičiaus patikra)
- `modulus(a, b)`: Apskaičiuoti liekaną dalijant
- `absolute(number)`: Apskaičiuoti absoliučiąją vertę
- `help()`: Išvardyti galimas skaičiuotuvo operacijas

## Būtinosios sąlygos

- Java 25 LTS (JDK), pavyzdžiui, [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2). Pridedama Maven apvalkalo programa atsisiunčia Maven 3.9.16.
- [Node.js 26.14.0 LTS](https://nodejs.org/) naudokite `npx`serveriui išbandyti
  naudodami MCP Inspector.

Toliau pateiktas komandas vykdykite iš šio katalogo.

## Priklausomybės

Projektui reikalingos šios pagrindinės priklausomybės:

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

Transportas pasirenkamas faile `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

Serveris susiejamas su `127.0.0.1`. Jo SDK antraštės tikrintuvas leidžia tik loopback
Host ir Origin reikšmes. Jam nereikia seanso ar inicijavimo
patvirtinimo: kiekvienoje užklausoje pateikiama protokolo versija ir galimybės.
Šis vietinis pavyzdys neautentifikuoja skambinančiųjų; neeksponuokite jo viešai.

## Sukurkite projektą

Sukurkite projektą naudodami Maven apvalkalo programą:

```bash
./mvnw clean verify
```

Windows sistemoje naudokite `.\mvnw.cmd clean verify`. Testai paleidžia atsitiktinį vietinį prievadą,
naudoja oficialų SDK klientą visiems devyniems įrankiams rasti ir iškviesti bei tikrina
perdavimo lygmens rezultatų tipus, podėlio politiką, versijų neatitikimus ir Origin atmetimą.

## Paleiskite serverį

### Naudokite Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

Serveris klausosi prievado `127.0.0.1:8080`. Testuodami palikite jį veikti,
nes Inspector jungiasi prie jo per HTTP. Patikrinkite naudodami
`curl http://127.0.0.1:8080/health`; atsakyme yra `"status":"UP"`.

### Naudokite MCP Inspector

MCP Inspector yra patogus įrankis, skirtas sąveikauti su MCP paslaugomis. Norėdami jį naudoti su šia skaičiuotuvo paslauga:

1. **Įdiekite ir paleiskite MCP Inspector** naujame terminalo lange:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Atidarykite žiniatinklio sąsają** spustelėdami programos rodomą URL (paprastai http://localhost:6274)

3. **Sukonfigūruokite ryšį**:
   - Nustatykite transporto tipą į „Streamable HTTP“
   - Nustatykite URL į veikiančio serverio MCP galinį tašką:
     `http://127.0.0.1:8080/mcp`
   - Spustelėkite „Connect“

4. **Naudokite įrankius**:
   - Spustelėkite „List Tools“, kad pamatytumėte galimas skaičiuotuvo operacijas
   - Pasirinkite įrankį ir spustelėkite „Run Tool“, kad atliktumėte operaciją

Šiame istoriniame Inspector 0.10.2 paveikslėlyje parodytas įrankio iškvietimas. Jame naudojamas
nebenaudojamas HTTP+SSE transportas, o ne anksčiau nurodyti dabartiniai ryšio parametrai.

![Ankstesnė Inspector versija, kurioje matyti dalybos įvestys ir sėkmingas rezultatas 0.50.](../../../../../../translated_images/lt/tool.40e180a7b0d0fe20.webp)

### Naudokite MCP Inspector CLI režimu

Veikiant serveriui, galite jį išbandyti ir komandinėje eilutėje:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

Lauko `add` rezultato tekstas yra `5.00 + 3.00 = 8.00`. Kiti Inspector išvesties laukai gali skirtis.
Inspector išvestis gali skirtis.

Aiškiai nurodykite `--protocol-era modern` : kitu atveju ad hoc Inspector tikslai
pagal numatytuosius nustatymus naudoja senesnę protokolo versiją. Inspector normalizuoja savo CLI išvestį; neapdorotame serverio atsakyme taip pat yra
, kurią apima `resultType: "complete"`ir kuriuos tikrina
automatiniai perdavimo lygmens testai.

## Trikčių šalinimas

Jei klientui nepavyksta prisijungti, patikrinkite, ar serveris veikia 8080 prievade.
Jei jūsų npm registre nėra prisegto Inspector paketo, vadovaukitės
[instrukcijomis, kaip sukurti iš šaltinio](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
ir naudoti tik CLI.

## Pasitikrinkite, ką išmokote

Kodėl naudojant Inspector reikia palikti veikiantį Java serverį? Inspector jungiasi prie
jau veikiančio serverio HTTP galinio taško, o ne pats paleidžia serverį.

## Santrauka

Vietinis serveris pateikia skaičiuotuvo įrankius per Streamable HTTP.

## Kas toliau

Tęskite nuo [savo pirmojo kliento](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->