# AGENTS.md

## Prehľad projektu

**MCP for Beginners** je vzdelávacie kurikulum s otvoreným zdrojovým kódom na výučbu Model Context Protocol (MCP) – štandardizovaného rámca na interakcie medzi modelmi AI a klientskymi aplikáciami. Toto úložisko poskytuje komplexné vzdelávacie materiály s praktickými príkladmi kódu vo viacerých programovacích jazykoch.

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
- **Dokumentácia**: Markdown s automatickým prekladom do viacerých jazykov (viac ako 48 jazykov)

### Architektúra

- **13 modulov kurikula (00-12)**: Postupná cesta učenia od základov po pokročilé témy
- **Praktické laboratóriá**: Praktické cvičenia s kompletným kódom riešení vo viacerých jazykoch
- **Ukážkové projekty**: Funkčné implementácie serverov a klientov MCP
- **Systém prekladov**: Automatizovaný pracovný postup GitHub Actions na podporu viacerých jazykov
- **Obrazové materiály**: Centralizovaný adresár obrázkov s preloženými verziami

## Aktuálne verzie MCP

Kontrola vykonaná **2026-12-04 (UTC)** podľa oficiálnych zdrojov uvedených nižšie. Ide o
cieľové verzie migrácie, nie o tvrdenie, že všetky ukážky už boli migrované.
Úvodná stránka špecifikácie aj úplná história vydaných verzií
obe uvádzajú **2026-07-28** ako najnovšiu stabilnú revíziu. Necieľte na
návrh ani kandidáta na vydanie.

| Komponent | Cieľová verzia | Podpora protokolu alebo pravidlá pre runtime | Oficiálny zdroj |
|---|---|---|---|
| Špecifikácia MCP | `2026-07-28` | Aktuálna stabilná revízia | [Špecifikácia](https://modelcontextprotocol.io/specification/2026-07-28), [vydania](https://github.com/modelcontextprotocol/modelcontextprotocol/releases), [záznam zmien](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| Python SDK (`mcp`) | `2.3.0` | Použite aktuálne `MCPServer` API a overte cieľový protokol | [Vydanie](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) |
| TypeScript/JavaScript SDK | `2.4.0` | Používajte modulárne balíky client, server a core; pri nových ukážkach nepoužívajte zastaraný adaptér | [Vydanie](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| TypeScript/Adaptér JavaScript pre Node | `2.1.2` | Verzie adaptéra majú vlastné číslovanie | [Verzie balíkov SDK](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| C# SDK (`ModelContextProtocol`) | `2.4.1` | Overte moderné zisťovanie a vyjednávanie pri každej požiadavke, nielen verziu balíka; verzia 2.4.1 (2026-12-04) opravuje serializáciu anotovaného obsahu, zapisuje vlastnosti definované používateľom s hodnotou null a opravuje dvojité kódovanie base64 pri vzorkovaní; rozšírenie Tasks je samostatný balík `ModelContextProtocol.Extensions.Tasks` verzie 2.4.1 (závislosť s presnou verziou) | [Vydanie](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1) |
| Java SDK | `2.2.0` | Použite `io.modelcontextprotocol.modern`; zastarané API nie je cieľom | [Vydanie](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) |
| Spring AI | `2.1.0` | Vyberte `MODERN` výslovne; predvolené zastarané nastavenie nepreukazuje súlad | [Vydanie](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) |
| Rust SDK (`rmcp`) | `3.12.1` | Po migrácii API overte správanie podľa cieľového protokolu | [Vydanie](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1) |
| Go SDK, ak náhrada vyžaduje Go | `1.9.0` | Podporuje cieľovú revíziu; ďalší jazyk nepridávajte bez dôvodu súvisiaceho s konkrétnou lekciou | [Vydanie](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0) |
| MCP Inspector | `2.18.0` | Použite toto stabilné vydanie, nie staršiu predvolenú verziu zo zrkadla balíkov | [Vydanie](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0) |
| Súbor testov zhody s upstreamom | `0.2.0-alpha.12` (potvrdenie `c37eec888e1c6ff140af79987a40008548b7cc5f`) | Pripnuté v [`.github/workflows/conformance.yml`](../../.github/workflows/conformance.yml). Očakávané zlyhania sú zaznamenané ako základný stav v [`.github/conformance/canonical-expected-failures.yml`](../../.github/conformance/canonical-expected-failures.yml). Ide o pripnutie predbežnej verzie: značka npm `latest` značka (`0.1.16`) predchádza `2026-07-28` a nemá pre ňu definovanú množinu požiadaviek. Znova pripnite na stabilné vydanie, keď bude nejaké zahŕňať `2026-07-28` | [Úložisko zhody](https://github.com/modelcontextprotocol/conformance) |
| Node.js | `26.14.0` | Skontrolované najnovšie vydanie LTS; v pokynoch k ukážkam aj v CI použite rovnaký cieľ | [Register vydaní](https://nodejs.org/dist/index.json) |
| Súprava SDK .NET / runtime | `10.0.404` / `10.0.15` | Aktuálny aktívny kanál LTS; cieľom je `net10.0` | [Metadáta vydania](https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json) |
| Java | `25.0.5.1+2` (Temurin) | Najnovšia rodina Java LTS je 25 | [Rodiny LTS](https://api.adoptium.net/v3/info/available_releases), [vydanie](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2) |
| Python | `3.13.17` | Podporované vydanie CPython vybrané na reprodukovateľné overenie ukážok; netvrdíme tým, že 3.13 je najnovšie vedľajšie vydanie | [Vydania pre Windows](https://www.python.org/downloads/windows/), [vydanie](https://www.python.org/downloads/release/python-31317/) |
| Rust | `1.100.1` | Skontrolovaná aktuálna stabilná verzia kompilátora | [Manifest stabilného kanála](https://static.rust-lang.org/dist/channel-rust-stable.toml) |

Každá aktuálna lekcia a súbor README ukážky musí uvádzať:

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použite [záznam zmien revízie](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
ako kontrolný zoznam migrácie. Samotná aktualizácia SDK nestačí: otestujte
`server/discover`, metadáta požiadavky, `resultType`, chyby verzií a každú
funkciu, ktorú ukážka sprístupňuje. Ukážky aktualizujte alebo nahraďte namiesto toho, aby ste
zastarané správanie protokolu prezentovali ako aktuálne. Nevyhnutné prekážky jasne uveďte a
nevykonané kontroly označte ako **NEOVERENÉ** s uvedením dôvodu.

Úspešné volanie v MCP Inspector, úspešné obnovenie balíka a úspešný
scenár upstream testov zhody zodpovedajú na tri rôzne otázky: „odpovedá tento
partner na toto volanie?“, „vyriešia sa závislosti týchto balíkov?“ a „spĺňa táto
implementácia kontroly daného scenára?“. Neprezentujte jedno ako dôkaz
druhého.

**História auditov:** Staršie audity a analýzy nedostatkov s dátumom zostávajú v histórii
kvôli spätnej vysledovateľnosti. Ak novší audit alebo táto tabuľka odporuje staršiemu
záznamu, prednosť má novší zdroj s dátumom. Pri aktualizácii stránky, ktorá odkazuje na starší audit, to výslovne uveďte
namiesto odstránenia staršieho záznamu.

## Príkazy na nastavenie

Ide o úložisko zamerané na dokumentáciu. Väčšina nastavení sa vykonáva v jednotlivých ukážkových projektoch a laboratórnych cvičeniach.

### Nastavenie úložiska

```bash
# Clone the repository
git clone https://github.com/microsoft/mcp-for-beginners.git
cd mcp-for-beginners
```

### Práca s ukážkovými projektmi

Ukážkové projekty sa nachádzajú v:
- `03-GettingStarted/samples/` - Príklady špecifické pre jednotlivé jazyky
- `03-GettingStarted/01-first-server/solution/` - Prvé implementácie serverov
- `03-GettingStarted/02-client/solution/` - Implementácie klientov
- `11-MCPServerHandsOnLabs/` - Komplexné laboratórne cvičenia integrácie databáz

Každý ukážkový projekt obsahuje vlastné pokyny na nastavenie:

#### Projekty TypeScript/a JavaScript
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
  štruktúru, pravidlá prispievania a cesty na nastavenie ukážok.
- [x] **Príkazy na zostavenie/testovanie/a lintovanie s presnými príznakmi**:
  - Lintovanie dokumentácie úložiska:
    `npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"`
  - Audit vzorov odkazov v dokumentácii úložiska:
    `find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"`
  - Overenie ukážok TypeScript:
    `cd 03-GettingStarted/samples/typescript && npm ci && npm test && npm run build`
  - Overenie ukážok Python:
    `cd 03-GettingStarted/samples/python && python -m pip install -r requirements.txt "pytest>=9.2.0,<10" && python -m pytest -q`
  - Overenie ukážok Java:
    `cd 03-GettingStarted/samples/java/calculator && mvn -B -ntp test verify`
- [x] **Jeden realistický pracovný postup, ktorý možno zmeniť na nástroj MCP**:
  `validate_curriculum_change`
- [x] **Vstupy/a výstupy sú jednoznačne určené** (pozri špecifikáciu nižšie).
- [x] **Oprávnenia a režimy zlyhania sú zdokumentované** (pozri špecifikáciu nižšie).
- [x] **Testovateľnosť v CI je jednoznačne určená** (deterministické príkazy, výslovne uvedené
  návratové kódy a strojovo čitateľné výstupy).

#### Kandidátny pracovný postup nástroja MCP: `validate_curriculum_change`

##### Cieľ

Overiť zmeny dokumentácie kurikula a stav
reprezentatívneho ukážkového kódu pred zlúčením.

##### Vstupy

- `changed_paths: string[]` (povinné) - relatívne cesty zmenené v PR.
- `run_docs_lint: boolean` (predvolené `true`)
- `run_links_audit: boolean` (predvolené `true`)
- `run_samples: { typescript?: boolean, python?: boolean, java?: boolean }`
  (predvolene všetko `false`)

##### Výstupy

- `status: "ok" | "failed"`
- `checks: Array<{ name: string, command: string, exit_code: number,
  summary: string }>`
- `artifacts: Array<{ type: "log" | "report", path: string }>`
- `failed_checks: string[]`

##### Oprávnenia

- Čítať súbory pracovného priestoru a zapisovať artefakty vytvorené nástrojom (napríklad správy
  lintovania a protokoly testov) iba; žiadne zápisy do `translations/` ani
  `translated_images/`.
- Spúšťať lokálne príkazy shellu.
- Voliteľný prístup k sieti iba na obnovenie balíkov (`npm ci`,
  `python -m pip install`, `mvn` a riešenie závislostí).
- Žiadne oprávnenie na odosielanie zmien, zlúčenie ani úpravu `translations/` ani
  `translated_images/`.

##### Režimy zlyhania

- `E_NO_INPUT_PATHS`: `changed_paths` prázdne.
- `E_INVALID_PATH`: vstupná cesta vedie mimo koreňového adresára úložiska.
- `E_LINT_FAILED`: lintovanie Markdownu skončí nenulovým kódom.
- `E_LINK_AUDIT_FAILED`: príkaz na audit odkazov skončí nenulovým kódom.
- `E_SAMPLE_TEST_FAILED`: test ukážky alebo/zostavenie skončí nenulovým kódom.
- `E_TIMEOUT`: príkaz prekročil nastavený časový limit.

##### Odporúčaný kontrakt CI

Ak chcete automatizovať overovanie, nastavte úlohu CI, ktorá:

- Spúšťa sa pri pull requestoch, ktoré sa dotýkajú `*.md`, ukážkového kódu alebo tohto súboru.
- Spúšťa presné príkazy uvedené vyššie.
- Ukladá protokoly ako artefakty.
- Zlyhá pri každom nenulovom návratovom kóde.

#### Ak z tohto úložiska dodávate server MCP

- [ ] Prečítajte si konečný `2026-07-28` záznam zmien MCP:
  <https://modelcontextprotocol.io/specification/2026-07-28/changelog>
- [ ] Overte, že vybrané vydanie SDK podporuje MCP `2026-07-28`:
  <https://modelcontextprotocol.io/docs/sdk>
- [ ] Odstráňte predpoklady o relácii a nadviazaní spojenia; každú požiadavku považujte za
  samostatnú:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle>
- [ ] Odosielajte `Mcp-Method` a `Mcp-Name` hlavičky pri surových požiadavkách HTTP:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http>
- [ ] Vráťte chybu Invalid Params (`-32602`) pri chýbajúcom zdroji.
- [ ] Migrujte zastarané Roots, Sampling, Logging a Dynamic Client
  Registration:
  <https://modelcontextprotocol.io/specification/2026-07-28/deprecated>
- [ ] Namiesto predchádzajúceho experimentálneho rozhrania jadra použite rozšírenie Tasks:
  <https://modelcontextprotocol.io/extensions/tasks>
- [ ] Skontrolujte posilnenie autorizácie pre OAuth a OpenID Connect:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>

### Štruktúra dokumentácie

- **Moduly 00 – 12**: Základný obsah kurikula v postupnom poradí (modul 12 je `12-tooling`)
- **preklady/**: Verzie špecifické pre jednotlivé jazyky (generujú sa automaticky, neupravujte ich priamo)
- **translated_images/**: Lokalizované verzie obrázkov (generujú sa automaticky)
- **obrázky/**: Zdrojové obrázky a diagramy

### Úpravy dokumentácie

1. Upravujte iba anglické súbory Markdown v koreňových adresároch modulov (00-12)
2. V prípade potreby aktualizujte obrázky v adresári `images/` directory
3. Akcia GitHub co-op-translator automaticky vygeneruje preklady
4. Preklady sa znova vygenerujú po odoslaní zmien do hlavnej vetvy

### Práca s prekladmi

- **Automatický preklad**: Pracovný postup GitHub Actions zabezpečuje všetky preklady
- **Neupravujte manuálne súbory** v adresári `translations/` directory
- Metadáta prekladu sú vložené v každom preloženom súbore
- Podporovaných je viac ako 48 jazykov vrátane arabčiny, čínštiny, francúzštiny, nemčiny, hindčiny, japončiny, kórejčiny, portugalčiny, ruštiny, španielčiny a mnohých ďalších

## Pokyny na testovanie

### Overenie dokumentácie

Keďže ide predovšetkým o úložisko dokumentácie, testovanie sa zameriava na:

1. **Audit vzorov odkazov**: Vypísať odkazy Markdown na kontrolu

   ```bash
   # List Markdown links (pattern audit)
   find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"
   ```

2. **Overenie ukážok kódu**: Overiť, že sa príklady kódu skompilujú/spustiť

   ```bash
   # Navigate to specific sample and run its tests
   cd 03-GettingStarted/samples/typescript
   npm install && npm test
   ```

3. **Lintovanie Markdownu**: Skontrolovať konzistentnosť formátovania

   ```bash
   # Use markdownlint if needed
   npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"
   ```

### Testovanie ukážkových projektov

Každá ukážka špecifická pre daný jazyk obsahuje vlastný postup testovania:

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

- Používajte jasný jazyk vhodný pre začiatočníkov
- V relevantných prípadoch uvádzajte príklady kódu vo viacerých jazykoch
- Dodržiavajte osvedčené postupy pre Markdown:
  - Používajte nadpisy v štýle ATX (`#` syntaxou)
  - Používajte bloky kódu ohraničené spätnými apostrofmi s identifikátormi jazyka
  - Pri obrázkoch uvádzajte výstižný alternatívny text
  - Udržujte primeranú dĺžku riadkov (pevný limit nie je stanovený, ale používajte zdravý úsudok)

### Štýl ukážok kódu

#### TypeScript/JavaScript
- Používajte moduly ES (`import`/`export`)
- Dodržiavajte konvencie prísneho režimu TypeScriptu
- Uvádzajte anotácie typov
- Používajte ES2022 ako cieľovú verziu

#### Python
- Dodržiavajte štýlové pokyny PEP 8
- Vhodne používajte typové anotácie
- Pri funkciách a triedach uvádzajte dokumentačné reťazce
- Používajte moderné funkcie Pythonu (3.10 a novšia, čo je najnižšia podporovaná verzia `mcp` SDK)

#### Java
- Dodržiavajte konvencie Spring Boot
- Používajte funkcie jazyka Java 21
- Dodržiavajte štandardnú štruktúru projektov Maven
- Uvádzajte komentáre Javadoc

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

## Zostavenie a nasadenie

### Nasadenie dokumentácie

Úložisko používa na hosťovanie dokumentácie GitHub Pages alebo podobnú službu (ak je to relevantné). Zmeny v hlavnej vetve spúšťajú:

1. Pracovný postup prekladania (`.github/workflows/co-op-translator.yml`)
2. Automatický preklad všetkých anglických súborov Markdown
3. Lokalizáciu obrázkov podľa potreby

### Zostavenie nie je potrebné

Toto úložisko obsahuje predovšetkým dokumentáciu vo formáte Markdown. Základný obsah učebných materiálov nevyžaduje kompiláciu ani zostavenie.

### Nasadenie ukážkových projektov

Jednotlivé ukážkové projekty môžu obsahovať pokyny na nasadenie:
- Pozrite si `03-GettingStarted/09-deployment/` pokyny na nasadenie servera MCP
- Príklady nasadenia Azure Container Apps v `11-MCPServerHandsOnLabs/`

## Pokyny na prispievanie

### Postup pri žiadostiach o stiahnutie

1. **Vytvorenie forku a klonovanie**: Vytvorte fork úložiska a naklonujte si ho lokálne
2. **Vytvorenie vetvy**: Používajte výstižné názvy vetiev (napr. `fix/typo-module-3`, `add/python-example`)
3. **Vykonanie zmien**: Upravujte iba anglické súbory Markdown (nie preklady)
4. **Miestne testovanie**: Overte, že sa Markdown vykresľuje správne
5. **Odoslanie žiadosti o stiahnutie**: Používajte jasné názvy a opisy žiadostí o stiahnutie
6. **CLA**: Po výzve podpíšte licenčnú zmluvu prispievateľa spoločnosti Microsoft

### Formát názvu žiadosti o stiahnutie

Používajte jasné a výstižné názvy:
- `[Module XX] Brief description` pre zmeny týkajúce sa konkrétneho modulu
- `[Samples] Description` pre zmeny ukážkového kódu
- `[Docs] Description` pre všeobecné aktualizácie dokumentácie

### Čím prispieť

- Opravy chýb v dokumentácii alebo ukážkach kódu
- Nové príklady kódu v ďalších jazykoch
- Vysvetlenia a vylepšenia existujúceho obsahu
- Nové prípadové štúdie alebo praktické príklady
- Hlásenia problémov s nejasným alebo nesprávnym obsahom

### Čomu sa vyhnúť

- Neupravujte priamo súbory v adresári `translations/` adresár
- Neupravujte adresár `translated_images/` adresár
- Bez predchádzajúcej diskusie nepridávajte veľké binárne súbory
- Bez koordinácie nemeňte súbory pracovného postupu prekladania

## Ďalšie poznámky

### Údržba úložiska

- **Záznam zmien**: Všetky významné zmeny sú zdokumentované v `changelog.md`
- **Sprievodca štúdiom**: Použite `study_guide.md` na prehľad navigácie v učebných osnovách
- **Šablóny hlásení problémov**: Pri hlásení chýb a navrhovaní funkcií používajte šablóny hlásení problémov na GitHube
- **Kódex správania**: Všetci prispievatelia musia dodržiavať Kódex správania pre otvorený zdrojový kód spoločnosti Microsoft

### Postupnosť vzdelávania

Postupujte cez moduly v danom poradí (00-12) aby ste sa učili čo najefektívnejšie:
1. **00-02**: Základy (Úvod, základné koncepty, zabezpečenie)
2. **03**: Začíname s praktickou implementáciou
3. **04-05**: Praktická implementácia a pokročilé témy
4. **06-10**: Komunita, osvedčené postupy a aplikácie z reálneho sveta
5. **11**: Komplexné praktické cvičenia z integrácie databáz (13 postupných cvičení)
6. **12**: Nástroje na vývoj MCP

### Zdroje podpory

- **Dokumentácia**: https://modelcontextprotocol.io/
- **Špecifikácia**: https://modelcontextprotocol.io/specification/2026-07-28/
- **Komunita a diskusia**: [Microsoft Foundry Discord](https://aka.ms/foundry/discord)
- **Súvisiace kurzy**: Ďalšie vzdelávacie cesty spoločnosti Microsoft nájdete v súbore README.md

### Riešenie bežných problémov

**O: Kontrola prekladu zlyhala pri mojej žiadosti o stiahnutie**
O: Uistite sa, že ste upravili iba anglické súbory Markdown v koreňových adresároch modulov, nie ich preložené verzie.

**O: Ako môžem pridať nový jazyk?**
O: Podporu jazykov spravuje pracovný postup co-op-translator. Ak chcete prediskutovať pridanie nových jazykov, otvorte hlásenie problému.

**O: Ukážky kódu nefungujú**
O: Uistite sa, že ste postupovali podľa pokynov na nastavenie v súbore README príslušnej ukážky. Skontrolujte, či máte nainštalované správne verzie závislostí.

**O: Obrázky sa nezobrazujú**
O: Overte, či sú cesty k obrázkom relatívne a používajú lomky. Obrázky by sa mali nachádzať v adresári `images/` alebo `translated_images/` pre lokalizované verzie.

### Dôležité informácie o výkone

- Pracovný postup prekladania môže trvať niekoľko minút
- Pred potvrdením zmien optimalizujte veľké obrázky
- Jednotlivé súbory Markdown by sa mali venovať konkrétnej téme a mať primeranú veľkosť
- Pre lepšiu prenositeľnosť používajte relatívne odkazy

### Správa projektu

Tento projekt sa riadi postupmi spoločnosti Microsoft pre otvorený zdrojový kód:
- Licencia MIT pre kód a dokumentáciu
- Kódex správania pre otvorený zdrojový kód spoločnosti Microsoft
- Na prispievanie sa vyžaduje CLA
- Bezpečnostné problémy: postupujte podľa pokynov v SECURITY.md
- Podpora: zdroje pomoci nájdete v súbore SUPPORT.md

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->