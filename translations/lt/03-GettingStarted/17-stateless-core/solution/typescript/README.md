# Būsenos neturintis „TypeScript“ branduolys

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sužinokite apie šiuolaikinį derybų mechanizmą, kiekvieno kvietimo metaduomenis, aiškias rankenas ir ciklinį
maršrutizavimą. Prieš paleisdami HTTP režimą, perskaitykite [pamoką ir įspėjimą apie tik vietinę tapatybę](../../README.md)
.

## Būtinosios sąlygos ir sąranka

Standartinės bibliotekos testų vykdyklei naudokite „Node.js 26.14.0“ ir „Python 3.13.17“.
Šiame kataloge:

```powershell
npm ci
npm run build
```

Modulinio kliento/serverio/branduolio paketų versija nustatyta į 2.4.0, „Node“ adapterio – į
2.1.2, „Zod“ – į 4.6.7, o „TypeScript“ – į 6.0.3. Minimali modulinio SDK versija
yra 2.0.0; pavyzdyje naudojamas naujesnis saugyklos tikslas.

Šis `cross-spawn` perrašymas pririša prie pirminės 7.1.1 laidos įrašo
`f408280b07671b1c24d22c7282259016da80403a`, laikantis saugyklos susitarimo
dėl pataisytos „Windows“ procesų paleidimo priklausomybės. npm patikrina
užrakto failo archyvo vientisumą; TLS apėjimo nereikia.

## Paleidimas

```powershell
npm run client
```

Klientas išbando tikrą STDIO serverį, naudodamas automatinį derybų mechanizmą, palaikantį tik naująją versiją.
Tikėkitės aptikimo, dviejų įrankių pavadinimų ir rezultato, kuriame yra `guide`.

Jei norite naudoti HTTP, palikite šį serverį veikiantį:

```powershell
npm start -- --http
```

Kitame terminale:

```powershell
npm run client -- --url http://127.0.0.1:8017/mcp
```

Tikėkitės, kad rezultatas apims `guide` . Testai patikrina, ar grąžinta replika skiriasi
nuo sukūrimo replikos. Sustabdykite serverį paspausdami Ctrl+C.

## Patikrinimas

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket node build\server.js
```

Tikėkitės penkių sėkmingų testų iš `test_protocol.py`, tada vieno sėkmingo testo iš
bendrojo `test_transcript.py`ir dviejų išvardytų įrankių. Testai paleidžia ir sustabdo
savo serverius. API kilmė ir įrodymų ribos aprašytos [pamokoje](../../README.md#inspector-and-source-provenance).

## Kodėl serveris apgaubia STDIO transportą

Specifikacijoje nurodyta, kad serveris **PRIVALO** atsakyti į užklausą, kurios protokolo versijos jis
neįgyvendina, naudodamas `UnsupportedProtocolVersionError` (`-32022`), ir kad
kiekvieną užklausą priima arba atmeta nepriklausomai
([Protokolo versijos derybos](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).
SDK 2.4.0 `serveStdio` versiją tikrina tik užmezgant ryšį.
Po pirmosios naujosios versijos užklausos vėlesnės užklausos perduodamos netikrinant.

`server.ts` todėl perduoda nedidelį `VersionCheckedStdio` transportą į
`serveStdio`. Jis grąžina `-32022` kiekvienai užklausai, kurioje nurodyta nepalaikoma
versija, o visa kita persiunčia. Be jo nepavyksta bendros sekos
`unsupported-version` žingsnis. HTTP apdorojimo funkcija jau tikrina kiekvieną
užklausą, todėl jai apvalkalo nereikia. Daugiau informacijos rasite
[„TypeScript“ perkėlimo kortelėje](../../../20-migrate-legacy-peer/cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->