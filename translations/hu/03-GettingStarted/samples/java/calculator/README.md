# Alapvető számológép-MCP-szolgáltatás

> [!NOTE]
> Ez a lecke a következő verziókra épül: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Használja a Java 25 LTS-t (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 és LangChain4j 1.24.1.
> A `MODERN` független POST-kéréseket szolgál ki a következő címen: `/mcp`.

Ez a szolgáltatás alapvető számológépes műveleteket biztosít a Model Context Protocol segítségével (MCP) protokollon keresztül, Spring Boot és a WebFlux Streamable HTTP transzport használatával. Egyszerű példaként szolgál az MCP-megvalósításokkal ismerkedő kezdők számára.

További információért tekintse meg a [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) referenciadokumentációját.

## Amit megtanulhat

Helyi számológépszerver létrehozása, az eszközeinek felderítése, valamint egy
offline protokollteszt és egy modellt használó kliens megkülönböztetése.

## Előfeltételek

Tekintse át az [első szerverről szóló leckét](../../../01-first-server/README.md) és
telepítse a Java 25-öt. A mellékelt Maven-wrapper szükség esetén letölti a Mavent.
Az Inspector használatához Node.js 26.14.0 szükséges; az opcionális modellklienshez egy
Microsoft Foundry-telepítésre és hitelesítő adatokra is szükség van.

## Áttekintés

A szolgáltatás a következőket mutatja be:
- A Streamable HTTP transzport támogatása (`/mcp` végpont)
- Automatikus eszközregisztráció a Spring AI `@Tool` annotációjával
- Alapvető számológépfunkciók:
  - Összeadás, kivonás, szorzás, osztás
  - Hatványozás és négyzetgyökvonás
  - Maradékképzés (maradék) és abszolút érték
  - A műveletek leírását megjelenítő súgófunkció

## A szolgáltatás használata

A szolgáltatás az MCP-protokollon keresztül a következő API-végpontokat teszi elérhetővé:

- `add(a, b)`: Két szám összeadása
- `subtract(a, b)`: A második szám kivonása az elsőből
- `multiply(a, b)`: Két szám összeszorzása
- `divide(a, b)`: Az első szám elosztása a másodikkal (nullával való osztás ellenőrzésével)
- `power(base, exponent)`: Egy szám hatványának kiszámítása
- `squareRoot(number)`: Négyzetgyök kiszámítása (negatív szám ellenőrzésével)
- `modulus(a, b)`: Osztáskor kapott maradék kiszámítása
- `absolute(number)`: Abszolút érték kiszámítása
- `help()`: Információk lekérése az elérhető műveletekről

## Tesztkliens

A `com.microsoft.mcp.sample.client` csomag egy egyszerű tesztklienst is tartalmaz. A `SDKClient` osztály bemutatja a számológépszolgáltatás elérhető műveleteit.

## A LangChain4j-kliens használata

A projekt egy LangChain4j-példaklienst is tartalmaz itt:
`com.microsoft.mcp.sample.client.LangChain4jClient` amely bemutatja, hogyan lehet
a számológépszolgáltatást egy Microsoft Foundry-modellel integrálni.

### Előfeltételek

1. Hozzon létre egy Microsoft Foundry-erőforrást, és telepítsen egy aktív modellt, például a következőt:
   `gpt-5.1`.
2. Állítsa be a modell végpontját, API-kulcsát és telepítési nevét:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   PowerShellben használja a következőt:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. A telepítés kiválasztása előtt ellenőrizze a
   [Microsoft Foundry modellek kivezetési ütemtervét](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   .
4. Győződjön meg arról, hogy a számológépszerver fut a következő címen: `localhost:8080`.

### A LangChain4j-kliens futtatása

Ez a példa a következőket mutatja be:
- Kapcsolódás az MCP-számológépszerverhez Streamable HTTP transzporton keresztül (`http://localhost:8080/mcp`)
- Chatbot létrehozása LangChain4j használatával, amely igénybe veszi a számológép műveleteit
- Integráció egy telepített Microsoft Foundry-modellel

A kliens a működés bemutatására a következő mintalekérdezéseket küldi:
1. Két szám összegének kiszámítása
2. Egy szám négyzetgyökének meghatározása
3. Súgó lekérése az elérhető számológépműveletekről

Amíg a szerver fut, nyisson egy második terminált ebben a projektkönyvtárban, és
futtassa a klienst. A kliens a tesztforrások között található, ezért szüksége van a tesztek
osztályútvonalára:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

PowerShellben használja a következőt:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

A konzolkimenetből láthatja, hogyan használja a modell a számológépeszközöket.
A válaszok a telepített modelltől függenek. A kliens naplózza a kéréseket és a
válaszokat, ezért ne osszon meg érzékeny információkat tartalmazó naplókat.

### A Microsoft Foundry-modell konfigurálása

A LangChain4j-kliens a Microsoft Foundry által biztosított, Azure OpenAI v1-kompatibilis
végpontot használja:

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

`AZURE_OPENAI_DEPLOYMENT` meg kell egyeznie a modellhez rendelt névvel, amely eltérhet az alapul szolgáló modell nevétől.
amikor a modellt telepítették.

## Függőségek

A projekt a következő fontos függőségeket igényli:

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

A szerver a Streamable HTTP transzportra vált a következőben: `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## A projekt összeállítása

Állítsa össze a projektet a Maven használatával:
```bash
./mvnw clean verify
```

Windows rendszeren futtassa a következőt: `.\mvnw.cmd clean verify`. A tesztek véletlenszerű loopback
portot nyitnak, és az MCP Java SDK 2.2.0, valamint a LangChain4j 1.24.1 segítségével felderítik és meghívják
az összes számológépeszközt.
Nincs szükség felhőbeli hitelesítő adatokra. A Microsoft Foundry élő hívásai külön,
hitelesítő adatokhoz kötött lépést jelentenek.

A szerver a következő címhez kötődik: `127.0.0.1` és a Host, illetve Origin fejléceket a
loopback engedélyezési listái alapján ellenőrzi. Minden kérés saját verziót és képességeket tartalmaz.

## A szerver futtatása

### Java használata

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### Az MCP Inspector használata

Az MCP Inspector hasznos eszköz az MCP-szolgáltatásokkal való interakcióhoz. A számológépszolgáltatással való használatához:

1. **Telepítse és indítsa el az MCP Inspectort** egy új terminálablakban:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Nyissa meg a webes felületet** az alkalmazás által megjelenített URL-re kattintva (általában http://localhost:6274)

3. **Konfigurálja a kapcsolatot**:
   - Állítsa a transzport típusát „Streamable HTTP” értékre
   - Állítsa be az URL-t a futó szerver MCP-végpontjára: `http://127.0.0.1:8080/mcp`
   - Kattintson a „Connect” gombra

4. **Az eszközök használata**:
   - Az elérhető számológépműveletek megtekintéséhez kattintson a „List Tools” gombra
   - Válasszon ki egy eszközt, majd egy művelet végrehajtásához kattintson a „Run Tool” gombra

Az alábbi, Inspector v0.10.2-ből származó korábbi képernyőkép csak egy `divide`
eredményt szemléltet. Az SSE-transzport és az `/sse` URL nem a fent ismertetett jelenlegi beállítás része.

![A régebbi Inspector képernyőképe: az 1 osztása 2-vel, sikeres 0,50-es eredménnyel.](../../../../../../translated_images/hu/tool.c75a0b2380efcf1a.webp)

Az aktuális protokoll parancssori, determinisztikus ellenőrzéséhez adja meg kifejezetten a protokoll korszakát:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

Az eszköz a következőt adja vissza: `5.00 + 3.00 = 8.00`. Az alkalmi Inspector-célpontok egyébként
alapértelmezés szerint a régebbi protokollkorszakot használják.

### A Docker használata

A projekt konténeres telepítéshez Dockerfile-t is tartalmaz:

1. **A Docker-lemezkép összeállítása**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **A Docker-konténer futtatása**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

Ez a következőket végzi el:
- Többlépcsős Docker-lemezképet épít Maven 3.9.16 és Eclipse Temurin 25 használatával
- Optimalizált konténerlemezképet hoz létre
- A szolgáltatást elérhetővé teszi a 8080-as porton
- Elindítja a konténeren belül az MCP-számológépszolgáltatást

A szolgáltatás a következő címen érhető el: `http://localhost:8080` a konténer elindítása után.
`SERVER_ADDRESS` lehetővé teszi a konténerportok továbbítását; a közzétett gazdagépport
továbbra is csak loopbacken érhető el. Nem helyi telepítés előtt tekintse át az engedélyezési listákat és a hitelesítést.
A konténer futtatása elkülönül a Maven-tesztektől.

## Hibaelhárítás

### Gyakori problémák a modellkapcsolattal

1. **Hitelesítési hibák**: Ellenőrizze, hogy a `AZURE_OPENAI_API_KEY` a következőhöz tartozik-e:
   az erőforráshoz, amelyet a `AZURE_OPENAI_ENDPOINT`.
2. **A telepítés nem található**: Ellenőrizze, hogy a `AZURE_OPENAI_DEPLOYMENT` pontosan megegyezik-e
   a Microsoft Foundryban megadott telepítési névvel.
3. **Sebességkorlátozás**: Ellenőrizze a telepítés kvótáját, és próbálkozzon újra a szolgáltatás által
   visszaadott időköz letelte után.
4. **A számológéphez való csatlakozás visszautasítva**: Ellenőrizze, hogy a szerver a következő porton fut-e:
   8080. A LangChain4j-kliens ezt használja: `localhost`, míg a szerver ezen figyel:
   IPv4 loopback-cím (`127.0.0.1`). Ha a `localhost` a gépén IPv6-címre oldódik fel, a Maven-kliens indítása előtt állítsa be a Javát úgy, hogy az IPv4-et részesítse előnyben:
   POSIX-rendszerhéjban használja a következőt:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   A következő
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` helyett.

További segítségért tekintse meg a
[LangChain4j dokumentációját](https://github.com/langchain4j/langchain4j) és a
[Microsoft Foundry dokumentációját](https://learn.microsoft.com/azure/ai-foundry/).

## Ellenőrizze, mit tanult

Szükséges-e élő modelltelepítés ahhoz, hogy a helyi teszt sikeres legyen? Nem. A Maven-tesztek
helyi tesztadatokat használnak; az élő modellhívásokhoz külön hitelesítő adatokra és telepítésre van szükség.

## Összefoglalás

A számológép helyi Streamable HTTP-kapcsolaton keresztül tesz elérhetővé aritmetikai eszközöket. Az offline
tesztek az MCP-szolgáltatást az opcionális modellklienstől elkülönítve vizsgálják.

## Hogyan tovább?

Folytassa ezzel: [az első kliens](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->