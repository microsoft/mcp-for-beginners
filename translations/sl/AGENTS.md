# AGENTS.md

## Pregled projekta

**MCP za začetnike** je odprt učni kurikulum za spoznavanje protokola Model Context Protocol (MCP) – standardiziranega ogrodja za interakcije med modeli umetne inteligence in odjemalskimi aplikacijami. To skladišče ponuja obsežna učna gradiva s praktičnimi primeri kode v več programskih jezikih.

### Ključne tehnologije

- **Programski jeziki**: C#, Java, JavaScript, TypeScript, Python, Rust
- **Ogrodja in SDK-ji**: 
  - Modularni MCP SDK (`@modelcontextprotocol/server`, `@modelcontextprotocol/client`)
  - Spring Boot (Java)
  - MCP Python SDK 2.x (`MCPServer`, prej FastMCP) za Python
  - LangChain4j (Java)
- **Podatkovne zbirke**: PostgreSQL z razširitvijo pgvector
- **Platforme v oblaku**: Azure (Container Apps, OpenAI, Content Safety, Application Insights)
- **Orodja za gradnjo**: npm, Maven, pip, Cargo
- **Dokumentacija**: Markdown s samodejnim prevajanjem v več jezikov (več kot 48 jezikov)

### Arhitektura

- **13 učnih modulov (00-12)**: Zaporedna učna pot od osnov do naprednih tem
- **Praktične vaje**: Praktične vaje s popolno kodo rešitev v več jezikih
- **Vzorčni projekti**: Delujoče implementacije strežnika in odjemalca MCP
- **Sistem prevajanja**: Samodejni potek dela GitHub Actions za podporo več jezikom
- **Slikovna gradiva**: Osrednji imenik slik s prevedenimi različicami

## Trenutne različice MCP

Preverjeno **2026-12-04 (UTC)** glede na spodaj navedene uradne vire. To so
cilji za migracijo, ne trditev, da so bili vsi vzorci že migrirani.
Stran s specifikacijo in celotna objavljena zgodovina izdaj
oba navajata **2026-07-28** kot najnovejšo stabilno revizijo. Ne uporabljajte
osnutka ali kandidata za izdajo.

| Komponenta | Ciljna različica | Podpora protokolu ali pravilnik izvajalnega okolja | Uradni vir |
|---|---|---|---|
| Specifikacija MCP | `2026-07-28` | Trenutna stabilna revizija | [Specifikacija](https://modelcontextprotocol.io/specification/2026-07-28), [izdaje](https://github.com/modelcontextprotocol/modelcontextprotocol/releases), [dnevnik sprememb](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| Python SDK (`mcp`) | `2.3.0` | Uporabite trenutno `MCPServer` API in preverite ciljni protokol | [Izdaja](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) |
| TypeScript/JavaScript SDK | `2.4.0` | Za nove vzorce uporabite modularne pakete za odjemalca, strežnik in jedro; ne uporabljajte starega prilagojevalnika | [Izdaja](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| TypeScript/Prilagojevalnik JavaScript za Node | `2.1.2` | Izdaje prilagojevalnika imajo lastno zaporedje različic | [Različice paketov SDK](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| C# SDK (`ModelContextProtocol`) | `2.4.1` | Preverite sodobno odkrivanje in pogajanje za vsako zahtevo, ne zgolj različice paketa; različica 2.4.1 (2026-12-04) odpravi serializacijo opombanih vsebin, zapiše uporabniško določene lastnosti z vrednostjo null in odpravi dvojno kodiranje base64 pri vzorčenju; razširitev Tasks je ločen paket `ModelContextProtocol.Extensions.Tasks` 2.4.1 (odvisnost določene različice) | [Izdaja](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1) |
| Java SDK | `2.2.0` | Uporabite `io.modelcontextprotocol.modern`; stari API ni cilj | [Izdaja](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) |
| Spring AI | `2.1.0` | Izrecno izberite `MODERN` ; privzeta stara različica ne dokazuje skladnosti | [Izdaja](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) |
| Rust SDK (`rmcp`) | `3.12.1` | Po migraciji API-ja preverite delovanje s ciljnim protokolom | [Izdaja](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1) |
| Go SDK, če je za nadomestitev potreben Go | `1.9.0` | Podpira ciljno revizijo; drugega jezika ne dodajajte brez razloga, povezanega z določeno lekcijo | [Izdaja](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0) |
| MCP Inspector | `2.18.0` | Uporabite to stabilno izdajo, ne starejše privzete različice iz zrcala paketov | [Izdaja](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0) |
| Nabor testov skladnosti izvornega projekta | `0.2.0-alpha.12` (objava `c37eec888e1c6ff140af79987a40008548b7cc5f`) | Zaklenjeno v [`.github/workflows/conformance.yml`](../../.github/workflows/conformance.yml); pričakovane napake so evidentirane v osnovnem stanju v [`.github/conformance/canonical-expected-failures.yml`](../../.github/conformance/canonical-expected-failures.yml). Predizdajna pripeta različica: oznaka npm `latest` je (`0.1.16`) starejša od `2026-07-28` in zanjo ni nabora zahtev. Ponovno pripnite stabilno izdajo, ko bo ta pokrivala `2026-07-28` | [Skladišče za preverjanje skladnosti](https://github.com/modelcontextprotocol/conformance) |
| Node.js | `26.14.0` | Preverjena najnovejša izdaja LTS; v navodilih za vzorce in v CI uporabite isti cilj | [Kazalo izdaj](https://nodejs.org/dist/index.json) |
| SDK .NET / izvajalno okolje | `10.0.404` / `10.0.15` | Trenutni aktivni kanal LTS; ciljajte na `net10.0` | [Metapodatki izdaje](https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json) |
| Java | `25.0.5.1+2` (Temurin) | Najnovejša družina Java LTS je 25 | [Družine LTS](https://api.adoptium.net/v3/info/available_releases), [izdaja](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2) |
| Python | `3.13.17` | Podprta izdaja CPython, izbrana za ponovljivo preverjanje vzorcev; to ne pomeni, da je 3.13 najnovejša podrazličica | [Izdaje za Windows](https://www.python.org/downloads/windows/), [izdaja](https://www.python.org/downloads/release/python-31317/) |
| Rust | `1.100.1` | Preverjena trenutna stabilna različica prevajalnika | [Manifest stabilnega kanala](https://static.rust-lang.org/dist/channel-rust-stable.toml) |

Vsaka trenutna lekcija in README vzorca morata navajati:

> Ta lekcija uporablja [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kot kontrolni seznam za migracijo uporabite [dnevnik sprememb revizije](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
. Sama nadgradnja SDK-ja ne zadostuje: preizkusite
`server/discover`, metapodatke zahteve, `resultType`, napake različic in vsako
funkcijo, ki jo vzorec izpostavlja. Nadgradite ali zamenjajte vzorce, namesto da bi
staro vedenje protokola predstavljali kot trenutno. Neizogibne ovire jasno navedite in
neizvedena preverjanja označite z **NI PREVERJENO** ter navedite razlog.

Uspešen klic v MCP Inspectorju, uspešna obnovitev paketov in uspešen
scenarij preverjanja skladnosti izvornega projekta odgovarjajo na tri različna vprašanja: »Ali
ta enakovredni sistem odgovori na ta klic?«, »Ali se ti paketi razrešijo?« in »Ali
ta implementacija izpolnjuje preverjanja tega scenarija?«. Enega ne predstavljajte kot dokaz
za drugega.

**Zgodovina revizij:** Prejšnje revizije in analize vrzeli z navedenimi datumi ostanejo v zgodovini
zaradi sledljivosti. Če se novejša revizija ali ta tabela ne ujema s starejšo,
ima novejši vir z datumom prednost. To izrecno navedite, ko posodobite stran,
ki navaja starejšo revizijo, namesto da bi prejšnji zapis izbrisali.

## Ukazi za nastavitev

To skladišče je osredotočeno na dokumentacijo. Večina nastavitev poteka v posameznih vzorčnih projektih in praktičnih vajah.

### Nastavitev skladišča

```bash
# Clone the repository
git clone https://github.com/microsoft/mcp-for-beginners.git
cd mcp-for-beginners
```

### Delo z vzorčnimi projekti

Vzorčni projekti so v imenikih:
- `03-GettingStarted/samples/` - Primeri za posamezne jezike
- `03-GettingStarted/01-first-server/solution/` - Prve implementacije strežnika
- `03-GettingStarted/02-client/solution/` - Implementacije odjemalca
- `11-MCPServerHandsOnLabs/` - Obsežne praktične vaje za integracijo podatkovnih zbirk

Vsak vzorčni projekt vsebuje svoja navodila za nastavitev:

#### Projekti TypeScript/in JavaScript
```bash
cd <project-directory>
npm install
npm start
```

#### Projekti Python
```bash
cd <project-directory>
pip install -r requirements.txt
# or
pip install -e .
python main.py
```

#### Projekti Java
```bash
cd <project-directory>
mvn clean install
mvn spring-boot:run
```

## Potek razvojnega dela

### Pripravljenost za MCP 7-28

#### Kontrolni seznam pripravljenosti skladišča

- [x] **Jasnost za nove sodelavce**: Ta datoteka določa namen skladišča,
  strukturo, pravila za prispevanje in poti za nastavitev vzorcev.
- [x] **Ukazi za gradnjo,/preizkušanje/in lintanje z natančnimi zastavicami**:
  - Lintanje dokumentacije skladišča:
    `npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"`
  - Revizija vzorcev povezav v dokumentaciji skladišča:
    `find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"`
  - Preverjanje vzorca TypeScript:
    `cd 03-GettingStarted/samples/typescript && npm ci && npm test && npm run build`
  - Preverjanje vzorca Python:
    `cd 03-GettingStarted/samples/python && python -m pip install -r requirements.txt "pytest>=9.2.0,<10" && python -m pytest -q`
  - Preverjanje vzorca Java:
    `cd 03-GettingStarted/samples/java/calculator && mvn -B -ntp test verify`
- [x] **En realističen potek dela, ki ga je mogoče spremeniti v orodje MCP**:
  `validate_curriculum_change`
- [x] **Vhodi/in izhodi so izrecno določeni** (glejte spodnjo specifikacijo).
- [x] **Dovoljenja in načini odpovedi so dokumentirani** (glejte spodnjo specifikacijo).
- [x] **Možnost testiranja v CI je jasno določena** (deterministični ukazi, izrecno določene
  izhodne kode in strojno berljivi izhodi).

#### Predlagani potek dela orodja MCP: `validate_curriculum_change`

##### Cilj

Preverjanje sprememb dokumentacije kurikuluma in reprezentativne vzorčne kode
pred združitvijo.

##### Vhodi

- `changed_paths: string[]` (obvezno) - relativne poti do datotek, spremenjenih v PR.
- `run_docs_lint: boolean` (privzeto `true`)
- `run_links_audit: boolean` (privzeto `true`)
- `run_samples: { typescript?: boolean, python?: boolean, java?: boolean }`
  (privzeto vse `false`)

##### Izhodi

- `status: "ok" | "failed"`
- `checks: Array<{ name: string, command: string, exit_code: number,
  summary: string }>`
- `artifacts: Array<{ type: "log" | "report", path: string }>`
- `failed_checks: string[]`

##### Dovoljenja

- Branje datotek delovnega prostora in zapisovanje artefaktov, ustvarjenih z orodjem (npr. poročil
  lintanja, dnevnikov testov) samo; brez zapisovanja v `translations/` ali
  `translated_images/`.
- Izvajanje lokalnih ukazov lupine.
- Neobvezen dostop do omrežja samo za obnovitev paketov (`npm ci`,
  `python -m pip install`, `mvn` razreševanje odvisnosti).
- Brez dovoljenja za potiskanje, združevanje ali spreminjanje `translations/` ali
  `translated_images/`.

##### Načini odpovedi

- `E_NO_INPUT_PATHS`: `changed_paths` prazno.
- `E_INVALID_PATH`: vhodna pot seže zunaj korena skladišča.
- `E_LINT_FAILED`: lintanje Markdowna se konča z neničelno kodo.
- `E_LINK_AUDIT_FAILED`: ukaz za revizijo povezav se konča z neničelno kodo.
- `E_SAMPLE_TEST_FAILED`: preizkus vzorca/ali gradnja se konča z neničelno kodo.
- `E_TIMEOUT`: ukaz je presegel nastavljeno časovno omejitev.

##### Priporočena pogodba CI

Za avtomatizacijo preverjanja nastavite opravilo CI, ki:

- se sproži ob zahtevah za vključitev sprememb, ki zadevajo `*.md`, vzorčno kodo ali to datoteko.
- Zažene zgoraj navedene natančne ukaze.
- Shrani dnevnike kot artefakte.
- Neuspešno zaključi opravilo ob kateri koli neničelni izhodni kodi.

#### Če iz tega skladišča objavite strežnik MCP

- [ ] Preberite končni dnevnik sprememb MCP `2026-07-28` :
  <https://modelcontextprotocol.io/specification/2026-07-28/changelog>
- [ ] Preverite, ali izbrana izdaja SDK-ja podpira MCP `2026-07-28`:
  <https://modelcontextprotocol.io/docs/sdk>
- [ ] Odstranite predpostavke o sejah in rokovanju; vsako zahtevo obravnavajte kot
  samostojno:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle>
- [ ] Za surove zahteve HTTP pošljite `Mcp-Method` in `Mcp-Name` glave:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http>
- [ ] Za manjkajoči vir vrnite Invalid Params (`-32602`) .
- [ ] Migrirajte zastarele Roots, Sampling, Logging in Dynamic Client Registration:
  Namesto nekdanjega eksperimentalnega API-ja jedra uporabite razširitev Tasks:
  <https://modelcontextprotocol.io/specification/2026-07-28/deprecated>
- [ ] Preglejte utrjevanje avtorizacije za OAuth in OpenID Connect:
  <https://modelcontextprotocol.io/extensions/tasks>
- [ ] Preglejte avtorizacijo za utrjevanje OAuth in OpenID Connect:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>

### Struktura dokumentacije

- **Moduli 00–12**: Osrednja vsebina kurikuluma v zaporednem vrstnem redu (modul 12 je `12-tooling`)
- **prevodi/**: Različice za posamezne jezike (ustvarjene samodejno; ne urejajte neposredno)
- **translated_images/**: Lokalizirane različice slik (ustvarjene samodejno)
- **slike/**: Izvorne slike in diagrami

### Spreminjanje dokumentacije

1. Urejajte samo angleške datoteke Markdown v korenskih imenikih modulov (00-12)
2. Po potrebi posodobite slike v imeniku `images/` .
3. Dejanje GitHub co-op-translator bo samodejno ustvarilo prevode
4. Prevodi se znova ustvarijo ob potisku v glavno vejo

### Delo s prevodi

- **Samodejno prevajanje**: Potek dela GitHub Actions obravnava vse prevode
- **NE urejajte ročno datotek** v imeniku `translations/` .
- Metapodatki prevoda so vdelani v vsako prevedeno datoteko
- Podprtih je več kot 48 jezikov, med njimi arabščina, kitajščina, francoščina, nemščina, hindijščina, japonščina, korejščina, portugalščina, ruščina, španščina in številni drugi

## Navodila za preizkušanje

### Preverjanje dokumentacije

Ker gre predvsem za skladišče dokumentacije, se preizkušanje osredotoča na:

1. **Revizija vzorcev povezav**: Prikažite povezave Markdown za pregled

   ```bash
   # List Markdown links (pattern audit)
   find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"
   ```

2. **Preverjanje vzorčne kode**: Preverite, ali se primeri kode prevedejo/in zaženejo

   ```bash
   # Navigate to specific sample and run its tests
   cd 03-GettingStarted/samples/typescript
   npm install && npm test
   ```

3. **Lintanje Markdowna**: Preverite doslednost oblikovanja

   ```bash
   # Use markdownlint if needed
   npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"
   ```

### Preizkušanje vzorčnih projektov

Vsak vzorec za posamezen jezik vključuje svoj pristop k preizkušanju:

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

## Smernice za slog kode

### Slog dokumentacije

- Uporabljajte jasen jezik, primeren za začetnike
- Kjer je primerno, vključite primere kode v več jezikih
- Upoštevajte najboljše prakse za Markdown:
  - Uporabljajte naslove v slogu ATX (`#` sintakso)
  - Uporabljajte ograjene bloke kode z oznakami jezikov
  - Slike opremite z opisnim nadomestnim besedilom
  - Dolžine vrstic naj bodo razumne (stroge omejitve ni, vendar bodite razumni)

### Slog vzorcev kode

#### TypeScript/JavaScript
- Uporabljajte module ES (`import`/`export`)
- Upoštevajte konvencije strogega načina TypeScripta
- Vključite opombe o tipih
- Ciljajte na ES2022

#### Python
- Upoštevajte slogovne smernice PEP 8
- Kjer je primerno, uporabljajte namige za tipe
- Za funkcije in razrede vključite dokumentacijske nize
- Uporabljajte sodobne funkcije Pythona (3.10 ali novejša, kar je najstarejša podprta različica v `mcp` SDK)

#### Java
- Upoštevajte konvencije Spring Boota
- Uporabljajte funkcije Jave 21
- Upoštevajte standardno strukturo projekta Maven
- Vključite komentarje Javadoc

### Organizacija datotek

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

## Gradnja in uvajanje

### Uvajanje dokumentacije

Skladišče za gostovanje dokumentacije uporablja GitHub Pages ali podobno storitev (če je to primerno). Spremembe v glavni veji sprožijo:

1. Potek dela za prevajanje (`.github/workflows/co-op-translator.yml`)
2. Samodejno prevajanje vseh datotek Markdown v angleščini
3. Po potrebi lokalizacijo slik

### Postopek gradnje ni potreben

To skladišče vsebuje predvsem dokumentacijo v Markdownu. Za vsebino osnovnega učnega načrta ni potrebno prevajanje ali grajenje.

### Uvajanje vzorčnih projektov

Posamezni vzorčni projekti lahko vsebujejo navodila za uvajanje:
- Glejte `03-GettingStarted/09-deployment/` za navodila za uvajanje strežnika MCP
- primeri uvajanja v Azure Container Apps v `11-MCPServerHandsOnLabs/`

## Smernice za prispevanje

### Postopek za zahteve za združitev

1. **Razvejite skladišče in ga klonirajte**: Razvejite skladišče in lokalno klonirajte svojo vejo
2. **Ustvarite vejo**: Uporabljajte opisna imena vej (npr. `fix/typo-module-3`, `add/python-example`)
3. **Izvedite spremembe**: Urejajte samo datoteke Markdown v angleščini (ne prevodov)
4. **Preizkusite lokalno**: Preverite, ali je prikaz Markdowna pravilen
5. **Pošljite zahtevo za združitev**: Uporabljajte jasne naslove in opise zahtev za združitev
6. **CLA**: Ko ste pozvani, podpišite Microsoftovo licenčno pogodbo za sodelavce

### Oblika naslova zahteve za združitev

Uporabljajte jasne in opisne naslove:
- `[Module XX] Brief description` za spremembe, specifične za modul
- `[Samples] Description` za spremembe vzorčne kode
- `[Docs] Description` za splošne posodobitve dokumentacije

### Kaj prispevati

- Popravki napak v dokumentaciji ali vzorcih kode
- Novi primeri kode v dodatnih jezikih
- Pojasnila in izboljšave obstoječe vsebine
- Nove študije primerov ali praktični primeri
- Prijave težav zaradi nejasne ali napačne vsebine

### Česa NE početi

- Ne urejajte neposredno datotek v imeniku `translations/` imenik
- Ne urejajte imenika `translated_images/` imenik
- Brez predhodnega dogovora ne dodajajte velikih binarnih datotek
- Brez uskladitve ne spreminjajte datotek poteka dela za prevajanje

## Dodatne opombe

### Vzdrževanje skladišča

- **Dnevnik sprememb**: Vse pomembne spremembe so dokumentirane v `changelog.md`
- **Učni vodnik**: Uporabite `study_guide.md` za pregled krmarjenja po učnem načrtu
- **Predloge za težave**: Za prijave napak in zahteve za nove funkcije uporabite predloge za težave v GitHubu
- **Kodeks ravnanja**: Vsi sodelavci morajo upoštevati Microsoftov kodeks ravnanja za odprto kodo

### Učna pot

Module obravnavajte v zaporednem vrstnem redu (00-12) za optimalno učenje:
1. **00-02**: Osnove (Uvod, ključni koncepti, varnost)
2. **03**: Uvod v praktično izvedbo
3. **04-05**: Praktična izvedba in napredne teme
4. **06-10**: Skupnost, najboljše prakse in uporaba v resničnem svetu
5. **11**: Celovite vaje za integracijo podatkovnih zbirk (13 zaporednih vaj)
6. **12**: Orodja za razvoj MCP

### Viri podpore

- **Dokumentacija**: https://modelcontextprotocol.io/
- **Specifikacija**: https://modelcontextprotocol.io/specification/2026-07-28/
- **Skupnost in razprave**: [Microsoft Foundry Discord](https://aka.ms/foundry/discord)
- **Sorodni tečaji**: Za druge Microsoftove učne poti glejte README.md

### Pogoste težave in rešitve

**V: Preverjanje prevoda moje zahteve za združitev ni uspešno**
O: Prepričajte se, da ste urejali samo angleške datoteke Markdown v korenskih imenikih modulov, ne pa prevedenih različic.

**V: Kako dodam nov jezik?**
O: Podpora za jezike se upravlja prek poteka dela co-op-translator. Odprite prijavo, da se pogovorite o dodajanju novih jezikov.

**V: Vzorci kode ne delujejo**
O: Prepričajte se, da ste upoštevali navodila za nastavitev v datoteki README za posamezni vzorec. Preverite, ali imate nameščene pravilne različice odvisnosti.

**V: Slike niso prikazane**
O: Preverite, ali so poti do slik relativne in uporabljajo poševnice v desno. Slike naj bodo v imeniku `images/` ali `translated_images/` za lokalizirane različice.

### Upoštevanje učinkovitosti

- Postopek prevajanja lahko traja več minut
- Velike slike je treba pred potrditvijo optimizirati
- Posamezne datoteke Markdown naj bodo osredotočene in razumne velikosti
- Za večjo prenosljivost uporabljajte relativne povezave

### Upravljanje projekta

Ta projekt upošteva Microsoftove prakse za odprto kodo:
- Licenca MIT za kodo in dokumentacijo
- Microsoftov kodeks ravnanja za odprto kodo
- Za prispevke je potrebna CLA
- Varnostne težave: upoštevajte smernice v datoteki SECURITY.md
- Podpora: za vire pomoči glejte SUPPORT.md

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->