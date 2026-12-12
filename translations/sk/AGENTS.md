# AGENTS.md

## Prehľad projektu

**MCP pre začiatočníkov** je vzdelávací učebný plán s otvoreným zdrojovým kódom na osvojenie si protokolu Model Context Protocol (MCP) – štandardizovaný rámec na interakcie medzi modelmi umelej inteligencie a klientskymi aplikáciami. Toto úložisko poskytuje komplexné učebné materiály s praktickými príkladmi kódu vo viacerých programovacích jazykoch.

### Kľúčové technológie

- **Programovacie jazyky**: C#, Java, JavaScript, TypeScript, Python, Rust
- **Frameworky a súpravy SDK**: 
  - Modulárna súprava MCP SDK (`@modelcontextprotocol/server`, `@modelcontextprotocol/client`)
  - Spring Boot (Java)
  - MCP Python SDK 2.x (`MCPServer`, predtým FastMCP) pre Python
  - LangChain4j (Java)
- **Databázy**: PostgreSQL s rozšírením pgvector
- **Cloudové platformy**: Azure (Container Apps, OpenAI, Content Safety, Application Insights)
- **Nástroje na zostavovanie**: npm, Maven, pip, Cargo
- **Dokumentácia**: Markdown s automatizovaným prekladom do viacerých jazykov (viac ako 48 jazykov)

### Architektúra

- **13 modulov učebného plánu (00-12)**: Postupná vzdelávacia cesta od základov až po pokročilé témy
- **Praktické cvičenia**: Praktické cvičenia s kompletným kódom riešení vo viacerých jazykoch
- **Ukážkové projekty**: Funkčné implementácie servera a klienta MCP
- **Systém prekladov**: Automatizovaný pracovný postup GitHub Actions na podporu viacerých jazykov
- **Obrázkové zdroje**: Centralizovaný adresár obrázkov s preloženými verziami

## Aktuálne verzie MCP

Skontrolované **2026-12-04 (UTC)** podľa oficiálnych zdrojov uvedených nižšie. Ide o
cieľové verzie migrácie, nie o tvrdenie, že všetky ukážky už boli migrované.
Stránka špecifikácie a úplná história zverejnených vydaní
obe označujú **2026-07-28** ako najnovšiu stabilnú revíziu. Necieľte na
návrh ani kandidáta na vydanie.

| Komponent | Cieľová verzia | Podpora protokolu alebo politika runtime | Oficiálny zdroj |
|---|---|---|---|
| Špecifikácia MCP | `2026-07-28` | Aktuálna stabilná revízia | [Špecifikácia](https://modelcontextprotocol.io/specification/2026-07-28), [vydania](https://github.com/modelcontextprotocol/modelcontextprotocol/releases), [denník zmien](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| Python SDK (`mcp`) | `2.3.0` | Použite aktuálne `MCPServer` rozhranie API a overte cieľový protokol | [Vydanie](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) |
| TypeScript/JavaScript SDK | `2.4.0` | Pri nových ukážkach používajte modulárne balíky klienta, servera a jadra; nepoužívajte zastaraný adaptér | [Vydanie](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| TypeScript/Adaptér JavaScript Node | `2.1.2` | Verzie vydaní adaptéra majú vlastnú postupnosť | [verzie balíkov SDK](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| C# SDK (`ModelContextProtocol`) | `2.4.1` | Overte moderné zisťovanie a vyjednávanie pri každej požiadavke, nielen verziu balíka; verzia 2.4.1 (2026-12-04) opravuje serializáciu anotovaného obsahu, zapisuje vlastnosti definované používateľom s hodnotou null a opravuje dvojité kódovanie base64 pri vzorkovaní; rozšírenie Tasks je samostatný balík `ModelContextProtocol.Extensions.Tasks` verzie 2.4.1 (závislosť s presne určenou verziou) | [Vydanie](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1) |
| Java SDK | `2.2.0` | Použite `io.modelcontextprotocol.modern`; zastarané API nie je cieľom | [Vydanie](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) |
| Spring AI | `2.1.0` | Vyberte `MODERN` výslovne; predvolená hodnota zo staršej verzie nepotvrdzuje súlad | [Vydanie](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) |
| Rust SDK (`rmcp`) | `3.12.1` | Po migrácii API overte správanie podľa cieľového protokolu | [Vydanie](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1) |
| Go SDK, ak náhrada potrebuje Go | `1.9.0` | Podporuje cieľovú revíziu; nepridávajte ďalší jazyk bez dôvodu špecifického pre danú lekciu | [Vydanie](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0) |
| MCP Inspector | `2.18.0` | Použite toto stabilné vydanie, nie staršiu predvolenú verziu zo zrkadla balíkov | [Vydanie](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0) |
| Súprava testov zhody upstreamu | `0.2.0-alpha.12` (commit `c37eec888e1c6ff140af79987a40008548b7cc5f`) | Pripnuté v [`.github/workflows/conformance.yml`](../../.github/workflows/conformance.yml); očakávané zlyhania sú zaznamenané v [`.github/conformance/canonical-expected-failures.yml`](../../.github/conformance/canonical-expected-failures.yml). Pripnutá predbežná verzia: značka npm `latest` značka (`0.1.16`) predchádza `2026-07-28` a nemá pre ňu definovanú súpravu požiadaviek. Znovu pripnite stabilné vydanie, keď bude pokrývať `2026-07-28` | [Úložisko zhody](https://github.com/modelcontextprotocol/conformance) |
| Node.js | `26.14.0` | Skontrolované najnovšie vydanie LTS; rovnaký cieľ použite v pokynoch k ukážkam aj v CI | [Register vydaní](https://nodejs.org/dist/index.json) |
| SDK .NET / runtime | `10.0.404` / `10.0.15` | Aktuálny aktívny kanál LTS; cieľte na `net10.0` | [Metadáta vydania](https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json) |
| Java | `25.0.5.1+2` (Temurin) | Najnovšia rodina Java LTS je 25 | [Rodiny LTS](https://api.adoptium.net/v3/info/available_releases), [vydanie](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2) |
| Python | `3.13.17` | Podporované vydanie CPython vybrané na reprodukovateľné overovanie ukážok; nejde o tvrdenie, že 3.13 je najnovšie vydanie s nižším číslom | [Vydania Windows](https://www.python.org/downloads/windows/), [vydanie](https://www.python.org/downloads/release/python-31317/) |
| Rust | `1.100.1` | Skontrolovaný aktuálny stabilný kompilátor | [Manifest stabilného kanála](https://static.rust-lang.org/dist/channel-rust-stable.toml) |

V každej aktuálnej lekcii a súbore README ukážky musí byť uvedené:

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ako kontrolný zoznam migrácie použite [denník zmien revízie](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
Samotná aktualizácia SDK nestačí: otestujte
`server/discover`, metadáta požiadaviek, `resultType`, chyby verzií a všetky
funkcie, ktoré ukážka sprístupňuje. Aktualizujte alebo nahraďte ukážky namiesto toho, aby ste
správanie starého protokolu prezentovali ako aktuálne. Nevyhnutné prekážky
ponechajte viditeľné a nevykonané kontroly označte ako **NEOVERENÉ** s uvedením dôvodu.

Úspešné volanie v MCP Inspector, úspešné obnovenie balíkov a úspešný testovací
scenár upstreamu odpovedajú na tri rôzne otázky: „odpovedá tento partner na toto
volanie?“, „dajú sa tieto balíky vyriešiť?“ a „spĺňa táto
implementácia kontroly tohto scenára?“. Neprezentujte jedno ako dôkaz
iného.

**História auditov:** Predchádzajúce audity a analýzy nedostatkov s uvedenými dátumami zostávajú v histórii
kvôli sledovateľnosti. Ak je novší audit alebo táto tabuľka v rozpore so starším
záznamom, novší zdroj s dátumom ho nahrádza. Pri aktualizácii stránky, ktorá odkazuje na starší audit, to výslovne uveďte
namiesto odstránenia skoršieho záznamu.

## Príkazy na nastavenie

Toto úložisko sa zameriava na dokumentáciu. Väčšina nastavenia sa vykonáva v jednotlivých ukážkových projektoch a laboratórnych cvičeniach.

### Nastavenie úložiska

```bash
# Clone the repository
git clone https://github.com/microsoft/mcp-for-beginners.git
cd mcp-for-beginners
```

### Práca s ukážkovými projektmi

Ukážkové projekty sa nachádzajú v týchto adresároch:
- `03-GettingStarted/samples/` - Príklady špecifické pre jednotlivé jazyky
- `03-GettingStarted/01-first-server/solution/` - Prvé implementácie servera
- `03-GettingStarted/02-client/solution/` - Implementácie klienta
- `11-MCPServerHandsOnLabs/` - Komplexné laboratórne cvičenia integrácie databázy

Každý ukážkový projekt obsahuje vlastné pokyny na nastavenie:

#### TypeScript/Projekty JavaScript
```bash
cd <project-directory>
npm install
npm start
```

#### Projekty Python
```bash
cd <project-directory>
pip install -r requirements.txt
# or
pip install -e .
python main.py
```

#### Projekty Java
```bash
cd <project-directory>
mvn clean install
mvn spring-boot:run
```

## Pracovný postup vývoja

### Pripravenosť na MCP 7-28

#### Kontrolný zoznam pripravenosti úložiska

- [x] **Zrozumiteľnosť pre nových prispievateľov**: Tento súbor definuje účel úložiska,
  štruktúru, pravidlá prispievania a cesty k nastaveniu ukážok.
- [x] **Zostavovanie/testovanie/príkazy lint s presnými príznakmi**:
  - Kontrola lint dokumentácie úložiska:
    `npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"`
  - Audit vzorov odkazov v dokumentácii úložiska:
    `find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"`
  - Overenie ukážok TypeScript:
    `cd 03-GettingStarted/samples/typescript && npm ci && npm test && npm run build`
  - Overenie ukážok Python:
    `cd 03-GettingStarted/samples/python && python -m pip install -r requirements.txt "pytest>=9.2.0,<10" && python -m pytest -q`
  - Overenie ukážok Java:
    `cd 03-GettingStarted/samples/java/calculator && mvn -B -ntp test verify`
- [x] **Jeden realistický pracovný postup, ktorý možno premeniť na nástroj MCP**:
  `validate_curriculum_change`
- [x] **Vstupy/a výstupy sú jednoznačne určené** (pozri špecifikáciu nižšie).
- [x] **Oprávnenia a režimy zlyhania sú zdokumentované** (pozri špecifikáciu nižšie).
- [x] **Možnosť testovania v CI je jednoznačne určená** (deterministické príkazy, explicitné
  návratové kódy a strojovo čitateľné výstupy).

#### Navrhovaný pracovný postup nástroja MCP: `validate_curriculum_change`

##### Cieľ

Overiť zmeny v dokumentácii učebného plánu a stav reprezentatívneho ukážkového kódu
pred zlúčením.

##### Vstupy

- `changed_paths: string[]` (povinné) - relatívne cesty zmenené v PR.
- `run_docs_lint: boolean` (predvolené `true`)
- `run_links_audit: boolean` (predvolené `true`)
- `run_samples: { typescript?: boolean, python?: boolean, java?: boolean }`
  (predvolené: všetky `false`)

##### Výstupy

- `status: "ok" | "failed"`
- `checks: Array<{ name: string, command: string, exit_code: number,
  summary: string }>`
- `artifacts: Array<{ type: "log" | "report", path: string }>`
- `failed_checks: string[]`

##### Oprávnenia

- Čítať súbory pracovného priestoru a zapisovať artefakty vytvorené nástrojom (napr. správy
  lintu, protokoly testov) iba; žiadne zápisy do `translations/` ani
  `translated_images/`.
- Spúšťať lokálne príkazy shellu.
- Voliteľný prístup k sieti iba na obnovenie balíkov (`npm ci`,
  `python -m pip install`, `mvn` riešenie závislostí).
- Žiadne oprávnenie na odosielanie zmien, zlúčenie ani úpravu `translations/` ani
  `translated_images/`.

##### Režimy zlyhania

- `E_NO_INPUT_PATHS`: `changed_paths` prázdny.
- `E_INVALID_PATH`: vstupná cesta smeruje mimo koreňového adresára úložiska.
- `E_LINT_FAILED`: kontrola Markdown vráti nenulový stav.
- `E_LINK_AUDIT_FAILED`: príkaz na audit odkazov vráti nenulový stav.
- `E_SAMPLE_TEST_FAILED`: test ukážky/alebo zostavenie vráti nenulový stav.
- `E_TIMEOUT`: príkaz prekročil nakonfigurovaný časový limit.

##### Odporúčaná zmluva CI

Ak chcete automatizovať overovanie, nakonfigurujte úlohu CI, ktorá:

- sa spúšťa pri požiadavkách na stiahnutie, ktoré sa týkajú `*.md`, ukážkového kódu alebo tohto súboru.
- Spúšťa presné príkazy uvedené vyššie.
- Ukladá protokoly ako artefakty.
- Zlyhá pri akomkoľvek nenulovom návratovom kóde.

#### Ak z tohto úložiska dodávate server MCP

- [ ] Prečítajte si záverečný `2026-07-28` denník zmien MCP:
  <https://modelcontextprotocol.io/specification/2026-07-28/changelog>
- [ ] Overte, či vybrané vydanie SDK podporuje MCP `2026-07-28`:
  <https://modelcontextprotocol.io/docs/sdk>
- [ ] Odstráňte predpoklady o relácii a nadviazaní spojenia; každú požiadavku považujte za
  samostatnú:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle>
- [ ] Odosielajte `Mcp-Method` a `Mcp-Name` hlavičky pri nespracovaných požiadavkách HTTP:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http>
- [ ] Vráťte Invalid Params (`-32602`) pri chýbajúcom prostriedku.
- [ ] Migrujte zastarané Roots, Sampling, Logging a Dynamic Client
  Registration:
  <https://modelcontextprotocol.io/specification/2026-07-28/deprecated>
- [ ] Namiesto bývalého experimentálneho rozhrania jadra API použite rozšírenie Tasks:
  <https://modelcontextprotocol.io/extensions/tasks>
- [ ] Skontrolujte spevnenie autorizácie pre OAuth a OpenID Connect:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>

### Štruktúra dokumentácie

- **Moduly 00-12**: Základný obsah učebného plánu v postupnom poradí (modul 12 je `12-tooling`)
- **preklady/**: Verzie špecifické pre jednotlivé jazyky (generované automaticky, neupravujte priamo)
- **translated_images/**: Lokalizované verzie obrázkov (generované automaticky)
- **obrázky/**: Pôvodné obrázky a diagramy

### Úpravy dokumentácie

1. Upravujte iba súbory Markdown v angličtine v koreňových adresároch modulov (00-12)
2. V prípade potreby aktualizujte obrázky v adresári `images/` adresári
3. Akcia GitHub co-op-translator automaticky vygeneruje preklady
4. Preklady sa znova vytvoria pri odoslaní zmien do hlavnej vetvy

### Práca s prekladmi

- **Automatizovaný preklad**: Pracovný postup GitHub Actions spracúva všetky preklady
- **Neupravujte manuálne súbory** v adresári `translations/` adresári
- Metadáta prekladu sú vložené do každého preloženého súboru
- Podporovaných je viac ako 48 jazykov vrátane arabčiny, čínštiny, francúzštiny, nemčiny, hindčiny, japončiny, kórejčiny, portugalčiny, ruštiny, španielčiny a mnohých ďalších

## Pokyny na testovanie

### Overovanie dokumentácie

Keďže ide predovšetkým o úložisko dokumentácie, testovanie sa zameriava na:

1. **Audit vzorov odkazov**: Zoznam odkazov Markdown na kontrolu

   ```bash
   # List Markdown links (pattern audit)
   find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"
   ```

2. **Overovanie ukážkového kódu**: Testovanie, či sa príklady kódu kompilujú/spúšťanie

   ```bash
   # Navigate to specific sample and run its tests
   cd 03-GettingStarted/samples/typescript
   npm install && npm test
   ```

3. **Kontrola lint Markdown**: Kontrola konzistentnosti formátovania

   ```bash
   # Use markdownlint if needed
   npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"
   ```

### Testovanie ukážkových projektov

Každá ukážka špecifická pre daný jazyk má vlastný postup testovania:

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

## Pokyny pre štýl kódu

### Štýl dokumentácie

- Používajte jasný jazyk zrozumiteľný začiatočníkom
- Ak je to vhodné, uvádzajte príklady kódu vo viacerých jazykoch
- Dodržiavajte osvedčené postupy pre Markdown:
  - Používajte nadpisy v štýle ATX (`#` syntax)
  - Používajte ohraničené bloky kódu s označením jazyka
  - K obrázkom pridávajte výstižný alternatívny text
  - Udržujte primeranú dĺžku riadkov (neexistuje pevný limit, riaďte sa však zdravým úsudkom)

### Štýl ukážok kódu

#### TypeScript/JavaScript
- Používajte moduly ES (`import`/`export`)
- Dodržiavajte konvencie prísneho režimu TypeScriptu
- Uvádzajte typové anotácie
- Cieľová verzia ES2022

#### Python
- Dodržiavajte štýlové pokyny PEP 8
- Tam, kde je to vhodné, používajte typové anotácie
- K funkciám a triedam pridávajte dokumentačné reťazce
- Používajte moderné funkcie Pythonu (3.10+, čo je minimálna verzia podporovaná `mcp` súpravou SDK)

#### Java
- Dodržiavajte konvencie Spring Boot
- Používajte funkcie Java 21
- Dodržiavajte štandardnú štruktúru projektov Maven
- Pridávajte komentáre Javadoc

### Organizácia súborov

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

## Zostavovanie a nasadenie

### Nasadenie dokumentácie

Na hosťovanie dokumentácie sa v tomto repozitári používa GitHub Pages alebo podobná služba (ak je to relevantné). Zmeny vo vetve main spustia:

1. Pracovný postup prekladania (`.github/workflows/co-op-translator.yml`)
2. Automatický preklad všetkých anglických súborov Markdown
3. Lokalizáciu obrázkov podľa potreby

### Zostavovanie nie je potrebné

Tento repozitár obsahuje predovšetkým dokumentáciu vo formáte Markdown. Zostavovanie ani kompilácia nie sú potrebné pre hlavný obsah učebných osnov.

### Nasadenie ukážkových projektov

Jednotlivé ukážkové projekty môžu obsahovať pokyny na nasadenie:
- Pozrite si `03-GettingStarted/09-deployment/` pokyny na nasadenie servera MCP
- príklady nasadenia do Azure Container Apps v `11-MCPServerHandsOnLabs/`

## Pokyny na prispievanie

### Postup pri vytváraní žiadosti o začlenenie zmien

1. **Rozvetvenie a klonovanie**: Vytvorte si vlastnú vetvu repozitára a lokálne ju naklonujte
2. **Vytvorenie vetvy**: Používajte výstižné názvy vetiev (napr. `fix/typo-module-3`, `add/python-example`)
3. **Vykonanie zmien**: Upravujte iba anglické súbory Markdown (nie preklady)
4. **Miestne testovanie**: Overte, či sa Markdown správne zobrazuje
5. **Odoslanie žiadosti o začlenenie zmien**: Používajte jasné názvy a opisy žiadostí o začlenenie zmien
6. **CLA**: Na výzvu podpíšte licenčnú zmluvu prispievateľa spoločnosti Microsoft

### Formát názvu žiadosti o začlenenie zmien

Používajte jasné a výstižné názvy:
- `[Module XX] Brief description` pri zmenách konkrétneho modulu
- `[Samples] Description` pri zmenách ukážkového kódu
- `[Docs] Description` pri všeobecných aktualizáciách dokumentácie

### Čím môžete prispieť

- Opravy chýb v dokumentácii alebo ukážkach kódu
- Nové príklady kódu v ďalších jazykoch
- Vysvetlenia a vylepšenia existujúceho obsahu
- Nové prípadové štúdie alebo praktické príklady
- Hlásenia problémov týkajúcich sa nejasného alebo nesprávneho obsahu

### Čo nerobiť

- Neupravujte priamo súbory v adresári `translations/` adresár
- Neupravujte adresár `translated_images/` adresár
- Bez predchádzajúcej diskusie nepridávajte veľké binárne súbory
- Bez koordinácie nemeňte súbory pracovného postupu prekladania

## Ďalšie poznámky

### Údržba repozitára

- **Záznam zmien**: Všetky významné zmeny sú zaznamenané v `changelog.md`
- **Študijná príručka**: Použite `study_guide.md` na prehľad navigácie v učebných osnovách
- **Šablóny problémov**: Na hlásenie chýb a žiadostí o nové funkcie používajte šablóny problémov na GitHube
- **Kódex správania**: Všetci prispievatelia musia dodržiavať Kódex správania pre open source projekty spoločnosti Microsoft

### Postup učenia

Postupujte podľa modulov v stanovenom poradí (00-12) pre čo najefektívnejšie učenie:
1. **00-02**: Základy (Úvod, základné koncepty, zabezpečenie)
2. **03**: Začíname s praktickou implementáciou
3. **04-05**: Praktická implementácia a pokročilé témy
4. **06-10**: Komunita, osvedčené postupy a aplikácie z reálneho sveta
5. **11**: Komplexné laboratórne cvičenia z integrácie databáz (13 nadväzujúcich laboratórnych cvičení)
6. **12**: Nástroje na vývoj MCP

### Zdroje podpory

- **Dokumentácia**: https://modelcontextprotocol.io/
- **Špecifikácia**: https://modelcontextprotocol.io/specification/2026-07-28/
- **Komunita a diskusia**: [Discord Microsoft Foundry](https://aka.ms/foundry/discord)
- **Súvisiace kurzy**: Ďalšie vzdelávacie cesty spoločnosti Microsoft nájdete v súbore README.md

### Riešenie bežných problémov

**Otázka: Moja žiadosť o začlenenie zmien neprejde kontrolou prekladov**
Odpoveď: Uistite sa, že ste upravili iba anglické súbory Markdown v koreňových adresároch modulov, nie ich preložené verzie.

**Otázka: Ako môžem pridať nový jazyk?**
Odpoveď: Podpora jazykov sa spravuje prostredníctvom pracovného postupu co-op-translator. Ak chcete prediskutovať pridanie nových jazykov, vytvorte problém.

**Otázka: Ukážky kódu nefungujú**
Odpoveď: Uistite sa, že ste postupovali podľa pokynov na nastavenie v súbore README príslušnej ukážky. Skontrolujte, či máte nainštalované správne verzie závislostí.

**Otázka: Obrázky sa nezobrazujú**
Odpoveď: Overte, či sú cesty k obrázkom relatívne a používajú lomky. Obrázky by sa mali nachádzať v adresári `images/` adresári alebo `translated_images/` pri lokalizovaných verziách.

### Aspekty výkonu

- Pracovný postup prekladania môže trvať niekoľko minút
- Pred potvrdením zmien optimalizujte veľké obrázky
- Jednotlivé súbory Markdown by mali byť tematicky ucelené a primerane veľké
- Pre lepšiu prenositeľnosť používajte relatívne odkazy

### Správa projektu

Tento projekt sa riadi postupmi spoločnosti Microsoft pre open source:
- Licencia MIT pre kód a dokumentáciu
- Kódex správania pre open source projekty spoločnosti Microsoft
- Na prispievanie sa vyžaduje CLA
- Bezpečnostné problémy: postupujte podľa pokynov v súbore SECURITY.md
- Podpora: zdroje pomoci nájdete v súbore SUPPORT.md

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->