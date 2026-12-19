# Alapvető MCP-számológépszolgáltatás

> [!NOTE]
> Ez a lecke a [2026-07-28-as MCP-specifikációra összpontosít](https://modelcontextprotocol.io/specification/2026-07-28).
> A Spring Boot 4.1.2, a Spring AI 2.1.0, az MCP Java SDK 2.2.0 és a Java 25 LTS verziót használja.
> A `MODERN` szállítási mód független POST-kéréseket szolgál ki ezen a címen `/mcp`.

Ez a szolgáltatás alapvető számológép-műveleteket biztosít a Model Context Protocolon keresztül (MCP) a Spring Boot és a WebFlux Streamable HTTP átviteli módjának használatával. Egyszerű példaként szolgál az MCP-megvalósításokat tanuló kezdők számára.

## Amit megtanulsz

Hozzon létre egy helyi HTTP-kiszolgálót, és fedezze fel vagy hívja meg annak számológépes eszközeit.

További információkért lásd az [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) referencia dokumentációt.


## Használja a szolgáltatást

A szolgáltatás az MCP-protokollon keresztül a következő eszközöket teszi elérhetővé:

- `add(a, b)`: Két szám összeadása
- `subtract(a, b)`: A második szám kivonása az elsőből
- `multiply(a, b)`: Két szám összeszorzása
- `divide(a, b)`: Az első szám elosztása a másodikkal (nullaellenőrzéssel)
- `power(base, exponent)`: Egy szám hatványának kiszámítása
- `squareRoot(number)`: A négyzetgyök kiszámítása (negatív szám ellenőrzésével)
- `modulus(a, b)`: Az osztás maradékának kiszámítása
- `absolute(number)`: Az abszolút érték kiszámítása
- `help()`: Az elérhető számológépműveletek felsorolása

## Előfeltételek

- Java 25 LTS (JDK), például [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2). A mellékelt Maven wrapper letölti a Maven 3.9.16-os verzióját.
- [Node.js 26.14.0 LTS](https://nodejs.org/) a `npx`, a szerver teszteléséhez
  az MCP Inspectorral.

Az alábbi parancsokat ebből a könyvtárból futtasd.

## Függőségek

A projekthez a következő főbb függőségek szükségesek:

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

A szállítás kiválasztása itt történik `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

A kiszolgáló a következő címhez kötődik `127.0.0.1`. Az SDK fejlécellenőrzője csak visszacsatolási
Host és Origin értékeket engedélyez. Nem igényel munkamenetet vagy inicializálási
kézfogást: minden kérés tartalmazza a saját verzióját és képességeit.
Ez a helyi példa nem hitelesíti a hívókat; ne tedd nyilvánosan elérhetővé.

## A projekt összeállítása

A projekt összeállítása a Maven wrapper használatával:

```bash
./mvnw clean verify
```

Windows rendszeren használja `.\mvnw.cmd clean verify`. A tesztek egy véletlenszerű helyi portot indítanak el,
a hivatalos SDK-klienssel felderítik és meghívják mind a kilenc eszközt, és ellenőrzik
a vezetékszintű eredménytípusokat, a gyorsítótárazási szabályzatot, a verzióeltérést és az Origin elutasítását.

## A szerver futtatása

### Java használata

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

A szerver ezen a címen figyel: `127.0.0.1:8080`. Hagyd futni, amíg teszteled,
mert az Inspector HTTP-n keresztül csatlakozik hozzá. Ellenőrizd a következő paranccsal:
`curl http://127.0.0.1:8080/health`; a válasz tartalmazza `"status":"UP"`.

### Az MCP Inspector használata

Az MCP Inspector egy hasznos eszköz az MCP szolgáltatásokkal való interakcióhoz. Ennek a számológép szolgáltatásnak a használatához:

1. **Telepítse és indítsa el az MCP Inspectort** egy új terminálablakban:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Nyissa meg a webes felületet** az alkalmazás által megjelenített URL-re kattintva (általában http://localhost:6274)

3. **A kapcsolat konfigurálása**:
   - Állítsa a transzport típusát „Streamable HTTP” értékre
   - Állítsa be az URL-t a futó szerver MCP-végpontjára:
     `http://127.0.0.1:8080/mcp`
   - Kattintson a „Connect” gombra

4. **Az eszközök használata**:
   - Kattintson a „List Tools” gombra az elérhető számológépműveletek megtekintéséhez
   - Válasszon ki egy eszközt, majd kattintson a „Run Tool” gombra egy művelet végrehajtásához

Ez a régi Inspector 0.10.2-es kép egy eszközhívást szemléltet. Az
elavult HTTP+SSE átvitelt mutatja, nem a fenti aktuális kapcsolati beállításokat.

![A korábbi Inspector az osztás bemeneteivel és a sikeres, 0,50-es eredménnyel.](../../../../../../translated_images/hu/tool.40e180a7b0d0fe20.webp)

### Az MCP Inspectort CLI-módban használd

A szerver futása közben a parancssorból is tesztelheted:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

A `add` eredmény szövege: `5.00 + 3.00 = 8.00`. Az
Inspector kimenetének egyéb mezői eltérhetnek.

Adja meg `--protocol-era modern` kifejezetten: az alkalmi Inspector-célpontok különben
alapértelmezés szerint a régebbi protokollkorszakot használják. Az Inspector normalizálja a CLI-kimenetét; a
nyers szerverválasz is tartalmazza `resultType: "complete"`, amelyet az
automatizált wire-tesztek is lefednek.

## Hibaelhárítás

Ha a kliens nem tud csatlakozni, ellenőrizze, hogy fut-e a szerver a 8080-as porton.
Ha a rögzített Inspector-csomag nem található az npm-regiszterben, használja a
[forrásból történő összeállításra vonatkozó útmutatót](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
a kizárólag CLI-alapú alternatívához.

## Ellenőrizd a tudásodat

Miért kell futva tartani a Java-kiszolgálót az Inspector használatakor? Az Inspector a
kiszolgáló meglévő HTTP-végpontjához csatlakozik, ahelyett hogy elindítaná a kiszolgálót.

## Összefoglaló

A helyi szerver Streamable HTTP-n keresztül teszi elérhetővé a számológép-eszközöket.

## Mi következik?

Folytassa az [első ügyfelével](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->