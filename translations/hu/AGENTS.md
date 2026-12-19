# AGENTS.md

## A projekt áttekintése

**MCP for Beginners** nyílt forráskódú oktatási tananyag a Model Context Protocol elsajátításához (MCP) – az AI-modellek és kliensalkalmazások közötti interakciók szabványosított keretrendszere. Ez a tárház átfogó tananyagokat kínál gyakorlati kódpéldákkal, több programozási nyelven.

### Főbb technológiák

- **Programozási nyelvek**: C#, Java, JavaScript, TypeScript, Python, Rust
- **Keretrendszerek és SDK-k**: 
  - Moduláris MCP SDK (`@modelcontextprotocol/server`, `@modelcontextprotocol/client`)
  - Spring Boot (Java)
  - MCP Python SDK 2.x (`MCPServer`, korábbi nevén FastMCP) Pythonhoz
  - LangChain4j (Java)
- **Adatbázisok**: PostgreSQL pgvector-bővítménnyel
- **Felhőplatformok**: Azure (Container Apps, OpenAI, Content Safety, Application Insights)
- **Buildeszközök**: npm, Maven, pip, Cargo
- **Dokumentáció**: Markdown automatikus, többnyelvű fordítással (több mint 48 nyelv)

### Architektúra

- **13 tananyagegység (00-12)**: Szekvenciális tanulási út az alapoktól a haladó témákig
- **Gyakorlati laborok**: Gyakorlati feladatok teljes megoldáskóddal, több nyelven
- **Mintaprojektek**: Működő MCP-kiszolgáló- és kliensimplementációk
- **Fordítási rendszer**: Automatizált GitHub Actions-munkafolyamat a többnyelvű támogatáshoz
- **Képfájlok**: Központi képkönyvtár lefordított változatokkal

## Aktuális MCP-verziók

Ellenőrizve **2026-12-04 (UTC szerint)** az alábbi hivatalos források alapján. Ezek
migrációs célok, és nem jelentik azt, hogy minden példa már át lett migrálva.
A specifikáció kezdőlapja és a teljes közzétett kiadási előzmény egyaránt
azt jelzi, hogy **2026-07-28** a legújabb stabil verzió. Ne célozzon meg
tervezetet vagy kiadásra jelölt verziót.

| Összetevő | Célverzió | Protokolltámogatás vagy futtatókörnyezeti szabály | Hivatalos forrás |
|---|---|---|---|
| MCP-specifikáció | `2026-07-28` | Jelenlegi stabil verzió | [Specifikáció](https://modelcontextprotocol.io/specification/2026-07-28), [kiadások](https://github.com/modelcontextprotocol/modelcontextprotocol/releases), [változásnapló](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| Python SDK (`mcp`) | `2.3.0` | A jelenlegi `MCPServer` API-t használja, és ellenőrizze a célprotokollt | [Kiadás](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) |
| TypeScript/JavaScript SDK | `2.4.0` | Az új példákhoz a moduláris kliens-, kiszolgáló- és alapprogramcsomagokat használja; ne használja az örökölt adaptert | [Kiadás](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| TypeScript/JavaScript Node adapter | `2.1.2` | Az adaptereknek saját verziózási sorozatuk van | [SDK-csomagverziók](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| C# SDK (`ModelContextProtocol`) | `2.4.1` | Ellenőrizze a modern felderítést és a kérésenkénti egyeztetést, ne csak a csomag verzióját; a 2.4.1 (2026-12-04) javítja a megjegyzésekkel ellátott tartalom szerializálását, null értékű felhasználói tulajdonságokat ír ki, és kijavítja a mintavételezésben előforduló dupla base64-kódolást; a Tasks-bővítmény külön `ModelContextProtocol.Extensions.Tasks` 2.4.1-es csomag (pontos verziójú függőség) | [Kiadás](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1) |
| Java SDK | `2.2.0` | Használja a `io.modelcontextprotocol.modern`; az örökölt API nem célverzió | [Kiadás](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) |
| Spring AI | `2.1.0` | Válassza ki `MODERN` kifejezetten; egy örökölt alapértelmezés nem bizonyítja a megfelelőséget | [Kiadás](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) |
| Rust SDK (`rmcp`) | `3.12.1` | Az API migrálása után ellenőrizze a célprotokoll szerinti működést | [Kiadás](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1) |
| Go SDK, ha a helyettesítő Go-t igényel | `1.9.0` | Támogatja a célverziót; ne adjon hozzá újabb nyelvet, ha azt nem indokolja az adott lecke | [Kiadás](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0) |
| MCP Inspector | `2.18.0` | Ezt a stabil kiadást használja, ne egy régebbi, csomagtükörről származó alapértelmezést | [Kiadás](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0) |
| Upstream megfelelőségi tesztcsomag | `0.2.0-alpha.12` (commit `c37eec888e1c6ff140af79987a40008548b7cc5f`) | Rögzítve itt: [`.github/workflows/conformance.yml`](../../.github/workflows/conformance.yml). A várt hibák alapállapotként rögzítve vannak a következőben: [`.github/conformance/canonical-expected-failures.yml`](../../.github/conformance/canonical-expected-failures.yml). Egy előzetes kiadáshoz rögzített `latest` címke (`0.1.16`) megelőzi a `2026-07-28` verziót, és nincs hozzá követelménykészlet. Rögzítsen újra egy stabil kiadást, amikor már lefedett `2026-07-28` | [Megfelelőségi tárház](https://github.com/modelcontextprotocol/conformance) |
| Node.js | `26.14.0` | A legújabb LTS-kiadás ellenőrizve; használja ugyanezt a célverziót a példák útmutatóiban és a CI-ben | [Kiadásjegyzék](https://nodejs.org/dist/index.json) |
| .NET SDK / futtatókörnyezet | `10.0.404` / `10.0.15` | Jelenlegi aktív LTS-csatorna; célverzió: `net10.0` | [Kiadási metaadatok](https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json) |
| Java | `25.0.5.1+2` (Temurin) | A legújabb LTS Java-verziócsalád a 25-ös | [LTS-verziócsaládok](https://api.adoptium.net/v3/info/available_releases), [kiadás](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2) |
| Python | `3.13.17` | A minták reprodukálható ellenőrzéséhez kiválasztott, támogatott CPython-kiadás; nem állítjuk, hogy a 3.13 a legújabb alverzió | [Windows-kiadások](https://www.python.org/downloads/windows/), [kiadás](https://www.python.org/downloads/release/python-31317/) |
| Rust | `1.100.1` | A jelenlegi stabil fordító ellenőrizve | [Stabil csatorna jegyzéke](https://static.rust-lang.org/dist/channel-rust-stable.toml) |

Minden aktuális lecke és mintaprojekt README-fájljának tartalmaznia kell a következőt:

> Ez a lecke a következő verziót célozza: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Használja a [verzió változásnaplóját](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
migrációs ellenőrzőlistaként. Az SDK frissítése önmagában nem elegendő: tesztelje
`server/discover`a kérések metaadatait, `resultType`a verzióhibákat és minden olyan
funkciót, amelyet a minta elérhetővé tesz. Frissítse vagy cserélje le a mintákat ahelyett, hogy
az örökölt protokollviselkedést aktuálisként mutatná be. Tegye láthatóvá az elkerülhetetlen akadályokat, és
jelölje a nem futtatott ellenőrzéseket ezzel: **ELLENŐRIZETLEN** és adja meg az okát.

Az MCP Inspectorban sikeres hívás, a csomagok sikeres visszaállítása és egy
upstream megfelelőségi teszteset sikeres teljesítése három különböző kérdésre ad választ: „válaszol ez a partner erre a hívásra?”, „feloldhatók ezek a csomagok?” és „megfelel ez az implementáció az adott teszteset ellenőrzéseinek?”. Ne mutassa be az egyiket a másik bizonyítékaként.
feloldhatók ezek a csomagok?” és „megfelel ez az implementáció az adott teszteset ellenőrzéseinek?”. Ne mutassa be az egyiket a másik bizonyítékaként.
az adott teszteset ellenőrzéseinek?”. Ne mutassa be az egyiket a másik bizonyítékaként.
a másik bizonyítékaként.

**Auditelőzmények:** A korábbi, dátummal ellátott auditok és hiányelemzések nyomon követhetőség céljából továbbra is elérhetők az előzményekben.
Ha egy újabb audit vagy ez a táblázat eltér egy régebbitől, az újabb, dátummal ellátott forrás az irányadó.
Ezt egyértelműen jelezze, amikor frissít egy olyan oldalt, amely régebbi auditra hivatkozik, ahelyett hogy törölné a korábbi feljegyzést.
a korábbi feljegyzést.

## Beállítási parancsok

Ez a tárház elsősorban dokumentációt tartalmaz. A beállítások nagy része az egyes mintaprojektekben és laborfeladatokban történik.

### A tárház beállítása

```bash
# Clone the repository
git clone https://github.com/microsoft/mcp-for-beginners.git
cd mcp-for-beginners
```

### Munka a mintaprojektekkel

A mintaprojektek itt találhatók:
- `03-GettingStarted/samples/` - Nyelvspecifikus példák
- `03-GettingStarted/01-first-server/solution/` - Első kiszolgálóimplementációk
- `03-GettingStarted/02-client/solution/` - Kliensimplementációk
- `11-MCPServerHandsOnLabs/` - Átfogó adatbázis-integrációs laborfeladatok

Minden mintaprojekt saját beállítási útmutatót tartalmaz:

#### TypeScript/JavaScript-projektek
```bash
cd <project-directory>
npm install
npm start
```

#### Python-projektek
```bash
cd <project-directory>
pip install -r requirements.txt
# or
pip install -e .
python main.py
```

#### Java-projektek
```bash
cd <project-directory>
mvn clean install
mvn spring-boot:run
```

## Fejlesztési munkafolyamat

### Felkészülés az MCP 7-28 verziójára

#### A tárház felkészültségének ellenőrzőlistája

- [x] **Az új közreműködők tájékoztatása**: Ez a fájl meghatározza a tárház célját,
  felépítését, a közreműködés szabályait és a minták beállítási útvonalait.
- [x] **Build-,/teszt-/és lintparancsok pontos kapcsolókkal**:
  - A tárház dokumentációjának lintellenőrzése:
    `npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"`
  - A tárház dokumentációjára mutató hivatkozások mintáinak auditja:
    `find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"`
  - TypeScript-minták ellenőrzése:
    `cd 03-GettingStarted/samples/typescript && npm ci && npm test && npm run build`
  - Python-minták ellenőrzése:
    `cd 03-GettingStarted/samples/python && python -m pip install -r requirements.txt "pytest>=9.2.0,<10" && python -m pytest -q`
  - Java-minták ellenőrzése:
    `cd 03-GettingStarted/samples/java/calculator && mvn -B -ntp test verify`
- [x] **Egy valósághű munkafolyamat, amely MCP-eszközzé alakítható**:
  `validate_curriculum_change`
- [x] **A bemenetek/és a kimenetek egyértelműek** (lásd az alábbi specifikációt).
- [x] **Az engedélyek és a hibamódok dokumentálva vannak** (lásd az alábbi specifikációt).
- [x] **A CI-beli tesztelhetőség egyértelműen meghatározott** (determinista parancsokkal, egyértelmű
  kilépési kódokkal és géppel olvasható kimenetekkel).

#### Javasolt MCP-eszköz-munkafolyamat: `validate_curriculum_change`

##### Cél

A tananyag dokumentációs módosításainak és reprezentatív mintakódjainak ellenőrzése
a beolvasztás előtti állapotfelméréshez.

##### Bemenetek

- `changed_paths: string[]` (kötelező) - a PR-ben módosított relatív útvonalak.
- `run_docs_lint: boolean` (alapértelmezett `true`)
- `run_links_audit: boolean` (alapértelmezett `true`)
- `run_samples: { typescript?: boolean, python?: boolean, java?: boolean }`
  (alapértelmezés szerint az összes `false`)

##### Kimenetek

- `status: "ok" | "failed"`
- `checks: Array<{ name: string, command: string, exit_code: number,
  summary: string }>`
- `artifacts: Array<{ type: "log" | "report", path: string }>`
- `failed_checks: string[]`

##### Engedélyek

- A munkaterület fájljainak olvasása és az eszköz által létrehozott fájlok írása (például lint-
  jelentések, tesztnaplók) csak; írás nem engedélyezett a következőbe: `translations/` vagy
  `translated_images/`.
- Helyi rendszerhéj-parancsok végrehajtása.
- Hálózati hozzáférés csak opcionálisan, a csomagok visszaállításához (`npm ci`,
  `python -m pip install`, `mvn` függőségek feloldása).
- Nincs engedély a következőkre: feltöltés, beolvasztás vagy módosítás `translations/` vagy
  `translated_images/`.

##### Hibamódok

- `E_NO_INPUT_PATHS`: `changed_paths` üres.
- `E_INVALID_PATH`: a bemeneti útvonal kilép a tárház gyökérkönyvtárából.
- `E_LINT_FAILED`: a Markdown-lint nem nulla kilépési kóddal zárul.
- `E_LINK_AUDIT_FAILED`: a hivatkozásaudit-parancs nem nulla kilépési kóddal zárul.
- `E_SAMPLE_TEST_FAILED`: a mintaprojekt tesztje vagy/buildje nem nulla kilépési kóddal zárul.
- `E_TIMEOUT`: a parancs túllépte a beállított időkorlátot.

##### Ajánlott CI-szerződés

Az ellenőrzés automatizálásához állítson be olyan CI-feladatot, amely:

- Olyan pull requestek esetén indul, amelyek a következőket érintik: `*.md`, mintakód vagy ez a fájl.
- Lefuttatja a fent felsorolt pontos parancsokat.
- Naplókat ment el műtermékként.
- Bármely nem nulla kilépési kód esetén sikertelennek jelöli a feladatot.

#### Ha MCP-kiszolgálót tesz közzé ebből a tárházból

- [ ] Olvassa el az MCP végleges `2026-07-28` változásnaplóját:
  <https://modelcontextprotocol.io/specification/2026-07-28/changelog>
- [ ] Ellenőrizze, hogy a kiválasztott SDK-kiadás támogatja-e az MCP-t `2026-07-28`:
  <https://modelcontextprotocol.io/docs/sdk>
- [ ] Távolítsa el a munkamenetekkel és a kézfogással kapcsolatos feltételezéseket; kezeljen minden kérést
  önállóként:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle>
- [ ] Küldje el a `Mcp-Method` és `Mcp-Name` fejléceket nyers HTTP-kérésekhez:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http>
- [ ] Hiányzó erőforrás esetén adjon vissza Invalid Params választ. (`-32602`) a hiányzó erőforrás esetén.
- [ ] Migrálja az elavult Roots, Sampling, Logging és Dynamic Client Registration funkciókat:
  Regisztráció:
  <https://modelcontextprotocol.io/specification/2026-07-28/deprecated>
- [ ] A korábbi kísérleti központi API helyett használja a Tasks-bővítményt:
  <https://modelcontextprotocol.io/extensions/tasks>
- [ ] Tekintse át az OAuth és az OpenID Connect megerősített biztonsági beállításainak engedélyezését:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>

### A dokumentáció felépítése

- **00–12. modul**: A tananyag alapvető tartalma, egymásra épülő sorrendben (a 12. modul `12-tooling`)
- **fordítások/**: Nyelvspecifikus változatok (automatikusan generált, közvetlenül ne szerkessze)
- **translated_images/**: Lokalizált képfájl-változatok (automatikusan generált)
- **images/**: Forrásképek és diagramok

### Dokumentációs módosítások készítése

1. Csak a gyökér modulkönyvtáraiban található angol nyelvű Markdown-fájlokat szerkessze (00-12)
2. Frissítse a képeket a `images/` könyvtárban, ha szükséges
3. A co-op-translator GitHub Action automatikusan elkészíti a fordításokat
4. A fordítások a main ágra történő feltöltéskor újragenerálódnak

### Munka a fordításokkal

- **Automatikus fordítás**: A GitHub Actions-munkafolyamat kezeli az összes fordítást
- **NE szerkessze kézzel a** fájlokat a `translations/` könyvtárban
- A fordítási metaadatok minden lefordított fájlba be vannak ágyazva
- Támogatott nyelvek: több mint 48 nyelv, köztük arab, kínai, francia, német, hindi, japán, koreai, portugál, orosz, spanyol és még sok más

## Tesztelési útmutató

### Dokumentáció ellenőrzése

Mivel ez elsősorban dokumentációs tárház, a tesztelés a következőkre összpontosít:

1. **Hivatkozásminták auditja**: Markdown-hivatkozások listázása felülvizsgálatra

   ```bash
   # List Markdown links (pattern audit)
   find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"
   ```

2. **Kódpéldák ellenőrzése**: Ellenőrizze, hogy a kódpéldák lefordulnak-e/futtassa a

   ```bash
   # Navigate to specific sample and run its tests
   cd 03-GettingStarted/samples/typescript
   npm install && npm test
   ```

3. **Markdown-lintelés**: A formázás következetességének ellenőrzése

   ```bash
   # Use markdownlint if needed
   npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"
   ```

### Mintaprojektek tesztelése

Minden nyelvspecifikus mintaprojekt saját tesztelési módszert tartalmaz

#### TypeScript/JavaScript
```bash
npm test
npm run build
```

#### Python
```bash
pytest
python -m pytest tests/
```

#### Java
```bash
mvn test
mvn verify
```

## Kódstílus-útmutató

### Dokumentációs stílus

- Használj világos, kezdők számára is érthető nyelvezetet
- Ahol lehetséges, adj meg kódpéldákat több programozási nyelven
- Kövesd a Markdown bevált gyakorlatait:
  - Használj ATX-stílusú címsorokat (`#` szintaxis)
  - Használj nyelvazonosítóval ellátott, körülhatárolt kódblokkokat
  - A képekhez adj leíró alternatív szöveget
  - Tartsd észszerű keretek között a sorok hosszát (Nincs szigorú korlát, de légy észszerű)

### Kódminták stílusa

#### TypeScript/JavaScript
- Használj ES-modulokat (`import`/`export`)
- Kövesd a TypeScript szigorú módjára vonatkozó konvenciókat
- Adj meg típusannotációkat
- A célplatform az ES2022

#### Python
- Kövesd a PEP 8 stílusirányelveit
- Használj típusjelzéseket, ahol indokolt
- Írj docstringeket a függvényekhez és osztályokhoz
- Használj modern Python-funkciókat (3.10 vagy újabb, ez a támogatott minimum a `mcp` SDK-ban)

#### Java
- Kövesd a Spring Boot konvencióit
- Használd ki a Java 21 funkcióit
- Kövesd a Maven-projektek szabványos struktúráját
- Írj Javadoc-megjegyzéseket

### Fájlok rendszerezése

```
<module-number>-<ModuleName>/
├── README.md              # Main module content
├── samples/               # Code examples (if applicable)
│   ├── typescript/
│   ├── python/
│   ├── java/
│   └── ...
└── solution/              # Complete working solutions
    └── <language>/
```

## Build és üzembe helyezés

### Dokumentáció üzembe helyezése

A repository a GitHub Pages szolgáltatást vagy hasonlót használja a dokumentáció tárolására (ha alkalmazható). A fő ágon végrehajtott módosítások elindítják a következőket:

1. Fordítási munkafolyamat (`.github/workflows/co-op-translator.yml`)
2. Az összes angol nyelvű Markdown-fájl automatikus fordítása
3. A képek lokalizálása szükség szerint

### Nincs szükség buildfolyamatra

Ez a repository elsősorban Markdown-dokumentációt tartalmaz. Az alaptanterv tartalmához nincs szükség fordítási vagy buildlépésre.

### Mintaprojektek üzembe helyezése

Az egyes mintaprojektek tartalmazhatnak üzembe helyezési útmutatót:
- Lásd `03-GettingStarted/09-deployment/` az MCP-kiszolgáló üzembe helyezésére vonatkozó útmutatóért
- Példák az Azure Container Apps üzembe helyezésére itt: `11-MCPServerHandsOnLabs/`

## Közreműködési irányelvek

### A pull request folyamata

1. **Forkold és klónozd**: Forkold a repositoryt, majd klónozd a saját forkodat helyben
2. **Hozz létre egy ágat**: Használj leíró ágneveket (például: `fix/typo-module-3`, `add/python-example`)
3. **Végezd el a módosításokat**: Csak az angol nyelvű Markdown-fájlokat szerkeszd (ne a fordításokat)
4. **Tesztelj helyben**: Ellenőrizd, hogy a Markdown megfelelően jelenik-e meg
5. **Küldd be a PR-t**: Adj világos címet és leírást a PR-nek
6. **CLA**: Felszólítás esetén írd alá a Microsoft Contributor License Agreementet

### A PR címének formátuma

Használj világos, leíró címeket:
- `[Module XX] Brief description` modulspecifikus módosításokhoz
- `[Samples] Description` mintakód-módosításokhoz
- `[Docs] Description` általános dokumentációfrissítésekhez

### Mivel járulhatsz hozzá?

- Hibajavítások a dokumentációban vagy a kódmintákban
- Új kódpéldák további nyelveken
- A meglévő tartalmak pontosítása és továbbfejlesztése
- Új esettanulmányok vagy gyakorlati példák
- Jelentések a nem egyértelmű vagy hibás tartalmakról

### Mit NE tegyél

- Ne szerkeszd közvetlenül a következő fájlokat: `translations/` könyvtár
- Ne szerkeszd a következőt: `translated_images/` könyvtár
- Ne adj hozzá nagy bináris fájlokat előzetes egyeztetés nélkül
- Ne módosítsd egyeztetés nélkül a fordítási munkafolyamat fájljait

## További megjegyzések

### A repository karbantartása

- **Változásnapló**: Minden jelentős módosítást dokumentálunk itt: `changelog.md`
- **Tanulási útmutató**: Használd a következőt: `study_guide.md` a tanterv áttekintéséhez és a navigációhoz
- **Problémasablonok**: Hibajelentésekhez és funkciókérésekhez használd a GitHub-problémasablonokat
- **Magatartási kódex**: Minden közreműködőnek be kell tartania a Microsoft nyílt forráskódú projektekre vonatkozó magatartási kódexét

### Tanulási útvonal

A modulokat sorrendben végezd el (00-12) az optimális tanulás érdekében:
1. **00-02**: Alapok (Bevezetés, alapfogalmak, biztonság)
2. **03**: Első lépések gyakorlati megvalósítással
3. **04-05**: Gyakorlati megvalósítás és haladó témák
4. **06-10**: Közösség, bevált gyakorlatok és valós alkalmazások
5. **11**: Átfogó adatbázis-integrációs laborok (13 egymásra épülő labor)
6. **12**: Eszközök az MCP-fejlesztéshez

### Támogatási források

- **Dokumentáció**: https://modelcontextprotocol.io/
- **Specifikáció**: https://modelcontextprotocol.io/specification/2026-07-28/
- **Közösség és beszélgetések**: [Microsoft Foundry Discord](https://aka.ms/foundry/discord)
- **Kapcsolódó kurzusok**: A további Microsoft-tanulási útvonalakért lásd a README.md fájlt

### Gyakori hibaelhárítási kérdések

**K: Nem megy át a PR-em a fordításellenőrzésen**
V: Győződj meg arról, hogy csak a gyökérmodul-könyvtárakban található angol nyelvű Markdown-fájlokat szerkesztetted, nem pedig a lefordított változatokat.

**K: Hogyan adhatok hozzá új nyelvet??**
V: A nyelvi támogatást a co-op-translator munkafolyamat kezeli. Nyiss egy problémát az új nyelvek hozzáadásának megbeszéléséhez.

**K: Nem működnek a kódminták**
V: Győződj meg arról, hogy követted az adott minta README-fájljában található beállítási útmutatót. Ellenőrizd, hogy a függőségek megfelelő verziói vannak-e telepítve.

**K: Nem jelennek meg a képek**
V: Ellenőrizd, hogy a képútvonalak relatívak, és perjeleket használnak. A képeknek a következő könyvtárban vagy `images/` kell lenniük `translated_images/` a lokalizált verziók esetében.

### Teljesítménnyel kapcsolatos megfontolások

- A fordítási munkafolyamat végrehajtása több percet is igénybe vehet
- A nagy képeket beküldés előtt optimalizáld
- Tartsd a Markdown-fájlok témáját fókuszban, méretüket pedig észszerű keretek között
- A jobb hordozhatóság érdekében használj relatív hivatkozásokat

### Projektirányítás

Ez a projekt a Microsoft nyílt forráskódú gyakorlatát követi:
- MIT-licenc a kódhoz és a dokumentációhoz
- A Microsoft nyílt forráskódú projektekre vonatkozó magatartási kódexe
- A közreműködéshez CLA szükséges
- Biztonsági problémák: kövesd a SECURITY.md irányelveit
- Támogatás: segítségért lásd a SUPPORT.md fájlt

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->