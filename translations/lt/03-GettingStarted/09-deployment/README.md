# MCP serverių diegimas

Ši pamoka skirta [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Lygis:** Vidutinis. **Numatoma trukmė:** 60–120 minučių, neįskaitant sąrankos
ir parengimo. **Būtina sąlyga:** [Testavimas](../08-testing/README.md) ir
mokymosi plane aprašyto [saugumo etapo](../README.md#your-learning-path).

**Mokymosi kelias:** [Ankstesnė: testavimas](../08-testing/README.md) |
[Kita: praktinis įgyvendinimas](../../04-PracticalImplementation/README.md).

Supakuokite naujausią MCP serverį prieš pasirinkdami prieglobos platformą. Paketo
atnaujinimo vien nepakanka: įdiegti klientai turi naudoti šiuolaikinį serverio aptikimą ir
kiekvieno iškvietimo metu siųsti užklausos metaduomenis ir HTTP maršrutizavimo antraštes.

## Mokymosi tikslai

- Pasirinkti vietinį antrinį procesą arba tinklo tarnybą.
- Supakuoti į konteinerį saugykloje esantį naujausią serverį.
- Nustatyti autorizavimo ir tinklo valdiklius, kurių reikia prieš diegiant debesyje.

## Vietiniai antriniai procesai

stdio pagrindinė programa pati paleidžia serverį. Pirmiausia sukurkite
[pirmąjį TypeScript serverį](../01-first-server/solution/typescript/README.md)
naudodami Node.js 26.14.0 LTS:
Vykdykite šias komandas iš `03-GettingStarted/01-first-server/solution/typescript`:

```sh
npm ci
npm run build
```

Sukonfigūruokite pagrindinę programą, kad ji paleistų serverį `node` naudodama absoliutų kelią iki `build/index.js`.
Naudokite pagrindinę programą, palaikančią `2026-07-28`; pasirinktiniai klientai turi prisegti tą reviziją.
Nerašykite paleidimo diagnostikos pranešimų į stdout.

## Vietiniai HTTP konteineriai

Naudokite saugykloje esantį [Java skaičiuotuvą](../samples/java/calculator/README.md),
kuris įgyvendina šiuolaikinį MCP, o ne su juo nesusijusį seną orų serverį.
Jo Dockerfile pagrįstas Java 25 ir Maven 3.9.16.

Iš `03-GettingStarted/samples/java/calculator`, vykdykite:

```sh
docker build -t mcp-calculator .
docker run --rm -p 127.0.0.1:8080:8080 mcp-calculator --server.address=0.0.0.0
```

Adreso perrašymas leidžia tarnybai priimti srautą **konteinerio viduje**.
Pagrindinio kompiuterio prievadas lieka pasiekiamas tik per loopback sąsają. Nekeiskite pagrindinio kompiuterio prievado susiejimo į
`0.0.0.0` ir neskelbkite jo internete: šis vietinis skaičiuotuvas nėra
autentifikuota nuotolinė tarnyba.

Prisijunkite prie Inspector 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --method tools/list
```

Šiuolaikinis Streamable HTTP naudoja savarankiškas POST užklausas, o ne `/sse`,
`initialize`, seanso ID ar atskirą GET pranešimų srautą. SDK
nustato `MCP-Protocol-Version`, `Mcp-Method`ir, atliekant pavadintas operacijas,
`Mcp-Name`, nuosekliai su JSON-RPC turiniu.

## Diegimas debesyje

Konteinerių tarnybose, Kubernetes ir tinkamose serverless platformose galima talpinti
tą patį protokolą. Prieš paskelbdami šį vietinį pavyzdį, įdiekite ir patikrinkite:

1. HTTPS ir autorizavimą pagal
   [dabartinius autorizavimo reikalavimus](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
1. Tikslias patikimų Host ir Origin reikšmių strategijas įdiegtam galiniam taškui.
1. Paslapčių saugyklą, prieigos raktų auditorijos tikrinimą ir kiekvienos operacijos autorizavimą.
1. Užklausų apribojimus, atšaukimą, skirtuosius laikus, būsenos patikras ir stderr arba telemetrijos žurnalus.
1. Bendrą patvarią saugyklą aiškiai nurodytiems programos identifikatoriams, kai jos reikia, su
   iškvietėjo susiejimu, galiojimo pabaiga ir kiekvienos operacijos autorizavimu.

Nenaudokite protokolo seansų kaip tapatybės ar autorizavimo priemonės. Sukonfigūruokite
klientą pagal įdiegtą `/mcp` galinį tašką ir patikrinkite aptikimą, kiekvieną pateiktą
įrankį, maršrutizavimo antraščių atmetimą ir nepalaikomos versijos klaidą `-32022`.

**Patvirtinimo ribos:** Vietiniai Java protokolo testai vykdomi be debesijos išteklių.
Docker atvaizdo kūrimą, platformos parengimą, viešą įėjimo srautą ir tiesioginę debesijos
autorizaciją vis tiek reikia patikrinti jūsų aplinkoje.
Šis pratimas neapima diegimo debesyje ar mokamų išteklių kūrimo.

## Trikčių šalinimas

Jei vietinis konteineris nepasileidžia, patikrinkite Docker išvestį ir ar prievadas
8080 jau nenaudojamas. Jei Inspector negali prisijungti, patikrinkite, ar konteineris
veikia ir ar pagrindinio kompiuterio prievadas susietas tik su loopback sąsaja.

## Pasitikrinkite, ką išmokote

1. Kodėl konteinerio pavyzdyje pagrindinio kompiuterio prievadas susiejamas su `127.0.0.1`?
2. Ar MCP protokolo seansas yra autentifikavimo priemonė?

Susiejimas su loopback sąsaja apriboja prieigą iš kitų kompiuterių. Protokolo seansai nėra
autentifikavimo priemonė; vietoj to taikykite autorizavimą kiekvienai operacijai.

## Santrauka

Paleiskite vietinius serverius su ribota prieiga ir prieš diegdami serverį nuotolinei prieigai patikrinkite transporto bei autorizavimo
valdiklius.

## Papildomi ištekliai

- [Azure Container Apps apžvalga](https://learn.microsoft.com/azure/container-apps/overview)
- [MCP transporto reikalavimai](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [MCP saugumo geriausios praktikos](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)

## Kas toliau

Tęskite prie [praktinio įgyvendinimo](../../04-PracticalImplementation/README.md).
Jei norite gilintis papildomai, peržiūrėkite [išplėstines serverio temas](../10-advanced/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->