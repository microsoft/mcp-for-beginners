# Primer avtorizacije CIMD

Ta lekcija obravnava [specifikacijo MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Izbirni napredni laboratorij. Ocenjeni čas:** 60–120 minut, brez upoštevanja nastavitev,
prenosov, konfiguracije ponudnika in zagotavljanja virov v oblaku. Najprej dokončajte
[lekcijo o varnosti](../../README.md), [lekcijo o preprostem preverjanju pristnosti](../../../03-GettingStarted/11-simple-auth/README.md),
in [lekcijo OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) najprej.
Ta laboratorij zahteva združljivega zunanjega ponudnika avtorizacije in javno
končno točko HTTPS; lokalni preizkusi tega ne zahtevajo.
Napredni [izrazi](../../README.md#terms-for-the-advanced-references)
opredeljujejo JWT, PKCE in sorodne koncepte avtorizacije.

Ta primer v TypeScript primerja dva načina, kako lahko OAuth odjemalec pridobi identiteto
pred dostopom do zaščitenega MCP strežnika:

- **Client ID Metadata Documents (CIMD)** uporabljajo stabilen HTTPS URL kot
  `client_id`. To je prednostni mehanizem za odjemalce in avtorizacijske
  strežnike, ki nimajo predhodnega odnosa.
- **Dynamic Client Registration (DCR)** zahteva, da avtorizacijski strežnik izdela
  neprozoren ID odjemalca med izvajanjem. MCP `2026-07-28` ohranja DCR le za zaledno
  združljivost.

Primer uporablja stabilni MCP TypeScript SDK v2 in brezstanjejski
MCP `2026-07-28` model zahtev. Zasnovan je za zunanji OAuth 2.1/OpenID
Connectov avtorizacijski strežnik, kot je Auth0. Strežnik MCP je resursni
strežnik: preverja žetone za dostop, vendar ne preverja pristnosti uporabnikov in ne izdaja
žetonov.

**Cilj:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
strežnik TypeScript/odjemalec/jedro **2.4.0**, adapter Node **2.1.2**, in Express
adapter **2.0.2**. Strežnik zavrača zastareli promet; testni odjemalci fiksirajo
revizijo, namesto da omogočijo samodejni nadomestni način za zastarelo različico. Upoštevajte
[zahteve glede avtorizacije](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
in [najboljše varnostne prakse](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## Cilji učenja

Z dokončanjem tega primera boste sposobni:

- Razložiti, zakaj je CIMD prednostna pred DCR za nove MCP odjemalce.
- Objaviti veljaven CIMD dokument za javnega nativnega odjemalca.
- Konfigurirati MCP strežnik s sredstvom za OAuth odkritje in preverjanje JWT.
- Praktično uporabiti CIMD in DCR z istim MCP strežnikom in avtorizacijskim strežnikom.
- Uveljaviti OAuth obseg znotraj MCP orodja.
- Prepoznati, katere odgovornosti pripadajo odjemalcu, strežniku s sredstvom in
  avtorizacijskemu strežniku.

## Arhitektura

```mermaid
flowchart LR
    Client[MCP inšpektor ali odjemalec]
    CIMD[HTTPS dokument o metapodatkih odjemalca]
    AS[OAuth strežnik za avtorizacijo]
    MCP[MCP strežnik virov]

    Client -->|CIMD: URL client_id| AS
    AS -->|pridobi in preveri| CIMD
    Client -->|DCR fallback: POST registration_endpoint| AS
    AS -->|dostopni žeton| Client
    Client -->|Nosilec žetona in MCP zahteva| MCP
    MCP -->|odkrij ključe in preveri žeton| AS
```

Avtorizacijski strežnik izbere in preveri mehanizem registracije.
Strežnik MCP vidi samo nastalo preverjeno `client_id` trditev. URL HTTPS
s potjo ima obliko identifikatorja CIMD; ne dokazuje, da je ponudnik
preveril dokument z metapodatki. Neprosojni ID ne zadostuje za dokaz DCR, saj lahko tudi
vnaprej registriran odjemalec uporablja neprosojni ID; izbirna
`DCR_CLIENT_ID_PREFIX` nastavitev zagotavlja namig za predstavitev, specifičen za ponudnika.

## Prednost registracije

MCP odjemalci, ki podpirajo vse mehanizme, naj jih uporabljajo v tem vrstnem redu:

1. Uporabi predregistrirane informacije o odjemalcu, če so že na voljo.
2. Uporabi CIMD, kadar avtorizacijski strežnik oglašuje
   `client_id_metadata_document_supported: true`.
3. Uporabi DCR samo kot rezervno možnost, kadar strežnik oglašuje
   `registration_endpoint`.
4. Povprašaj uporabnika po predregistriranih podatkih, če zgornje ni
   na voljo.

## Razporeditev projekta

```text
src/
  config.ts          Environment validation
  app.ts             Protected HTTP application and modern-only handler
  dcr.ts             DCR compatibility request
  mcp.ts             MCP tools and scope checks
  oauth.ts           Authorization metadata and JWT verification
  register-dcr.ts    DCR command-line helper
  registration.ts    CIMD document and mechanism classification
  server.ts          Express, OAuth discovery, and MCP endpoint
test/
  dcr.test.ts
  oauth.test.ts
  registration.test.ts
  server.test.ts
  flow.test.ts       Local authorization-code/PKCE exchange through the SDK
  fixture.ts         Isolated test issuer, keys, and resource server
  inspector.test.ts  Optional real Inspector CLI integration
```

## Zahteve

- Node.js **26.14.0 LTS** ali novejšo različico. Skripti uporabljajo `--env-file` in `--import`.
- OAuth 2.1/strežnik za avtorizacijo OpenID Connect, ki podpira:
  - Potek avtorizacijske kode s S256 PKCE.
  - Metapodatki zaščitenih virov OAuth in indikatorji virov.
  - Žetoni dostopa JWT in končna točka JWKS.
  - CIMD ter DCR, če želite primerjati podedovano nadomestno možnost.
- MCP Inspector **2.18.0** ali drug izrecno sodoben MCP `2026-07-28` odjemalec.
- Javni URL HTTPS za dokument CIMD. Razvojni tunel je primeren
  za laboratorij; v produkciji uporabite stabilno domeno.

## Namestitev in testiranje

V korenu repozitorija vstopite v mapo z vzorcem:

```bash
cd 02-Security/samples/cimd-dcr-auth
```

V PowerShellu uporabite `cd 02-Security\samples\cimd-dcr-auth` namesto tega. Nato zaženite:

```bash
npm ci
npm run build
npm test
```

Preizkusi uporabljajo začasne lokalne ključe za podpisovanje, testnega izdajatelja na povratni zanki in
isto aplikacijo HTTP in preverjevalnik JWT, ki ju uporablja `npm start`. Ne potrebujejo
računa pri avtorizacijskem strežniku. Uspešen zagon se konča brez neuspešnih preizkusov.
Preizkusi zajemajo:

- Oblika dokumenta CIMD in omejitve URL-jev.
- Poštena razvrstitev URL-jev in neprosojnih ID-jev odjemalcev.
- Obravnava zahtev in odgovorov DCR.
- Zavrnitev nezavarovanih končnih točk DCR, ki niso loopback.
- Preverjanje podpisa JWT, izdajatelja, občinstva, poteka veljavnosti, ID-ja odjemalca in obsega.
- Odkrivanje in obe orodji prek pravega HTTP-ja, brez glav za rokovanje ali sejo.
- `resultType`, zasebni namigi za predpomnjenje, zahtevane glave HTTP in `-32022` napake.
- Host/preverjanje Origin, razčlenjevanje Bearer, zavračanje žetonov in HTTP `403` povišanje obsega.
- izmenjava avtorizacijske kode S256 z RFC 8707 `resource` in poverilnice, vezane na izdajatelja
  z uporabo uradnega odjemalca SDK. Testna priprava simulira soglasje uporabnika;
  to ni preizkus interaktivne prijave prek brskalnika ali prijave pri resničnem ponudniku.
- Preverjanja RFC 9207 pred izmenjavo kode, vključno s prisotnim `iss` brez
  oglaševanja in manjkajočim `iss` kadar je podpora oglaševana.
- Nova registracija po izbiri drugega avtorizacijskega strežnika.

Testna priprava ne pridobi javnega URL-ja CIMD niti ne implementira produkcijskega
avtorizacijskega strežnika. Javno gostovanje dokumentov prek HTTPS in soglasje vašega ponudnika,
preverjanje CIMD, pravilnik za žetone za osvežitev in konfiguracijo nadzorne plošče je še vedno treba
ročno preveriti.

### Integracija pregledovalnika

Nastavite `INSPECTOR_CLI` na absolutno pot do nameščene ali iz izvorne kode zgrajene različice Inspector
2.18.0 CLI vstopne točke, nato zaženite:

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

To zažene izolirane storitve povratne zanke, zažene dejanski Inspector z
`--transport http --protocol-era modern --connect-timeout 15000`, prikaže seznam
orodij, pokliče obe orodji s preverjenim testnim JWT-jem in vse zaustavi.
Ne uporablja vašega shranjenega stanja OAuth.

## Konfiguracija avtorizacijskega strežnika

Točna imena kontrol se razlikujejo glede na ponudnika. Konfigurirajte te zmogljivosti:

1. Ustvarite strežnik API ali virov, katerega identifikator se natančno ujema z vašim MCP
   URL, vključno z `/mcp`, na primer `http://127.0.0.1:3001/mcp`.
2. Uporabljajte žetone za dostop RS256 in vključite `client_id` ali `azp` zahtevek.
3. Dodajte `tool:greet` dovoljenje ali obseg.
4. Za javne izvorne odjemalce omogočite potek avtorizacijske kode s PKCE S256.
5. Omogočite dokumente z metapodatki ID-ja odjemalca.
6. Samo za primerjavo omogočite dinamično registracijo odjemalcev.
7. Poskrbite, da metapodatki avtorizacijskega strežnika oglašujejo:
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` ko je DCR omogočen
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` ko odgovori
     vključujejo RFC 9207 `iss`

### Primer Auth0

Pri Auth0 omogočite registracijo Client ID Metadata dokumentov, dinamično
registracijo OIDC aplikacij in združljivost z Resource Parameter. Ustvarite API,
katerega identifikator je natančen MCP URL in dodajte dovoljenje `tool:greet`.
Dovolite testnemu uporabniku in tretjim osebam zahtevati to dovoljenje.

Nadzorne plošče ponudnikov in razpoložljivost funkcij s časom spreminjajo. Pred uporabo teh nastavitev zunaj tega laboratorija preverite
dokumentacijo ponudnika.

## Konfiguracija primera

Ustvarite `.env` iz primera:

```powershell
Copy-Item .env.example .env
```

Na ukaznih lupinah, združljivih z bash:

```bash
cp .env.example .env
```

Nastavite te vrednosti:

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

Pomembne podrobnosti:

- `AUTHORIZATION_SERVER_ISSUER` se mora natančno ujemati z `issuer` v odkritih
  metapodatkih avtorizacijskega strežnika, vključno z morebitno končno poševnico.
- `MCP_SERVER_URL` se mora ujemati z občinstvom dostopnega žetona.
- `CLIENT_METADATA_URL` mora uporabljati HTTPS, vsebovati pot, ki ni korenska, in biti
  javni URL, ki streže metapodatkovno pot. Query nizi in fragmenti so
  zavrnjeni, da pot in `client_id` ostaneta nespremenjena.
- `OAUTH_REDIRECT_URIS` je dovoljeni seznam ločen z vejicami. Privzeto je MCP
  Inspector povratni klic z ponovi vezavo.
- `DCR_CLIENT_ID_PREFIX` je opcijski in specifičen za ponudnika. Pustite prazen, če
  vaš ponudnik nima zanesljivega DCR predpone.

## Objavite CIMD dokument

Zaženite tunel, ki posreduje svoj javni HTTPS izvor na `127.0.0.1:3001`.
Nastavite `CLIENT_METADATA_URL` na ta izvor plus `/client-metadata.json`, nato zaženite:

```bash
npm run build
npm start
```

Preverite oba dokumenta za odkritje:

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

Končna točka za preverjanje stanja vrača `{"status":"ok"}`; končne točke za metapodatke vračajo
JSON. Preverite `client_id` v metapodatkih odjemalca in identifikator vira
v metapodatkih zaščitenega vira glede na konfigurirane URL-je.

Vrnjen `client_id` z javnega HTTPS URL-ja metapodatkov mora biti bajt za bajtom
identičen temu URL-ju. Avtorizacijski strežnik mora preveriti dokument in
njegov preusmeritveni URI pred izdajo žetona.

> [!NOTE]
> Vzorec gosti dokument odjemalca in MCP strežnik s sredstvom v enem procesu
> da je laboratorij majhen. V produkciji ima MCP odjemalec svoj CIMD
> dokument neodvisno od strežnika s sredstvom.

## Primerjava CIMD in DCR

Zaženite MCP Inspector:

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

Uporabite Streamable HTTP in se povežite z `http://127.0.0.1:3001/mcp`.
Uporabite Inspector 2.18.0 v **sodobnem** načinu protokola; ne izberite samodejnega
vračanja na starejšo različico. Če register še ni objavil različice 2.18.0, uporabite
[uradni vir izdaje](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
namesto da uporabite starejšo različico Inspectorja.

### CIMD (prednostni)

1. Vnesite javni `CLIENT_METADATA_URL` kot ID odjemalca OAuth.
2. Zahtevajte `tool:greet` ter morebitne obsege identitete, ki jih zahteva vaš ponudnik.
3. Dokončajte prijavo in podajte soglasje.
4. Pokličite `registration-info`. Vrne `mechanism: "cimd"`.
5. Pokličite `greet` z `{"name":"Ada"}`. Z `tool:greet`, besedilni rezultat klica pa je
   `Hello, Ada.` Brez tega obsega strežnik namesto tega zavrne zahtevo z izzivom.

### DCR (združljivostna rezervna možnost)

1. Počistite shranjeno stanje OAuth v Inspectorju.
2. Pustite prazen OAuth Client ID, da lahko Inspector uporabi oglaševani
   `registration_endpoint`.
3. Dokončajte prijavo in privolitev.
4. Pokličite `registration-info`.
5. Če `DCR_CLIENT_ID_PREFIX` ustreza proizvajalčevo generiranim ID-jem, orodje
   poroča `mechanism: "dcr"`; sicer pravilno poroča
   `opaque-client-id`.

Lahko tudi neposredno demonstrirate registracijsko zahtevo:

```bash
npm run build
npm run register:dcr
```

Pomožni program izpiše vrnjeni ID odjemalca, vendar nikoli ne izpiše skrivnosti odjemalca.
Vsako vrnjeno skrivnost obravnavajte kot občutljivo in jo shranjujte v ustreznem varnem skladišču.

## Odpravljanje težav

- **Manjkajoča okoljska spremenljivka:** Preverite `.env` glede na `.env.example` ter
  ter znova zaženite strežnik. Pri prošnji za pomoč ne delite žetonov ali skrivnosti.
- **Neskladje izdajatelja ali ciljne publike:** Natančno primerjajte konfiguriranega izdajatelja,
  vključno s končno poševnico, z metapodatki ponudnika. Ciljna publika žetona
  se mora ujemati z `MCP_SERVER_URL`, vključno z `/mcp`.
- **Nezadosten obseg dovoljenj:** Zahtevajte `tool:greet` pri ponudniku in pridobite
  nov žeton, preden pokličete `greet`.
- **CIMD ni prenesen:** Preverite, ali je javni URL metapodatkov HTTPS
  dosegljiv ponudniku in se natančno ujema z vrnjenim `client_id`.
  Podpora ponudnikov in nastavitve soglasja se razlikujejo.
- **Paket Inspector ni na voljo:** Uporabite uradno izdajo izvorne kode, ki je povezana
  zgoraj; lokalni nabor testov ne zahteva Inspectorja.

Ko končate, ustavite strežnik s Ctrl+C in ustavite razvojni tunel.

## Orodja

| Orodje | Zahtevani obseg | Namen |
| --- | --- | --- |
| `registration-info` | Preverjen odjemalec | Poročanje tipa ID odjemalca |
| `greet` | `tool:greet` | Demonstracija avtorizacije po orodju |

## Varnostna opozorila

- Preverjajte podpise JWT prek končne točke JWKS avtorizacijskega strežnika.
- Zahtevajte natančno ujemanje izdajatelja in ciljne skupine.
- Zahtevajte zahtevke za potek veljavnosti in ID odjemalca.
- Nikoli ne sprejmite žetona, izdanega za drug vir.
- Žetona MCP nikoli ne posredujte nadaljnjemu API-ju.
- Poverilnice DCR ohranite vezane na izdajatelja, ki jih je ustvaril.
- Žetone in registracije povezujte z izdajateljem; ob menjavi
  avtorizacijskih strežnikov se znova registrirajte. Pred izmenjavo kode primerjajte morebitno prisotno
  `iss` natančno z izdajateljem, zabeleženim pred preusmeritvijo, tudi če ni bil
  oglašen. Zavrnite manjkajoči `iss` če metapodatki oglašujejo podporo.
- Preverjajte preusmeritvene URI-je CIMD z natančnim ujemanjem.
- Uporabljajte ukrepe za preprečevanje SSRF, kadar avtorizacijski strežnik pridobiva URL-je CIMD.
- Uveljavljajte pravila glede razrešenih naslovov in preusmeritev za pridobivanje OAuth/CIMD, z omejitvami
  velikosti odgovorov/časovnih omejitev in omejenega izhodnega omrežnega prometa. Ta lokalni laboratorij preverja
  sheme konfiguriranih končnih točk in identiteto izdajatelja, ne pa splošnega pravilnika za SSRF
  za poljubne javne metapodatke.
- Za končne točke avtorizacije in metapodatkov zunaj povratne zanke uporabite HTTPS
  v razvojnih okoljih.
- Ne sklepajte na DCR na podlagi neprosojnega ID-ja odjemalca, razen če ponudnik dokumentira
  zanesljivo konvencijo za identifikatorje.

## Trenutno delovanje žičnega prenosa

Vsaka zahteva vsebuje rezervirano različico protokola, podatke o odjemalcu in zmožnosti
v `_meta`. HTTP dodatno zahteva `MCP-Protocol-Version`, `Mcp-Method`,
in `Mcp-Name` za `tools/call`. SDK ta polja zagotavlja in preverja.
Uporabite `server/discover`, ne `initialize`; GET in DELETE vrneta `405`.
Strežnik preveri `Host` in prisotni `Origin`, preveri vsak JWT in
izzove `greet` z `403 insufficient_scope` pred priklicem, kadar je to potrebno.
`registration-info` še vedno deluje s preverjenim žetonom brez `tool:greet`.

SDK oddaja `resultType: "complete"` in za predpomnjive rezultate odkrivanja/seznama
privzeto nastavi na `ttlMs: 0`, `cacheScope: "private"`. Ta vzorec oglašuje samo orodja
: viri, pozivi, naročnine ali interakcije MRTR niso implementirani.
Za MRTR: izrecni upravljalniki stanja, izolacija datotečnega sistema in beleženje za vsako zahtevo;
za navodila glejte [kontrolni seznam modula](../../README.md#secure-the-current-request-model).

### Podedovane opombe

[Roots, Sampling, Logging in DCR so zastareli, niso pa odstranjeni](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Izbirni pomočnik DCR primerja mehanizme registracije; ne omogoča
streženja po zastarelem protokolu MCP. Za nove odjemalce raje uporabite CIMD ali predhodno registracijo.

## Reference

- [MCP avtorizacijska specifikacija](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP registracija odjemalcev](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [MCP najboljše varnostne prakse](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP TypeScript SDK v2 vodnik za avtorizacijo](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [OAuth Dynamic Client Registration (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [OAuth Client ID Metadata Document osnutek](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## Zahvala

Pristop poučevanja vzporedno je bil navdihnjen z
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd). Ta
primer je izvirna, nevtralna implementacija, zgrajena z uradnim
MCP TypeScript SDK v2 za ta učni načrt.

## Kaj ste se naučili

Lokalni strežnik preverja žetone pri vsaki zahtevi in zahteva `tool:greet`
za `greet`. CIMD in DCR sta načina za identifikacijo ali registracijo odjemalca; nobeden od njiju
ne nadomešča preverjanja žetonov ali avtorizacije, ki ju izvaja strežnik virov.

## Nadaljujte svoje potovanje

**Prejšnje:** [Lekcija o varnosti](../../README.md) in
[Lekcija o OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**Naslednje:** [Varnost Microsoft Entra](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->