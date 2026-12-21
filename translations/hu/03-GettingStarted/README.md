# Kezdés

Ez a lecke a [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Építsd meg az első MCP-kiszolgálódat](../../../translated_images/hu/04.0ea920069efd979a.webp)](https://youtu.be/sNDZO9N4m9Y)

_(Kattints a fenti képre a leckéhez tartozó videó megtekintéséhez)_

## Tanulási útvonalad

Először végezd el az [Alapfogalmak](../01-CoreConcepts/README.md). Ezután kövesd az alábbi
leckéket sorrendben. Egy **kiszolgáló** eszközöket vagy adatokat tesz elérhetővé; egy **kliens** csatlakozik hozzá
Egy nagy nyelvi modell (LLM) az első két leckéhez nem szükséges.
A Stdio a szabványos bemenetet és kimenetet jelenti: azokat az adatfolyamokat, amelyeket a gazdagép használ az adatok cseréjére
egy helyi kiszolgálófolyamattal.

1. [Építsd meg az első kiszolgálódat](01-first-server/README.md).
2. [Hozz létre egy klienst](02-client/README.md).
3. [Adj LLM-et a kliensedhez](03-llm-client/README.md).
4. [Használj kiszolgálót a Visual Studio Code-ban](04-vscode/README.md).
5. [Használd a helyi stdio-átvitelt](05-stdio-server/README.md).
6. [Használd a Streamable HTTP-t](06-http-streaming/README.md).
7. [Vizsgálj meg és hibakeress egy kiszolgálót](13-mcp-inspector/README.md).

Ezután tanulmányozd a [MCP-biztonságot](../02-Security/README.md), majd
[az egyszerű hitelesítést](11-simple-auth/README.md),
[az OAuthot](../05-AdvancedTopics/mcp-oauth2-demo/README.md)és a
[Microsoft Entra biztonságát](../05-AdvancedTopics/mcp-security-entra/README.md).
Térj vissza ide a [teszteléshez](08-testing/README.md) és az
[üzembe helyezéshez](09-deployment/README.md), majd folytasd a
[gyakorlati megvalósítással](../04-PracticalImplementation/README.md).

### Opcionális útvonalak

Fedezd fel a [Microsoft Foundry Toolkitet](07-aitk/README.md) vagy
[más MCP-gazdagépeket](12-mcp-hosts/README.md) miután már tudsz helyi kiszolgálót futtatni.
Az alapvető tanulási útvonal után próbáld ki a [kiszolgálók haladó használatát](10-advanced/README.md),
[az állapot nélküli kéréseket és az explicit kezelőket](17-stateless-core/README.md),
[a több oda-vissza fordulós felhasználói bevitelt](18-multi-round-trip/README.md) (beleértve az
URL-módot: kérdezz a böngészőben a hitelesítő adatok felfedése nélkül),
[feliratkozásokat és a változási eseményeket](19-subscriptions/README.md),
[egy November peer migrálását, és annak bizonyítását, hogy melyik protokoll futott](20-migrate-legacy-peer/README.md)vagy az
[MCP Apps alkalmazásokat](15-mcp-apps/README.md). Ezek túlmutatnak a kezdő szintű tanulási útvonalon.

Az önálló Sampling-bemutatók eltávolításra kerültek. Nézd meg,
[hová került a 3.14. lecke](14-sampling/README.md): a 3.18-ban kérdezz meg egy felhasználót, vagy hívd meg
közvetlenül a modellt az 5.6-ban.

**Opcionális – felhő szükséges:** [Mi az a Foundry Toolbox?](16-foundry-toolbox/README.md)
felsorolja a Microsoft Foundry-eszköztárban található eszközöket. Azure- (fizetős erőforrásokat)
igényel, ezért nem része az ingyenes kezdő tanulási útvonalnak.

A Model Context Protocol (MCP) egy nyílt protokoll, amely szabványosítja, hogyan biztosítanak az alkalmazások kontextust az LLM-eknek. Gondolj az MCP-re úgy, mint az AI-alkalmazások USB-C-portjára: szabványos módot biztosít az AI-modellek különböző adatforrásokhoz és eszközökhöz való csatlakoztatására.

## Tanulási célok

A lecke végére képes leszel:

- fejlesztői környezeteket beállítani MCP-hez C#, Java, Python, TypeScript és JavaScript nyelven
- alapvető, egyéni funkciókkal rendelkező MCP-kiszolgálókat építeni és üzembe helyezni (erőforrások, promptok és eszközök)
- MCP-kiszolgálókhoz csatlakozó gazdaalkalmazásokat létrehozni
- MCP-megvalósításokat tesztelni és hibakeresni
- megérteni a gyakori beállítási problémákat és azok megoldásait
- MCP-megvalósításaidat népszerű LLM-szolgáltatásokhoz csatlakoztatni

## Az MCP-környezet beállítása

Mielőtt elkezdenéd az MCP használatát, fontos előkészítened a fejlesztői környezetedet, és megértened az alapvető munkafolyamatot. Ez a szakasz végigvezet a kezdeti beállítás lépésein, hogy zökkenőmentesen vághass bele az MCP használatába.

### Előfeltételek

Mielőtt belevágnál az MCP-fejlesztésbe, győződj meg róla, hogy rendelkezel a következőkkel:

- **Fejlesztői környezet**: A választott nyelvhez (C#, Java, Python, TypeScript vagy JavaScript)
- **IDE// szerkesztő**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm vagy bármely korszerű kódszerkesztő
- **Csomagkezelők**: NuGet, Maven/Gradle, pip vagy npm/yarn
- **API-kulcsok**: Csak olyan példákhoz, amelyek külső AI-szolgáltatást hívnak; az első
  helyi kiszolgálóhoz és klienshez nincs szükség ilyenre. Ne tedd a kulcsokat verziókezelésbe.


### Hivatalos SDK-k

A következő fejezetekben Python, TypeScript,
Java és .NET használatával készült megoldásokat láthatsz. Íme a hivatalos SDK-k.

Az MCP SDK-támogatása `2026-07-28` nyelvenként, egymástól függetlenül válik elérhetővé.
Példa futtatása előtt ellenőrizd a csomag verzióját és az SDK kiadási megjegyzéseit
a támogatott protokollverziókért. Lásd a
[hivatalos SDK-listát](https://modelcontextprotocol.io/docs/sdk):
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - A Microsofttal együttműködésben karbantartva
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - A Spring AI-jal együttműködésben karbantartva
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - A hivatalos TypeScript-megvalósítás
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - A hivatalos Python-megvalósítás (`MCPServer`, amelyet `FastMCP` az SDK 2.x előtti verzióiban)
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - A hivatalos Kotlin-megvalósítás
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - A Loopwork AI-jal együttműködésben karbantartva
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - A hivatalos Rust-megvalósítás
- [Go SDK](https://github.com/modelcontextprotocol/go-sdk) - A hivatalos Go-megvalósítás

## Ellenőrizd, mit tanultál

1. Mi a különbség egy MCP-kliens és egy MCP-kiszolgáló között?
2. Melyik átviteli mód indít helyi kiszolgálót alfolyamatként?
3. Mit érdemes tanulmányoznod, mielőtt más felhasználók számára is elérhetővé teszel egy kiszolgálót?

Az MCP-kliens egy kiszolgálóhoz csatlakozik, amely olyan képességeket tesz elérhetővé, mint például az eszközök.
A stdio-átvitel helyi alfolyamatot használ. Mielőtt
mások számára elérhetővé tennél egy kiszolgálót, tanulmányozd a biztonsági szakaszt.

## Legfontosabb tudnivalók

- Az MCP-fejlesztői környezet beállítása egyszerű a nyelvspecifikus SDK-kkal
- Az MCP-kiszolgálók építése során egyértelmű sémájú eszközöket hozunk létre és regisztrálunk
- Az MCP-kliensek kiszolgálókhoz és modellekhez csatlakoznak a kibővített képességek kihasználásához
- A tesztelés és a hibakeresés elengedhetetlen a megbízható MCP-megvalósításokhoz
- Az üzembe helyezési lehetőségek a helyi fejlesztéstől a felhőalapú megoldásokig terjednek

## Gyakorlás

Olyan mintapéldáink vannak, amelyek kiegészítik az ebben a szakaszban található fejezetek gyakorlatait. Emellett minden fejezet saját feladatokat és beadandókat is tartalmaz.

- [Java-kalkulátor](./samples/java/calculator/README.md)
- [.NET-kalkulátor](./samples/csharp/README.md)
- [JavaScript-kalkulátor](./samples/javascript/README.md)
- [TypeScript-kalkulátor](./samples/typescript/README.md)
- [Python-kalkulátor](./samples/python/README.md)

## További források

- [Ügynökök építése a Model Context Protocol használatával az Azure-on](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Mi következik?

Kezdd az első leckével: [Az első MCP-kiszolgáló létrehozása](01-first-server/README.md)

Az Inspector után folytasd a biztonsági és tesztelési szakaszokkal a
[tanulási útvonaladon](#your-learning-path) mielőtt továbblépnél a 4. modulra.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->