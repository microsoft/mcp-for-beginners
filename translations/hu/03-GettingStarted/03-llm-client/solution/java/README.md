# Számológép LLM-kliens

> [!NOTE]
> Ez a lecke a [MCP 2026-07-28-as specifikációját](https://modelcontextprotocol.io/specification/2026-07-28).
> A LangChain4j 1.24.1-et és a Spring Boot 4.1.2-t használja. Az ügyfél kifejezetten a
> `2026-07-28`, így soha nem vált észrevétlenül vissza egy régi kézfogásra.
> Indítsd el az 1. fejezet szerverét a Spring AI 2.1.0 `MODERN` átviteli módjával.

Egy Java-alkalmazás, amely bemutatja, hogyan lehet a LangChain4j segítségével csatlakozni egy MCP-alapú (Model Context Protocol) számológép-szolgáltatáshoz a MiniMax OpenAI-kompatibilis API-n keresztül.
Az LLM egy nagy nyelvi modell. Az eszközdefiníció megmondja a modellnek, hogy mely
műveletek érhetők el, és milyen argumentumokat fogadnak el.

## Amit megtanulsz

Csatlakoztasson egy modellt egy kalkulátorszerverhez, és vizsgálja meg a válaszait.

## Előfeltételek

- Java 25 LTS (Temurin 25.0.5.1+2)
- Maven 3.9.16 (vagy használd a mellékelt Maven wrappert)
- Egy MiniMax API-kulcs
- A [számológépszerver](../../../01-first-server/solution/java/README.md)
  itt fut: `http://127.0.0.1:8080/mcp`

Parancsokat ebből a könyvtárból futtasson. A szolgáltató kérései költségekkel járhatnak.
A példapromptok és az eszközdefiníciók a MiniMaxhoz kerülnek; használjon
nem érzékeny példákat, ha módosítja őket.

Minden, modell által javasolt eszközhívásnál ellenőrizze a megjelenített nevet és argumentumokat.
Írja be `y` a jóváhagyásához; minden más válasz, illetve interaktív
konzol nélküli futtatás esetén elutasítja a hívást. A jóváhagyás nem bizonyítja, hogy az eszköz biztonságos.

## API-kulcs beszerzése

Ez az alkalmazás a MiniMax OpenAI-kompatibilis API-t használja. Kövesse az alábbi lépéseket a kulcs és az végpont megszerzéséhez:

### 1. Válasszon végpontot
1. Használja a `https://api.minimax.io/v1` című globális végpontot
2. Használja a `https://api.minimaxi.com/v1` című kínai végpontot

### 2. Hozzon létre API kulcsot
1. Hozzon létre MiniMax API kulcsot MiniMax fiókjából
2. Tartsa biztonságos helyen a kulcsot

### 3. Állítsa be a környezeti változókat

#### Windows rendszeren (Parancssor):
```cmd
set OPENAI_API_KEY=your_minimax_api_key_here
set OPENAI_BASE_URL=https://api.minimax.io/v1
set MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

#### Windows rendszeren (PowerShell):
```powershell
$env:OPENAI_API_KEY="your_minimax_api_key_here"
$env:OPENAI_BASE_URL="https://api.minimax.io/v1"
$env:MINIMAX_MODEL_ID="MiniMax-M3.1-Flash"
```

#### macOS/Linux rendszeren:
```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

## Beállítás és telepítés

1. **Klónozza a projektkönyvtárat, vagy lépjen be abba**

2. **Függőségek telepítése**:
   ```cmd
   mvnw clean install
   ```
   macOS-en/Linux:
   ```bash
   ./mvnw clean install
   ```
   Vagy ha a Maven globálisan telepítve van:
   ```cmd
   mvn clean install
   ```

3. **A környezeti változók beállítása** (lásd fent az „API-kulcs beszerzése” című részt)

4. **Az MCP Calculator Service elindítása**:
   A kliens előtt indítsa el a kapcsolódó számológépszervert. A Streamable HTTP
   végpontja `http://127.0.0.1:8080/mcp`.

## Az alkalmazás futtatása

Windows rendszeren:

```cmd
mvnw clean package
java -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

macOS-en/Linux:

```bash
./mvnw clean package
java -jar target/calculator-llm-client-0.0.1-SNAPSHOT.jar
```

## Az alkalmazás működése

Az alkalmazás három fő interakciót demonstrál a számológép szolgáltatással:

1. **Összeadás**: Kiszámolja 24.5 és 17.3 összegét
2. **Négyzetgyök**: Kiszámolja 144 négyzetgyökét
3. **Segítség**: Megjeleníti a rendelkezésre álló számológép funkciókat

## Várt kimenet

Sikeres futtatás esetén az alábbihoz hasonló kimenetet kell látnia:
A modell megfogalmazása és eszközválasztása eltérhet.

```text
The sum of 24.5 and 17.3 is 41.8.
The square root of 144 is 12.
The calculator service provides the following functions: add, subtract, multiply, divide, sqrt, power...
```

## Hibaelhárítás

### Gyakori problémák

1. **"OPENAI_API_KEY környezeti változó nincs beállítva"**
   - Állítsa be `OPENAI_API_KEY` ugyanabban a terminálban, amelyből futtatja az alkalmazást.
   - Ha új terminált nyit, állítsa be újra az alkalmazás futtatása előtt.

2. **Kapcsolat elutasítva: `127.0.0.1:8080`**
   - Győződjön meg róla, hogy az MCP kalkulátorszolgáltatás fut a 8080-as porton
   - Ellenőrizze, hogy egy másik szolgáltatás használja-e a 8080-as portot

3. **"Sikertelen hitelesítés"**
   - Ellenőrizze, hogy érvényes-e az API-kulcsa
   - Ellenőrizze, hogy `OPENAI_BASE_URL` megfelel-e annak a végpontnak, amelyet használni szeretett volna

4. **Maven-buildelési hibák**
   - Győződjön meg róla, hogy Java 25 LTS-t használ: `java -version`
   - Próbálja meg tisztítani a buildet: `mvnw clean`

### Hibakeresés

A hibakeresési naplózás engedélyezéséhez adja hozzá a következő JVM argumentumot a futtatáskor:
```cmd
java -Dlogging.level.dev.langchain4j=DEBUG -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

A naplók kérésadatokat tartalmazhatnak; használjon nem érzékeny példákat, és tekintse át őket
megosztás előtt.

## Konfiguráció

Az alkalmazás az alábbiak szerint van konfigurálva:

- Használja `MiniMax-M3.1-Flash` alapértelmezés szerint; állítsa be `MINIMAX_MODEL_ID=MiniMax-M3` a
  másik aktuális modellhez
- Őrizze meg a kifejezetten beállított örökölt vagy egyéni `MINIMAX_MODEL_ID` értékeket;
  az elérhetőség a végpontjától függ
- Kapcsolódjon ehhez `OPENAI_BASE_URL` ha be van állítva; ellenkező esetben használja `https://api.minimaxi.com/v1` ha `MINIMAX_REGION=cn_zh`, vagy `https://api.minimax.io/v1` alapértelmezés szerint
- Csatlakozzon az MCP-szolgáltatáshoz a következő címen: `http://127.0.0.1:8080/mcp` (Streamable HTTP)
- A kérésekhez 60 másodperces időtúllépést használjon

## Függőségek

A projekt kulcsfontosságú függőségei:
- **LangChain4j**: AI integrációhoz és eszközkezeléshez
- **LangChain4j MCP**: Model Context Protocol támogatáshoz
- **LangChain4j OpenAI hivatalos**: MiniMax OpenAI-kompatibilis API integrációhoz
- **Spring Boot**: Alkalmazáskerethez és függőség-injektáláshoz

## Tesztelés felhőhitelesítő adatok nélkül

Futtassa `mvn clean verify` a modellkérési tesztek helyi mockokkal történő végrehajtásához,
valamint egy aktuális protokollú MCP-fixture-tesztet, amely az éles kliens
gyárát teszteli. Nem történik MiniMax- vagy Azure-kérés. Az élő modellhívásokhoz az Ön
saját hitelesítő adataira van szükség, és ezeket az offline tesztcsomag nem igazolja.

## Licenc

Tekintse meg az adattár [licencét](../../../../../../LICENSE) további részletekért.

## Ellenőrizd, mennyire érted

Bizonyítja az offline teszt, hogy működnek a szolgáltatói hitelesítő adataid? Nem. Az éles hívások
saját hitelesítő adataidat és egy elérhető telepítést igényelnek.

## Összefoglaló

A kliens összekapcsol egy modellt az MCP-szerver által elérhetővé tett számológépes eszközökkel.

## Mi következik

Folytassa ezzel: [egy kiszolgáló használatával a VS Code-ban](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->