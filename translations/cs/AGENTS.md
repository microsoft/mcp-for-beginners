# AGENTS.md

## Přehled projektu

**MCP pro začátečníky** je vzdělávací kurikulum s otevřeným zdrojovým kódem určené k výuce Model Context Protocol (MCP) – standardizovaného rámce pro interakce mezi modely AI a klientskými aplikacemi. Toto úložiště nabízí rozsáhlé výukové materiály s praktickými ukázkami kódu v několika programovacích jazycích.

### Klíčové technologie

- **Programovací jazyky**: C#, Java, JavaScript, TypeScript, Python, Rust
- **Frameworky a SDK**: 
  - Modulární MCP SDK (`@modelcontextprotocol/server`, `@modelcontextprotocol/client`)
  - Spring Boot (Java)
  - MCP Python SDK 2.x (`MCPServer`, dříve FastMCP) pro Python
  - LangChain4j (Java)
- **Databáze**: PostgreSQL s rozšířením pgvector
- **Cloudové platformy**: Azure (Container Apps, OpenAI, Content Safety, Application Insights)
- **Nástroje pro sestavení**: npm, Maven, pip, Cargo
- **Dokumentace**: Markdown s automatickým překladem do více jazyků (více než 48 jazyků)

### Architektura

- **13 modulů kurikula (00-12)**: Postupná výuková cesta od základů k pokročilým tématům
- **Praktická cvičení**: Praktická cvičení s kompletním kódem řešení v několika jazycích
- **Ukázkové projekty**: Funkční implementace serveru a klienta MCP
- **Překladový systém**: Automatizovaný pracovní postup GitHub Actions pro podporu více jazyků
- **Obrazové soubory**: Centralizovaný adresář obrázků s přeloženými verzemi

## Aktuální verze MCP

Ověřeno **2026-12-04 (UTC)** podle níže uvedených oficiálních zdrojů. Jedná se o
cílové verze pro migraci, nikoli o tvrzení, že všechny ukázky již byly migrovány.
Stránka přehledu specifikace a úplná historie vydaných verzí
obě uvádějí **2026-07-28** jako nejnovější stabilní revizi. Necilte na
návrh ani kandidáta na vydání.

| Komponenta | Cílová verze | Podpora protokolu nebo zásady běhového prostředí | Oficiální zdroj |
|---|---|---|---|
| Specifikace MCP | `2026-07-28` | Aktuální stabilní revize | [Specifikace](https://modelcontextprotocol.io/specification/2026-07-28), [vydání](https://github.com/modelcontextprotocol/modelcontextprotocol/releases), [protokol změn](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| Python SDK (`mcp`) | `2.3.0` | Použijte aktuální `MCPServer` API a ověřte cílový protokol | [Vydání](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) |
| TypeScript/JavaScript SDK | `2.4.0` | Používejte modulární balíčky client, server a core; pro nové ukázky nepoužívejte zastaralý adaptér | [Vydání](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| TypeScript/Adaptér Node pro JavaScript | `2.1.2` | Verze adaptéru mají vlastní číslování | [Verze balíčku SDK](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| C# SDK (`ModelContextProtocol`) | `2.4.1` | Ověřte moderní zjišťování a vyjednávání pro jednotlivé požadavky, nejen verzi balíčku; verze 2.4.1 (2026-12-04) opravuje serializaci anotovaného obsahu, zapisuje vlastnosti definované uživatelem s hodnotou null a opravuje dvojité kódování base64 při vzorkování; rozšíření Tasks je samostatný balíček `ModelContextProtocol.Extensions.Tasks` 2.4.1 (závislost s přesně určenou verzí) | [Vydání](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1) |
| Java SDK | `2.2.0` | Použijte `io.modelcontextprotocol.modern`; zastaralé API není cílem | [Vydání](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) |
| Spring AI | `2.1.0` | Vyberte `MODERN` výslovně; výchozí nastavení ze starší verze nezaručuje shodu | [Vydání](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) |
| Rust SDK (`rmcp`) | `3.12.1` | Po migraci API ověřte chování podle cílového protokolu | [Vydání](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1) |
| Go SDK, pokud náhrada vyžaduje Go | `1.9.0` | Podporuje cílovou revizi; nepřidávejte další jazyk bez důvodu specifického pro danou lekci | [Vydání](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0) |
| MCP Inspector | `2.18.0` | Použijte toto stabilní vydání, nikoli starší výchozí verzi ze zrcadla balíčků | [Vydání](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0) |
| Sada testů shody upstreamu | `0.2.0-alpha.12` (revize `c37eec888e1c6ff140af79987a40008548b7cc5f`) | Připnuto v [`.github/workflows/conformance.yml`](../../.github/workflows/conformance.yml); očekávaná selhání jsou zaznamenána v [`.github/conformance/canonical-expected-failures.yml`](../../.github/conformance/canonical-expected-failures.yml). Jde o připnutí předběžné verze: značka npm `latest` značka (`0.1.16`) předchází `2026-07-28` a nemá pro ni žádnou sadu požadavků. Připněte stabilní vydání, jakmile bude pokrývat `2026-07-28` | [Úložiště shody](https://github.com/modelcontextprotocol/conformance) |
| Node.js | `26.14.0` | Ověřeno nejnovější vydání LTS; stejné cílové vydání použijte v pokynech k ukázkám i v CI | [Index vydání](https://nodejs.org/dist/index.json) |
| SDK .NET / běhové prostředí | `10.0.404` / `10.0.15` | Aktuální aktivní kanál LTS; cílová verze `net10.0` | [Metadata vydání](https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json) |
| Java | `25.0.5.1+2` (Temurin) | Nejnovější hlavní řada Java LTS je 25 | [Hlavní řady LTS](https://api.adoptium.net/v3/info/available_releases), [vydání](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2) |
| Python | `3.13.17` | Podporované vydání CPythonu zvolené pro reprodukovatelné ověření ukázek; nejde o tvrzení, že 3.13 je nejnovější vedlejší vydání | [Vydání pro Windows](https://www.python.org/downloads/windows/), [vydání](https://www.python.org/downloads/release/python-31317/) |
| Rust | `1.100.1` | Ověřen aktuální stabilní kompilátor | [Manifest stabilního kanálu](https://static.rust-lang.org/dist/channel-rust-stable.toml) |

Každá aktuální lekce a soubor README ukázky musí uvádět:

> Tato lekce cílí na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použijte [protokol změn revize](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
jako kontrolní seznam migrace. Samotná aktualizace SDK nestačí: otestujte
`server/discover`, metadata požadavků, `resultType`, chyby verzí a každou
funkci, kterou ukázka zpřístupňuje. Ukázky aktualizujte nebo nahraďte, místo abyste prezentovali
zastaralé chování protokolu jako aktuální. Nevyhnutelné překážky ponechte viditelné a
neprovedené kontroly označte jako **NEOVĚŘENO** a uveďte důvod.

Úspěšné volání v MCP Inspectoru, úspěšné obnovení balíčků a úspěšný
scénář testů shody upstreamu odpovídají na tři různé otázky: „Odpovídá tento
protějšek na toto volání?“, „Lze tyto balíčky vyřešit?“ a „Splňuje tato
implementace kontroly tohoto scénáře?“. Neprezentujte jedno jako důkaz
pro jiné.

**Historie auditů:** Starší datované audity a analýzy mezer zůstávají v historii
kvůli dohledatelnosti. Pokud je novější audit nebo tato tabulka v rozporu se starším
záznamem, novější datovaný zdroj má přednost. Při aktualizaci stránky, která odkazuje na starší audit, to výslovně uveďte
a starší záznam nemažte.

## Příkazy pro nastavení

Toto úložiště se zaměřuje na dokumentaci. Většina nastavení probíhá v jednotlivých ukázkových projektech a praktických cvičeních.

### Nastavení úložiště

```bash
# Clone the repository
git clone https://github.com/microsoft/mcp-for-beginners.git
cd mcp-for-beginners
```

### Práce s ukázkovými projekty

Ukázkové projekty se nacházejí v těchto adresářích:
- `03-GettingStarted/samples/` - Příklady specifické pro jednotlivé jazyky
- `03-GettingStarted/01-first-server/solution/` - První implementace serveru
- `03-GettingStarted/02-client/solution/` - Implementace klienta
- `11-MCPServerHandsOnLabs/` - Komplexní praktická cvičení s integrací databáze

Každý ukázkový projekt obsahuje vlastní pokyny k nastavení:

#### Projekty TypeScriptu/a JavaScriptu
```bash
cd <project-directory>
npm install
npm start
```

#### Projekty Pythonu
```bash
cd <project-directory>
pip install -r requirements.txt
# or
pip install -e .
python main.py
```

#### Projekty Javy
```bash
cd <project-directory>
mvn clean install
mvn spring-boot:run
```

## Pracovní postup vývoje

### Připravenost na MCP 7-28

#### Kontrolní seznam připravenosti úložiště

- [x] **Srozumitelnost pro nové přispěvatele**: Tento soubor popisuje účel úložiště,
  jeho strukturu, pravidla přispívání a cesty k nastavení ukázek.
- [x] **Příkazy pro sestavení,/testování a/lintování včetně přesných příznaků**:
  - Lintování dokumentace úložiště:
    `npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"`
  - Kontrola vzorů odkazů v dokumentaci úložiště:
    `find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"`
  - Ověření ukázek TypeScriptu:
    `cd 03-GettingStarted/samples/typescript && npm ci && npm test && npm run build`
  - Ověření ukázek Pythonu:
    `cd 03-GettingStarted/samples/python && python -m pip install -r requirements.txt "pytest>=9.2.0,<10" && python -m pytest -q`
  - Ověření ukázek Javy:
    `cd 03-GettingStarted/samples/java/calculator && mvn -B -ntp test verify`
- [x] **Jeden realistický pracovní postup, který lze převést na nástroj MCP**:
  `validate_curriculum_change`
- [x] **Vstupy/a výstupy jsou jednoznačně definované** (viz níže uvedená specifikace).
- [x] **Oprávnění a chybové stavy jsou zdokumentovány** (viz níže uvedená specifikace).
- [x] **Možnost testování v CI je výslovně určena** (deterministické příkazy, výslovné
  návratové kódy a strojově čitelné výstupy).

#### Navrhovaný pracovní postup nástroje MCP: `validate_curriculum_change`

##### Cíl

Ověřit změny dokumentace kurikula a stav reprezentativního ukázkového kódu
před sloučením.

##### Vstupy

- `changed_paths: string[]` (povinné) - relativní cesty změněné v PR.
- `run_docs_lint: boolean` (výchozí `true`)
- `run_links_audit: boolean` (výchozí `true`)
- `run_samples: { typescript?: boolean, python?: boolean, java?: boolean }`
  (výchozí: vše `false`)

##### Výstupy

- `status: "ok" | "failed"`
- `checks: Array<{ name: string, command: string, exit_code: number,
  summary: string }>`
- `artifacts: Array<{ type: "log" | "report", path: string }>`
- `failed_checks: string[]`

##### Oprávnění

- Číst soubory pracovního prostoru a zapisovat artefakty vytvořené nástrojem (např. lintovací
  protokoly a protokoly testů) pouze; žádný zápis do `translations/` ani do
  `translated_images/`.
- Spouštět místní příkazy shellu.
- Volitelný přístup k síti pouze pro obnovení balíčků (`npm ci`,
  `python -m pip install`, `mvn` řešení závislostí).
- Žádné oprávnění k odesílání změn, slučování ani úpravám `translations/` ani
  `translated_images/`.

##### Chybové stavy

- `E_NO_INPUT_PATHS`: `changed_paths` prázdný.
- `E_INVALID_PATH`: vstupní cesta vede mimo kořenový adresář úložiště.
- `E_LINT_FAILED`: lintování Markdownu skončí nenulovým stavovým kódem.
- `E_LINK_AUDIT_FAILED`: příkaz pro kontrolu odkazů skončí nenulovým stavovým kódem.
- `E_SAMPLE_TEST_FAILED`: test nebo/sestavení ukázky skončí nenulovým stavovým kódem.
- `E_TIMEOUT`: příkaz překročil nastavený časový limit.

##### Doporučená smlouva CI

Chcete-li automatizovat ověřování, nakonfigurujte úlohu CI, která:

- se spouští při žádostech o začlenění změn do PR, které se týkají `*.md`, ukázkového kódu nebo tohoto souboru.
- Spustí výše uvedené přesné příkazy.
- Uloží protokoly jako artefakty.
- Selže při jakémkoli nenulovém stavovém kódu.

#### Pokud z tohoto úložiště distribuujete server MCP

- [ ] Přečtěte si závěrečný `2026-07-28` protokol změn MCP:
  <https://modelcontextprotocol.io/specification/2026-07-28/changelog>
- [ ] Ověřte, že vybrané vydání SDK podporuje MCP `2026-07-28`:
  <https://modelcontextprotocol.io/docs/sdk>
- [ ] Odstraňte předpoklady o relaci a navázání spojení; každý požadavek považujte za
  samostatný:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle>
- [ ] Odesílejte hlavičky `Mcp-Method` a `Mcp-Name` pro nezpracované požadavky HTTP:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http>
- [ ] Vraťte Invalid Params (`-32602`) pro chybějící prostředek.
- [ ] Migrujte zastaralé funkce Roots, Sampling, Logging a Dynamic Client
  Registration:
  <https://modelcontextprotocol.io/specification/2026-07-28/deprecated>
- [ ] Místo dřívějšího experimentálního API jádra používejte rozšíření Tasks:
  <https://modelcontextprotocol.io/extensions/tasks>
- [ ] Zkontrolujte posílení zabezpečení OAuth a OpenID Connect v autorizaci:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>

### Struktura dokumentace

- **Moduly 00–12**: Základní obsah kurikula v postupném pořadí (modul 12 je `12-tooling`)
- **překlady/**: Jazykové verze (generováno automaticky, neupravujte přímo)
- **translated_images/**: Lokalizované verze obrázků (generováno automaticky)
- **obrázky/**: Zdrojové obrázky a diagramy

### Provádění změn v dokumentaci

1. Upravujte pouze anglické soubory Markdown v kořenových adresářích modulů (00-12)
2. V případě potřeby aktualizujte obrázky v adresáři `images/` adresář
3. Akce GitHub co-op-translator automaticky vygeneruje překlady
4. Překlady se znovu generují při odeslání změn do hlavní větve

### Práce s překlady

- **Automatizovaný překlad**: Pracovní postup GitHub Actions zajišťuje všechny překlady
- **Neupravujte RUČNĚ** soubory v adresáři `translations/` adresář
- Metadata překladu jsou vložena do každého přeloženého souboru
- Podporované jazyky: více než 48 jazyků včetně arabštiny, čínštiny, francouzštiny, němčiny, hindštiny, japonštiny, korejštiny, portugalštiny, ruštiny, španělštiny a mnoha dalších

## Pokyny k testování

### Ověření dokumentace

Protože se jedná především o úložiště dokumentace, testování se zaměřuje na:

1. **Audit vzorů odkazů**: Vypsání odkazů Markdownu ke kontrole

   ```bash
   # List Markdown links (pattern audit)
   find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"
   ```

2. **Ověření ukázek kódu**: Ověření, že se příklady kódu kompilují/spuštění

   ```bash
   # Navigate to specific sample and run its tests
   cd 03-GettingStarted/samples/typescript
   npm install && npm test
   ```

3. **Lintování Markdownu**: Kontrola jednotnosti formátování

   ```bash
   # Use markdownlint if needed
   npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"
   ```

### Testování ukázkových projektů

Každá jazyková ukázka obsahuje vlastní způsob testování:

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

## Pokyny ke stylu kódu

### Styl dokumentace

- Používejte srozumitelný jazyk vhodný pro začátečníky
- Podle potřeby uvádějte příklady kódu ve více jazycích
- Dodržujte osvědčené postupy pro Markdown:
  - Používejte nadpisy ve stylu ATX (`#` syntaxi)
  - Používejte bloky kódu ohraničené zpětnými apostrofy s identifikátory jazyka
  - U obrázků uvádějte popisný alternativní text
  - Udržujte přiměřenou délku řádků (bez pevného limitu, ale s rozumem)

### Styl ukázek kódu

#### TypeScript/JavaScript
- Používejte moduly ES (`import`/`export`)
- Dodržujte konvence přísného režimu TypeScriptu
- Uvádějte typové anotace
- Cilte na ES2022

#### Python
- Dodržujte stylistické pokyny PEP 8
- Podle potřeby používejte typové anotace
- U funkcí a tříd uvádějte docstringy
- Používejte moderní funkce Pythonu (3.10+, což je minimum podporované `mcp` SDK)

#### Java
- Dodržujte konvence Spring Boot
- Používejte funkce Javy 21
- Dodržujte standardní strukturu projektů Maven
- Uvádějte komentáře Javadoc

### Organizace souborů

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

## Sestavení a nasazení

### Nasazení dokumentace

Repozitář používá k hostování dokumentace GitHub Pages nebo podobnou službu (pokud je to relevantní). Změny ve větvi main spouštějí:

1. Pracovní postup překladu (`.github/workflows/co-op-translator.yml`)
2. Automatický překlad všech anglických souborů Markdown
3. Lokalizaci obrázků podle potřeby

### Sestavení není potřeba

Tento repozitář obsahuje především dokumentaci ve formátu Markdown. Základní obsah výukového programu nevyžaduje kompilaci ani sestavení.

### Nasazení ukázkových projektů

Jednotlivé ukázkové projekty mohou obsahovat pokyny k nasazení:
- Viz `03-GettingStarted/09-deployment/` pokyny k nasazení serveru MCP
- Příklady nasazení Azure Container Apps v `11-MCPServerHandsOnLabs/`

## Pokyny pro přispívání

### Postup při žádosti o změnu

1. **Vytvořte fork a naklonujte ho**: Vytvořte fork repozitáře a naklonujte si ho lokálně
2. **Vytvořte větev**: Používejte výstižné názvy větví (např. `fix/typo-module-3`, `add/python-example`)
3. **Proveďte změny**: Upravujte pouze anglické soubory Markdown (nikoli překlady)
4. **Otestujte lokálně**: Ověřte, že se Markdown správně vykresluje
5. **Odešlete žádost o změnu**: Používejte srozumitelné názvy a popisy žádostí o změnu
6. **CLA**: Na výzvu podepište licenční smlouvu pro přispěvatele společnosti Microsoft

### Formát názvu žádosti o změnu

Používejte jasné a výstižné názvy:
- `[Module XX] Brief description` pro změny konkrétního modulu
- `[Samples] Description` pro změny ukázkového kódu
- `[Docs] Description` pro obecné aktualizace dokumentace

### Čím přispívat

- Opravy chyb v dokumentaci nebo ukázkách kódu
- Nové ukázky kódu v dalších jazycích
- Vysvětlení a vylepšení stávajícího obsahu
- Nové případové studie nebo praktické příklady
- Hlášení problémů s nejasným nebo nesprávným obsahem

### Čemu se vyhnout

- Neupravujte přímo soubory v `translations/` adresáři
- Neupravujte `translated_images/` adresář
- Bez předchozí domluvy nepřidávejte velké binární soubory
- Bez koordinace neměňte soubory pracovního postupu překladu

## Další poznámky

### Údržba repozitáře

- **Protokol změn**: Všechny významné změny jsou zaznamenány v `changelog.md`
- **Studijní příručka**: Použijte `study_guide.md` pro přehled navigace výukovým programem
- **Šablony pro hlášení problémů**: Pro hlášení chyb a žádosti o nové funkce používejte šablony GitHubu pro hlášení problémů
- **Kodex chování**: Všichni přispěvatelé musí dodržovat Kodex chování pro open source projekty společnosti Microsoft

### Studijní cesta

Postupujte moduly v uvedeném pořadí (00-12) pro optimální průběh studia:
1. **00-02**: Základy (Úvod, základní pojmy, zabezpečení)
2. **03**: Začínáme s praktickou implementací
3. **04-05**: Praktická implementace a pokročilá témata
4. **06-10**: Komunita, osvědčené postupy a aplikace v reálném světě
5. **11**: Komplexní praktická cvičení zaměřená na integraci databází (13 navazujících praktických cvičení)
6. **12**: Nástroje pro vývoj MCP

### Zdroje podpory

- **Dokumentace**: https://modelcontextprotocol.io/
- **Specifikace**: https://modelcontextprotocol.io/specification/2026-07-28/
- **Komunita a diskuse**: [Microsoft Foundry Discord](https://aka.ms/foundry/discord)
- **Související kurzy**: Další studijní cesty Microsoftu najdete v souboru README.md

### Řešení běžných problémů

**Otázka: Kontrola překladu selhává u mé žádosti o změnu**
Odpověď: Ujistěte se, že jste upravili pouze anglické soubory Markdown v kořenových adresářích modulů, nikoli jejich přeložené verze.

**Otázka: Jak přidám nový jazyk?**
Odpověď: Podporu jazyků spravuje pracovní postup co-op-translator. Otevřete hlášení a proberte přidání nových jazyků.

**Otázka: Ukázky kódu nefungují**
Odpověď: Ujistěte se, že jste postupovali podle pokynů k nastavení v souboru README příslušné ukázky. Zkontrolujte, zda máte nainstalované správné verze závislostí.

**Otázka: Obrázky se nezobrazují**
Odpověď: Ověřte, že cesty k obrázkům jsou relativní a používají lomítka. Obrázky by měly být v `images/` adresáři nebo `translated_images/` u lokalizovaných verzí.

### Aspekty výkonu

- Dokončení pracovního postupu překladu může trvat několik minut
- Velké obrázky je před potvrzením změn vhodné optimalizovat
- Soubory Markdown by měly mít jasné zaměření a přiměřenou velikost
- Pro lepší přenositelnost používejte relativní odkazy

### Správa projektu

Tento projekt dodržuje postupy společnosti Microsoft pro open source:
- Licence MIT pro kód a dokumentaci
- Kodex chování pro open source projekty společnosti Microsoft
- Pro přispívání je vyžadována smlouva CLA
- Bezpečnostní problémy: postupujte podle pokynů v souboru SECURITY.md
- Podpora: zdroje nápovědy najdete v souboru SUPPORT.md

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->