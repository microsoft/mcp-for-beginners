# Tarkastele työpajan palvelimia

Tämä oppitunti on tarkoitettu [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector on valinnainen asiakasohjelma palvelimen
ominaisuuksien luettelemiseen ja kutsumiseen. Käytä sitä [Lab 2–4](../README.md#learning-path) sen jälkeen, kun olet
asentanut moduulin Python-ympäristön. Tarvitset Inspectorin **2.18.0**,
Node.js:n **26.14.0 LTS**, Gitin sekä pääsyn lähdekoodivarastoon ja npm:ään.
Pidä Inspector erillään Python-palvelinten ajonaikaisista riippuvuuksista.
Tässä menettelyssä käytetään virallista lähdekoodia muuttumattomassa versiossa
`20660ba5501e9a2637f46301782fdb4c595cad7e`, tunnisteella `2.18.0`.

Tämä lähdekoodista tehtävä koonti välttää riippuvuuden siitä, että vastaava
Inspector-paketti olisi saatavilla rekisteristä. Jos riippuvuuksien tarkistus tai asennus epäonnistuu, ratkaise
ongelma ennen jatkamista sen sijaan, että vaihtaisit vanhempaan Inspectoriin.

## Kokoa virallinen CLI

Suorita PowerShellissä Module 10 -hakemistosta. Jos Windows-työkopiosi
lähestyy polun enimmäispituutta, käytä sen sijaan lyhyttä kloonauspolkua:

```powershell
node --version
git clone --branch 2.18.0 --depth 1 `
    https://github.com/modelcontextprotocol/inspector.git .inspector
$revision = git -C .inspector rev-parse HEAD
if ($revision -ne "20660ba5501e9a2637f46301782fdb4c595cad7e") {
    throw "Unexpected Inspector source revision"
}
Push-Location .inspector
$crossSpawn = "https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$crossSpawn" `
    overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
if ($LASTEXITCODE -ne 0) { throw "Inspector overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector root install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector dependency review required" }
Push-Location .\clients\cli
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI install failed" }
npm run build
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI build failed" }
Pop-Location
Pop-Location
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
node $inspector --version
```

Odotettavissa on `2.18.0`. Lähdekoodiversio pysyy kiinnitettynä. Nimenomaiset paikalliset
riippuvuusylikirjoitukset säilyttävät työpajan muuttumattoman virallisen cross-spawn-
7.1.1-lähdekoodikiinnityksen ja shell-quote-kiinnityksen sekä päivittävät minimatchin. Tarkasti rajattu
lukkotiedoston päivitys tallentaa niiden artefaktien eheyden ennen komentoa `npm ci`; säilytä
näin syntynyt paikallinen lukkotiedosto. Asennuksissa elinkaariskriptit ohitetaan; koonti on
nimenomainen tarkistettu vaihe. Älä suorita `npm audit fix` tai löysennä eheystarkistuksia
saadaksesi asennuksen onnistumaan. Epäonnistunut tai saavuttamattomissa oleva auditointi edellyttää tarkistusta, ei väitettä puhtaasta
tuloksesta. Käytä hyväksyttyä npm-rekisteriä, jos viralliseen rekisteriin ei päästä
.

## Harjoittele kaikkia kolmea laboratoriota stdio-yhteydellä

Aseta `$python` arvoon [moduulin validointiympäristö](../README.md#install-and-test-the-complete-module).
Suorita Module 10 -hakemistosta, älä tästä `inspector` dokumentaatiohakemistosta:

```powershell
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
$browser = ".\lab2\code\browser_server.py"
$weather = ".\lab3\code\weather_mcp\src\__init__.py"
$github = ".\lab4\code\github_mcp_server\src\__init__.py"
node $inspector $python $browser stdio --method tools/list @modern
node $inspector $python $browser stdio --method tools/call `
    --tool-name inspect_lesson_page @modern
node $inspector $python $weather stdio --method tools/call `
    --tool-name get_weather --tool-arg location=Seattle @modern
node $inspector $python $weather stdio --method resources/list @modern
node $inspector $python $weather stdio --method resources/read `
    --uri weather://guide @modern
node $inspector $python $weather stdio --method prompts/list @modern
node $inspector $python $weather stdio --method prompts/get `
    --prompt-name weather_report --prompt-args location=Seattle @modern
node $inspector $python $github stdio --method tools/list @modern
```

Moderni versio käyttää `server/discover`-muotoa, ei `initialize`-muotoa. Odota, että selaimen
tulos sisältää `MCP browser lesson`-arvon, ja että säätulos tunnistaa
Seattlen synteettiseksi sääksi. Inspector normalisoi CLI-tulokset ja voi jättää pois johdinkuoren
`resultType: "complete"`-kentän; oikean SDK:n testit varmistavat raakakentän. Esimerkki
Git/-editorista
luettelee tarkoituksella työkalut sallimatta sivuvaikutuksia. Sen
[eristetyt testit](../lab4/code/github_mcp_server/README.md#debug-and-test)
harjoittelevat väliaikaisen testiaineiston todellista kloonaamista ja kaappaavat editorin käynnistyksen.

## Harjoittele Streamable HTTP:tä

Käynnistä yksi palvelin kerrallaan sen dokumentoidulla `http` komennolla. Palaa toisessa
päätteessä Module 10 -hakemistoon ja aseta `$inspector` ja `$modern` uudelleen, ja sitten
suorita:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

Toista selaimen, sään ja Git-/editoripalvelimille. Pysäytä kukin kuuntelija
ennen portin käyttämistä uudelleen. Tarkista reititysotsakkeet ja metadata
[oikean SDK:n HTTP-testeissä](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); pelkkä HTTP 200 -vastaus
ei osoita protokollan vaatimustenmukaisuutta.

## Valinnainen verkkokäyttöliittymä ja visuaalinen virheenjäljitys

Yllä kuvattu pelkkä CLI-koonti ei sisällä verkkokäyttöliittymää eikä käynnistintä. Kokoa ne
samasta varmennetusta lähdekoodista asentamalla niiden aliprojektit ja suorittamalla upstreamin
koontiskriptit:

```powershell
Push-Location .inspector
Push-Location .\clients\web
npm pkg set "overrides.cross-spawn=$crossSpawn" overrides.minimatch=11.0.10 `
    overrides.glob=14.0.7 overrides.ws=8.23.0
if ($LASTEXITCODE -ne 0) { throw "Inspector web overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector web dependency review required" }
Pop-Location
npm --prefix .\clients\launcher ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher install failed" }
npm run build:web
if ($LASTEXITCODE -ne 0) { throw "Inspector web build failed" }
npm run build:launcher
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher build failed" }
node .\clients\launcher\build\index.js --web --protocol-era modern `
    --transport http --server-url http://127.0.0.1:3001/mcp
Pop-Location
```

Avaa Inspectorin tulostama täydellinen paikallinen URL-osoite, mukaan lukien mahdollinen tunniste. Pidä
tunniste ja välityspalvelin yksityisinä, muodosta yhteys loopback-
päätepisteeseen, luettele ominaisuudet ja kutsu testityökalua. Älä poista käytöstä
Inspectorin todennusta äläkä aseta välityspalvelinta julkisesti saataville.

Verkkokäyttöliittymän ylikirjoitukset ovat erillään juuren ylikirjoituksista, koska npm käsittelee
kyseistä hakemistoa erillisenä projektina. Jos valinnainen käyttöliittymä ei ole saatavilla,
käytä yllä olevia CLI-komentoja. Pysäytä käynnistin ja palvelin, kun olet valmis.

## Vianmääritys

- Jos lähdekoodiversio poikkeaa, pysähdy ja tarkista tunniste sekä verkkolähde.
- Jos asennus tai auditointi epäonnistuu, tarkista ilmoitettu riippuvuus- tai rekisteri-
  virhe; älä ohita tarkistuksia.
- Jos asiakas ei saa yhteyttä HTTP:n kautta, varmista, että palvelin on käynnissä ilmoitetussa
  URL-osoitteessa ja ettei mikään muu prosessi käytä porttia.

Palaa kohteeseen [Lab 2](../lab2/README.md), [Lab 3](../lab3/README.md)tai
[Lab 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->