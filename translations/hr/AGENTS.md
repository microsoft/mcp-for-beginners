# AGENTS.md

## Pregled projekta

**MCP za početnike** otvoreni je obrazovni kurikulum za učenje Model Context Protocol (MCP) - standardiziranog okvira za interakcije između modela umjetne inteligencije i klijentskih aplikacija. Ovo spremište pruža sveobuhvatne materijale za učenje s praktičnim primjerima koda u više programskih jezika.

### Ključne tehnologije

- **Programski jezici**: C#, Java, JavaScript, TypeScript, Python, Rust
- **Okviri i SDK-ovi**: 
  - Modularni MCP SDK (`@modelcontextprotocol/server`, `@modelcontextprotocol/client`)
  - Spring Boot (Java)
  - MCP Python SDK 2.x (`MCPServer`, ranije FastMCP) za Python
  - LangChain4j (Java)
- **Baze podataka**: PostgreSQL s proširenjem pgvector
- **Platforme u oblaku**: Azure (Container Apps, OpenAI, Content Safety, Application Insights)
- **Alati za izgradnju**: npm, Maven, pip, Cargo
- **Dokumentacija**: Markdown s automatiziranim prijevodom na više jezika (više od 48 jezika)

### Arhitektura

- **13 modula kurikuluma (00-12)**: Sekvencijski put učenja od osnova do naprednih tema
- **Praktični laboratoriji**: Praktične vježbe s potpunim kodom rješenja na više jezika
- **Ogledni projekti**: Funkcionalne implementacije MCP poslužitelja i klijenta
- **Sustav prevođenja**: Automatizirani tijek rada GitHub Actionsa za podršku više jezika
- **Slikovni resursi**: Centralizirani direktorij slika s prevedenim inačicama

## Trenutačne verzije MCP-a

Provjereno **2026-12-04 (UTC)** u odnosu na službene izvore u nastavku. To su
ciljne verzije za migraciju, a ne tvrdnja da je svaki primjer već migriran.
Odredišna stranica specifikacije i potpuna povijest objavljenih izdanja
obje navode **2026-07-28** kao najnoviju stabilnu reviziju. Nemojte ciljati
nacrt ili kandidata za izdanje.

| Komponenta | Ciljana verzija | Podrška protokola ili pravila za okruženje izvođenja | Službeni izvor |
|---|---|---|---|
| Specifikacija MCP-a | `2026-07-28` | Trenutačna stabilna revizija | [Specifikacija](https://modelcontextprotocol.io/specification/2026-07-28), [izdanja](https://github.com/modelcontextprotocol/modelcontextprotocol/releases), [zapis promjena](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| Python SDK (`mcp`) | `2.3.0` | Upotrijebite aktualni `MCPServer` API i provjerite ciljni protokol | [Izdanje](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) |
| TypeScript/JavaScript SDK | `2.4.0` | Upotrijebite modularne pakete klijenta, poslužitelja i jezgre; za nove primjere nemojte koristiti zastarjeli adapter | [Izdanje](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| TypeScript/JavaScript Node adapter | `2.1.2` | Izdanja adaptera imaju vlastiti slijed verzija | [Verzije SDK paketa](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| C# SDK (`ModelContextProtocol`) | `2.4.1` | Provjerite suvremeno otkrivanje i pregovaranje za svaki zahtjev, a ne samo verziju paketa; 2.4.1 (2026-12-04) ispravlja serijalizaciju sadržaja s anotacijama, zapisuje null svojstva definirana korisnikom i ispravlja dvostruki base64 u uzorkovanju; proširenje Tasks zaseban je `ModelContextProtocol.Extensions.Tasks` paket verzije 2.4.1 (ovisnost s točno određenom verzijom) | [Izdanje](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1) |
| Java SDK | `2.2.0` | Upotrijebite `io.modelcontextprotocol.modern`; zastarjeli API nije cilj | [Izdanje](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) |
| Spring AI | `2.1.0` | Odaberite `MODERN` izričito; zadana zastarjela postavka ne dokazuje sukladnost | [Izdanje](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) |
| Rust SDK (`rmcp`) | `3.12.1` | Nakon migracije API-ja provjerite ponašanje za ciljni protokol | [Izdanje](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1) |
| Go SDK, ako zamjena zahtijeva Go | `1.9.0` | Podržava ciljnu reviziju; nemojte dodavati drugi jezik bez razloga specifičnog za lekciju | [Izdanje](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0) |
| MCP Inspector | `2.18.0` | Upotrijebite ovo stabilno izdanje, a ne stariju zadanu verziju iz zrcala paketa | [Izdanje](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0) |
| Nizvodni skup testova sukladnosti | `0.2.0-alpha.12` (commit `c37eec888e1c6ff140af79987a40008548b7cc5f`) | Fiksirano u [`.github/workflows/conformance.yml`](../../.github/workflows/conformance.yml); očekivani neuspjesi navedeni su u osnovnom skupu. [`.github/conformance/canonical-expected-failures.yml`](../../.github/conformance/canonical-expected-failures.yml)Predizdanje na koje se upućuje: npm `latest` oznaka (`0.1.16`) prethodi `2026-07-28` i za njega nema skupa zahtjeva. Ponovno fiksirajte verziju na stabilno izdanje kad bude obuhvaćalo `2026-07-28` | [Repozitorij sukladnosti](https://github.com/modelcontextprotocol/conformance) |
| Node.js | `26.14.0` | Provjereno najnovije LTS izdanje; upotrijebite isti cilj u uputama za primjere i u CI-ju | [Indeks izdanja](https://nodejs.org/dist/index.json) |
| .NET SDK / okruženje izvođenja | `10.0.404` / `10.0.15` | Trenutačni aktivni LTS kanal; ciljajte `net10.0` | [Metapodaci izdanja](https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json) |
| Java | `25.0.5.1+2` (Temurin) | Najnovija LTS obitelj Jave je 25 | [LTS obitelji](https://api.adoptium.net/v3/info/available_releases), [izdanje](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2) |
| Python | `3.13.17` | Podržano izdanje CPythona odabrano za ponovljivu provjeru primjera; ne tvrdi se da je 3.13 najnovije manje izdanje | [Izdanja za Windows](https://www.python.org/downloads/windows/), [izdanje](https://www.python.org/downloads/release/python-31317/) |
| Rust | `1.100.1` | Provjerena trenutačna stabilna verzija prevoditelja | [Manifest stabilnog kanala](https://static.rust-lang.org/dist/channel-rust-stable.toml) |

Svaka aktualna lekcija i README oglednog projekta moraju navesti:

> Ova lekcija cilja [specifikaciju MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Upotrijebite [zapis promjena revizije](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
kao kontrolni popis za migraciju. Sama nadogradnja SDK-a nije dovoljna: isprobajte
`server/discover`, metapodatke zahtjeva, `resultType`, pogreške verzija i svaku
značajku koju primjer izlaže. Nadogradite ili zamijenite primjere umjesto da prikazujete
zastarjelo ponašanje protokola kao aktualno. Neizbježne prepreke jasno istaknite i
označite neizvršene provjere kao **NEPROVJERENO** uz navođenje razloga.

Uspješan poziv u MCP Inspectoru, uspješno vraćanje paketa i prolaz
scenarija nizvodnog skupa testova sukladnosti odgovaraju na tri različita pitanja: „odgovara li ovaj
sudionik na ovaj poziv?”, „mogu li se razriješiti ovi paketi?” i „zadovoljava li ova
implementacija provjere ovog scenarija?”. Nemojte jedno prikazivati kao dokaz
za drugo.

**Povijest revizija:** Ranije datirane revizije i analize nedostataka ostaju u povijesti
radi sljedivosti. Ako se novija revizija ili ova tablica ne slaže sa starijom,
noviji datirani izvor ima prednost. To izričito navedite prilikom ažuriranja
stranice koja citira stariju reviziju, umjesto da izbrišete raniji zapis.

## Naredbe za postavljanje

Ovo je spremište usmjereno na dokumentaciju. Većina postavljanja odvija se unutar pojedinačnih oglednih projekata i laboratorijskih vježbi.

### Postavljanje spremišta

```bash
# Clone the repository
git clone https://github.com/microsoft/mcp-for-beginners.git
cd mcp-for-beginners
```

### Rad s oglednim projektima

Ogledni projekti nalaze se u:
- `03-GettingStarted/samples/` - primjerima specifičnima za jezik
- `03-GettingStarted/01-first-server/solution/` - prvim implementacijama poslužitelja
- `03-GettingStarted/02-client/solution/` - implementacijama klijenta
- `11-MCPServerHandsOnLabs/` - sveobuhvatnim laboratorijskim vježbama integracije s bazom podataka

Svaki ogledni projekt sadrži vlastite upute za postavljanje:

#### TypeScript/i JavaScript projekti
```bash
cd <project-directory>
npm install
npm start
```

#### Python projekti
```bash
cd <project-directory>
pip install -r requirements.txt
# or
pip install -e .
python main.py
```

#### Java projekti
```bash
cd <project-directory>
mvn clean install
mvn spring-boot:run
```

## Tijek rada za razvoj

### Spremnost za MCP 7-28

#### Kontrolni popis spremnosti spremišta

- [x] **Jasne upute za nove suradnike**: Ova datoteka definira svrhu spremišta,
  strukturu, pravila za doprinos i putanje za postavljanje oglednih projekata.
- [x] **Naredbe za izgradnju/testiranje/i lintiranje s točnim zastavicama**:
  - Lintiranje dokumentacije spremišta:
    `npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"`
  - Provjera uzoraka poveznica u dokumentaciji spremišta:
    `find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"`
  - Provjera TypeScript oglednih projekata:
    `cd 03-GettingStarted/samples/typescript && npm ci && npm test && npm run build`
  - Provjera Python oglednih projekata:
    `cd 03-GettingStarted/samples/python && python -m pip install -r requirements.txt "pytest>=9.2.0,<10" && python -m pytest -q`
  - Provjera Java oglednih projekata:
    `cd 03-GettingStarted/samples/java/calculator && mvn -B -ntp test verify`
- [x] **Jedan realističan tijek rada koji se može pretvoriti u MCP alat**:
  `validate_curriculum_change`
- [x] **Ulazi/i izlazi jasno su definirani** (vidi specifikaciju u nastavku).
- [x] **Dopuštenja i načini kvara dokumentirani su** (vidi specifikaciju u nastavku).
- [x] **Mogućnost testiranja u CI-ju izričito je navedena** (determinističke naredbe, izričiti
  izlazni kodovi i strojno čitljivi izlazi).

#### Predloženi tijek rada za MCP alat: `validate_curriculum_change`

##### Cilj

Provjeriti promjene u dokumentaciji kurikuluma i stanje
zdravlja reprezentativnog oglednog koda prije spajanja.

##### Ulazi

- `changed_paths: string[]` (obavezno) - relativne putanje datoteka promijenjenih u PR-u.
- `run_docs_lint: boolean` (zadano `true`)
- `run_links_audit: boolean` (zadano `true`)
- `run_samples: { typescript?: boolean, python?: boolean, java?: boolean }`
  (zadano: sve `false`)

##### Izlazi

- `status: "ok" | "failed"`
- `checks: Array<{ name: string, command: string, exit_code: number,
  summary: string }>`
- `artifacts: Array<{ type: "log" | "report", path: string }>`
- `failed_checks: string[]`

##### Dopuštenja

- Čitanje datoteka radnog prostora i zapisivanje artefakata koje generira alat (npr. izvješća lintiranja
  i zapisnici testova) isključivo; nema zapisivanja u `translations/` ili
  `translated_images/`.
- Izvršavanje lokalnih naredbi ljuske.
- Neobavezni mrežni pristup samo za vraćanje paketa (`npm ci`,
  `python -m pip install`, `mvn` razrješenje ovisnosti).
- Nema dopuštenja za slanje promjena, spajanje ili izmjenu `translations/` ili
  `translated_images/`.

##### Načini kvara

- `E_NO_INPUT_PATHS`: `changed_paths` prazno.
- `E_INVALID_PATH`: ulazna putanja izlazi izvan korijena spremišta.
- `E_LINT_FAILED`: lintiranje Markdowna završava ne-nultim izlaznim kodom.
- `E_LINK_AUDIT_FAILED`: naredba za provjeru poveznica završava ne-nultim izlaznim kodom.
- `E_SAMPLE_TEST_FAILED`: test oglednog projekta/ili izgradnja završava ne-nultim izlaznim kodom.
- `E_TIMEOUT`: naredba je prekoračila konfigurirano vremensko ograničenje.

##### Preporučeni ugovor za CI

Za automatizaciju provjere konfigurirajte CI zadatak koji:

- Pokreće se na zahtjevima za povlačenje koji obuhvaćaju `*.md`, ogledni kod ili ovu datoteku.
- Izvršava gore navedene točne naredbe.
- Pohranjuje zapisnike kao artefakte.
- Neuspješno završava zadatak pri bilo kojem ne-nultom izlaznom kodu.

#### Ako iz ovog spremišta isporučujete MCP poslužitelj

- [ ] Pročitajte završni MCP `2026-07-28` zapis promjena:
  <https://modelcontextprotocol.io/specification/2026-07-28/changelog>
- [ ] Provjerite podržava li odabrano izdanje SDK-a MCP `2026-07-28`:
  <https://modelcontextprotocol.io/docs/sdk>
- [ ] Uklonite pretpostavke o sesiji i rukovanju; svaki zahtjev tretirajte kao
  samostalan:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle>
- [ ] Šaljite `Mcp-Method` i `Mcp-Name` zaglavlja za neobrađene HTTP zahtjeve:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http>
- [ ] Vratite Invalid Params (`-32602`) ako nedostaje resurs.
- [ ] Migrirajte zastarjele korijene, uzorkovanje, zapisivanje i dinamičku registraciju
  klijenata:
  <https://modelcontextprotocol.io/specification/2026-07-28/deprecated>
- [ ] Upotrijebite proširenje Tasks umjesto nekadašnjeg eksperimentalnog osnovnog API-ja:
  <https://modelcontextprotocol.io/extensions/tasks>
- [ ] Pregledajte autorizaciju radi pooštravanja OAutha i OpenID Connecta:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>

### Struktura dokumentacije

- **Moduli 00-12**: Sadržaj temeljnog kurikuluma u sekvencijskom redoslijedu (modul 12 je `12-tooling`)
- **prijevodi/**: Inačice specifične za jezik (automatski se generiraju; nemojte ih izravno uređivati)
- **translated_images/**: Lokalizirane inačice slika (automatski se generiraju)
- **slike/**: Izvorne slike i dijagrami

### Izmjene dokumentacije

1. Uređujte samo engleske Markdown datoteke u korijenskim direktorijima modula (00-12)
2. Po potrebi ažurirajte slike u direktoriju `images/` direktoriju
3. GitHub Action co-op-translator automatski će generirati prijevode
4. Prijevodi se ponovno generiraju pri slanju promjena u granu main

### Rad s prijevodima

- **Automatizirano prevođenje**: Tijek rada GitHub Actionsa obrađuje sve prijevode
- **NEMOJTE ručno uređivati** datoteke u `translations/` direktoriju
- Metapodaci prijevoda ugrađeni su u svaku prevedenu datoteku
- Podržano je više od 48 jezika, uključujući arapski, kineski, francuski, njemački, hindski, japanski, korejski, portugalski, ruski, španjolski i mnoge druge

## Upute za testiranje

### Provjera valjanosti dokumentacije

Budući da je ovo ponajprije spremište dokumentacije, testiranje je usmjereno na:

1. **Provjera uzoraka poveznica**: Ispis Markdown poveznica za pregled

   ```bash
   # List Markdown links (pattern audit)
   find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"
   ```

2. **Provjera oglednih primjera koda**: Provjera kompiliraju li se primjeri koda/pokretanje

   ```bash
   # Navigate to specific sample and run its tests
   cd 03-GettingStarted/samples/typescript
   npm install && npm test
   ```

3. **Lintiranje Markdowna**: Provjera dosljednosti oblikovanja

   ```bash
   # Use markdownlint if needed
   npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"
   ```

### Testiranje oglednih projekata

Svaki ogledni projekt specifičan za jezik uključuje vlastiti pristup testiranju:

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

## Smjernice za stil koda

### Stil dokumentacije

- Upotrebljavajte jasan jezik prilagođen početnicima
- Uključite primjere koda na više jezika gdje je to primjenjivo
- Pridržavajte se najboljih praksi za Markdown:
  - Upotrebljavajte naslove u ATX stilu (`#` sintaksa)
  - Upotrebljavajte blokove koda omeđene trostrukim obrnutim navodnicima s identifikatorima jezika
  - Dodajte opisni zamjenski tekst slikama
  - Neka duljina redaka bude razumna (nema strogog ograničenja, ali budite razumni)

### Stil primjera koda

#### TypeScript/JavaScript
- Upotrebljavajte ES module (`import`/`export`)
- Pridržavajte se konvencija strogog načina rada TypeScripta
- Uključite anotacije tipova
- Ciljajte na ES2022

#### Python
- Pridržavajte se smjernica za stil PEP 8
- Upotrebljavajte savjete za tipove gdje je to primjereno
- Uključite docstringove za funkcije i klase
- Upotrebljavajte moderne značajke Pythona (3.10+, najstarija podržana verzija za `mcp` SDK)

#### Java
- Pridržavajte se konvencija Spring Boota
- Upotrebljavajte značajke Jave 21
- Pridržavajte se standardne strukture Maven projekta
- Uključite komentare Javadoc

### Organizacija datoteka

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

## Izrada i implementacija

### Implementacija dokumentacije

Repozitorij upotrebljava GitHub Pages ili sličnu uslugu za hosting dokumentacije (ako je primjenjivo). Promjene u glavnoj grani pokreću:

1. Tijek rada za prijevod (`.github/workflows/co-op-translator.yml`)
2. Automatizirani prijevod svih engleskih Markdown datoteka
3. Lokalizacija slika prema potrebi

### Nije potreban postupak izrade

Ovaj repozitorij uglavnom sadrži dokumentaciju u formatu Markdown. Za sadržaj osnovnog kurikuluma nije potreban korak kompilacije ni izrade.

### Implementacija oglednog projekta

Pojedinačni ogledni projekti mogu sadržavati upute za implementaciju:
- Pogledajte `03-GettingStarted/09-deployment/` za upute za implementaciju MCP poslužitelja
- Primjeri implementacije za Azure Container Apps u `11-MCPServerHandsOnLabs/`

## Smjernice za doprinos

### Postupak za zahtjeve za povlačenje

1. **Izradite račvu i klonirajte je**: Izradite račvu repozitorija i klonirajte je lokalno
2. **Izradite granu**: Upotrebljavajte opisne nazive grana (npr. `fix/typo-module-3`, `add/python-example`)
3. **Unesite promjene**: Uređujte samo engleske Markdown datoteke (ne prijevode)
4. **Testirajte lokalno**: Provjerite prikazuje li se Markdown ispravno
5. **Pošaljite zahtjev za povlačenje**: Upotrebljavajte jasne naslove i opise zahtjeva za povlačenje
6. **CLA**: Potpišite Microsoftov licencni ugovor za suradnike kada se to od vas zatraži

### Format naslova zahtjeva za povlačenje

Upotrebljavajte jasne i opisne naslove:
- `[Module XX] Brief description` za promjene specifične za modul
- `[Samples] Description` za promjene oglednog koda
- `[Docs] Description` za općenita ažuriranja dokumentacije

### Čemu možete doprinijeti

- Ispravci pogrešaka u dokumentaciji ili oglednom kodu
- Novi primjeri koda na dodatnim jezicima
- Pojašnjenja i poboljšanja postojećeg sadržaja
- Nove studije slučaja ili praktični primjeri
- Prijave problema s nejasnim ili netočnim sadržajem

### Što ne treba raditi

- Nemojte izravno uređivati datoteke u `translations/` direktoriju
- Nemojte uređivati `translated_images/` direktorij
- Nemojte dodavati velike binarne datoteke bez prethodnog razgovora
- Nemojte mijenjati datoteke tijeka rada za prijevod bez prethodnog dogovora

## Dodatne napomene

### Održavanje repozitorija

- **Dnevnik promjena**: Sve značajne promjene dokumentirane su u `changelog.md`
- **Vodič za učenje**: Upotrebljavajte `study_guide.md` za pregled navigacije kroz kurikulum
- **Predlošci za prijavu problema**: Za prijave pogrešaka i zahtjeve za značajkama upotrebljavajte predloške za prijavu problema na GitHubu
- **Kodeks ponašanja**: Svi suradnici moraju se pridržavati Microsoftova kodeksa ponašanja za otvoreni kod

### Put učenja

Prođite module redom (00-12) za optimalno učenje:
1. **00-02**: Osnove (Uvod, temeljni koncepti, sigurnost)
2. **03**: Početak uz praktičnu implementaciju
3. **04-05**: Praktična implementacija i napredne teme
4. **06-10**: Zajednica, najbolje prakse i primjene u stvarnom svijetu
5. **11**: Sveobuhvatne vježbe integracije baze podataka (13 uzastopnih vježbi)
6. **12**: Alati za razvoj MCP-a

### Resursi za podršku

- **Dokumentacija**: https://modelcontextprotocol.io/
- **Specifikacija**: https://modelcontextprotocol.io/specification/2026-07-28/
- **Zajednica i rasprave**: [Microsoft Foundry Discord](https://aka.ms/foundry/discord)
- **Povezani tečajevi**: Ostale Microsoftove putove učenja potražite u datoteci README.md

### Uobičajeno otklanjanje poteškoća

**P: Provjera prijevoda ne prolazi za moj zahtjev za povlačenje**
O: Provjerite jeste li uređivali samo engleske Markdown datoteke u korijenskim direktorijima modula, a ne prevedene verzije.

**P: Kako mogu dodati novi jezik?**
O: Podrškom za jezike upravlja se putem tijeka rada co-op-translator. Otvorite problem kako biste raspravili o dodavanju novih jezika.

**P: Ogledni kod ne radi**
O: Provjerite jeste li slijedili upute za postavljanje u datoteci README konkretnog oglednog projekta. Provjerite jesu li instalirane ispravne verzije ovisnosti.

**P: Slike se ne prikazuju**
O: Provjerite jesu li putanje do slika relativne i upotrebljavaju li kose crte. Slike bi se trebale nalaziti u direktoriju `images/` ili u `translated_images/` za lokalizirane verzije.

### Razmatranja o performansama

- Tijek rada za prijevod može potrajati nekoliko minuta
- Velike slike treba optimizirati prije predaje promjena
- Neka pojedinačne Markdown datoteke budu usredotočene na temu i razumne veličine
- Upotrebljavajte relativne poveznice radi bolje prenosivosti

### Upravljanje projektom

Ovaj projekt slijedi Microsoftove prakse za otvoreni kod:
- Licenca MIT za kod i dokumentaciju
- Microsoftov kodeks ponašanja za otvoreni kod
- Za doprinose je potreban CLA
- Sigurnosni problemi: slijedite smjernice u datoteci SECURITY.md
- Podrška: resurse za pomoć potražite u datoteci SUPPORT.md

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->