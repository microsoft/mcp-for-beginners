# C# HTTP kaudu töötav kalkulaator

See õppetund on mõeldud [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) koos ametliku C# SDK 2.4.1.

Kasutage [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15) ja kogu hoidla klooni. SDK on tööriistade ja
teekide komplekt tarkvara loomiseks. Automatiseeritud test jagab abifunktsiooni
mooduliga 03, seega ainult selle kataloogi kopeerimisest ei piisa.

See on üks võimalus [praktilise teostuse õppetunnis](../../README.md),
mille eeldatav kestus on 60–120 minutit, välja arvatud seadistamine ja allalaadimine. Esmalt läbige
[esimese serveri](../../../03-GettingStarted/01-first-server/README.md) õppetund
ja õppige .NET-projekti käivitama.
Käivitate HTTP kaudu töötava kalkulaatori, kasutate selle tööriistu ja tuvastate
milliseid täiendavaid kaitsemeetmeid on kaugjuurdepääsuks vaja.

Erinevalt serverist, mis käivitatakse standardse sisend/väljundi kaudu (`stdio`), kuulab see näide
kohalikult HTTP kaudu. Võrgutransport ei muuda serverit iseenesest
turvaliseks kaugjuurdepääsuks.

See `src/Calculator` projekt kasutab uuesti varasema näite aritmeetikatööriistu
ja lisab `next_five_prime_numbers`. See kasutab `ModelContextProtocol.AspNetCore`
HTTP-päringute töötlemiseks. Algarvude kontrollimise abifunktsioon on privaatne, mitte
tööriistana avalikustatud. Algarvutööriist aktsepteerib algarve kuni 1 000 000;
suuremate väärtuste korral tagastatakse tööriistaviga. Negatiivse sisendi korral algab otsing arvust 2.
Iga päringu korral kontrollitakse kuni 1000 kandidaati ning toetatakse tühistamist, nii et
äärmuslik sisend ei saa põhjustada piiramata otsingut.

Aspire'i [Aspire'i](https://aspire.dev/get-started/what-is-aspire/) projektid
korraldavad kohaliku serveri tööd ja pakuvad armatuurlauda. Kalkulaatori otse käivitamiseks pole Aspire
vajalik.

Avastamine võimaldab kliendil teada saada, mida server toetab. SDK tegeleb
avastamise ja sõltumatute päringutega: iga päring sisaldab protokolli üksikasju ja
vajalikke HTTP `Mcp-Method`/`Mcp-Name` päiseid. Päis on teave, mis
lisatakse HTTP-päringule. Praegune protokoll ei loo
ühenduse tasemel seanssi.

## Järguta ja testi ilma Azure'ita

Hoidla juurkataloogis käivitage:

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Testid kontrollivad aritmeetikat ja kasutavad ametlikku SDK klienti loopback-HTTP kaudu,
mis jääb teie arvutisse. Need avastavad serveri, loetlevad ja kutsuvad kõiki
tööriistu ning kontrollivad vigu ja HTTP-päiseid. Samuti kontrollitakse vahemälja välju, mis
kirjeldavad, kas klient võib tulemust uuesti kasutada. Server ei paku
ressursse ega viipasid.

Testikomplekt käivitab `Calculator` otse ja käivitab seejärel Aspire AppHosti ning
kordab kontrolle sellele määratud HTTP-aadressi kaudu.

Kui kasutate kaasaskantavat SDK-d, määrake `DOTNET_HOST_PATH` selle käivitatavale failile, `DOTNET_ROOT` selle installikataloogile ning lisage see kataloog praeguse protsessi `PATH`muutuja algusesse. Aspire'i alamprotsessid käivitavad `dotnet`; `DOTNET_ROOT` üksi ei vali SDK käivitatavat faili. Ärge muutke kogu arvuti `PATH`.

Eeldatav kokkuvõte:

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

Ainult kalkulaatori käivitamiseks ilma Aspire'ita kasutage selles kataloogis järgmist käsku:

```shell
dotnet run --project src/Calculator --launch-profile http
```

Vaikeaadress on `http://127.0.0.1:5058/mcp`. Server aktsepteerib ainult
konfigureeritud kohalikke Host-nimesid ja aadresse. Päis `Origin` tuvastab
skeemi, hosti ja pordi, kust brauseripäring alguse sai. Päringus
võib `Origin`puududa; kui see on olemas, peab see vastama päringu skeemile ja
aadressile. See on autentimata kohalik demo. Enne kaugjuurutust lisage
autentimine ja
sobiv päritolupoliitika. Määrake `AllowedHosts` juurutuse hostinimeks
mitte `*`.

Hoidke terminal testimise ajal avatuna ja serveri peatamiseks vajutage Ctrl+C. Kui
port on hõivatud, peatage teine protsess või konfigureerige mõni muu
loopback-port ning kasutage sama porti ka kliendis. Kui järk teatab
SDK veast, kontrollige, kas `dotnet --list-sdks` nõutav SDK on olemas.

## Käivitage server kohalikult

1. Liikuge terminalis kataloogi `04-PracticalImplementation/samples/csharp` .
1. Serveri käivitamiseks täitke järgmine käsk:

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   See `http` profiil ei vaja HTTPS-sertifikaati. Selle asemel vaike `https` profiili kasutamiseks usaldage esmalt .NET-i arendussertifikaati käsuga `dotnet dev-certs https --trust`.

1. Avage Aspire'i armatuurlaud, kasutades terminalis kuvatud sisselogimislinki.
   Loendis **Ressursid** pange tähele üksuse `calc-mcp`lõpp-punkti URL-i. Port
   võib erineda eraldiseisva serveri pordist.

   ![Ekraanipilt Aspire'i armatuurlauast, kus on näha töötav kalkulaator ja selle lõpp-punkt.](../../../../../translated_images/et/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## Testige Streamable HTTP-d MCP Inspectoriga

Kasutage versiooni [Node.js 26.14.0](https://nodejs.org/) ja
[lähtekoodist ehitatud Inspectori CLI-d](../../README.md#inspector-cli-setup). Kui
eraldiseisev kalkulaator töötab, avage teine PowerShelli terminal, määrake
`INSPECTOR_CLI` selle häälestuse juhiste järgi ja käivitage:

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

Loendis on viis tööriista; algarvupäring tagastab `[11,13,17,19,23]`.
Kasutage armatuurlaual kuvatud tegelikku lõpp-punkti ja lisage lõppu `/mcp` kui testite Aspire'i
asemel. Kui ühendamine nurjub, veenduge, et server töötab ja
port on õige.

## Testige VS Code'is GitHub Copilot Chatiga

Kui eraldiseisev server töötab, valige VS Code'is Copiloti käituskeskkond.
Käivitage käsk **Chat: Open Customizations**, valige **MCP Servers**, ja seejärel **Add Server**.
Valige HTTP-server ja sisestage `http://127.0.0.1:5058/mcp`. Valige
tööruumi juur `.mcp.json` sihtkoht, kui seda pakutakse, või **Globaalne** >
**Copiloti globaalne konfiguratsioon** oma isikliku konfiguratsiooni jaoks.

Teine võimalus on lisada see kirje `mcpServers` objekti tööruumi juurkataloogi
`.mcp.json` või Copiloti kasutajakonfiguratsiooni. Säilitage kõik olemasolevad kirjed;
vt [konfiguratsiooni juhendit](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
failide asukohtade ja seadistamise kohta:

```json
{
  "mcpServers": {
    "calc-mcp": {
      "type": "http",
      "url": "http://127.0.0.1:5058/mcp",
      "tools": ["*"]
    }
  }
}
```

Vanem `.vscode/mcp.json` kasutab redaktori hallatavat `servers` vormingut
Kohaliku ühilduvuse tagamiseks võidakse sobivad määratlused Copilotile edastada, kuid
Copiloti käituskeskkond ei loe seda faili otse.

Küsige vestluses „3 algarvu pärast arvu 6780” ja kinnitage tööriistakutse, kui
seda küsitakse. Kontrollige tagastatud väärtusi: tööriist tagastab viis algarvu, seega
peab assistent valima neist kolm esimest. Kui tööriist pole saadaval, veenduge, et
server töötab, ja kontrollige serveri olekut jaotises **MCP Servers**.
Ainuüksi konfiguratsiooni lisamine ei kinnita, et tööriistakutse toimib.
Samuti võite küsida seitset algarvu pärast arvu 111 või küsida, kuidas jagada 24 pulgakommi
võrdselt kolme lapse vahel, ning uurida, milliseid tööriistu assistent kasutab.

## Kaaluge Azure'i juurutamist

Kohalikud testid ei juuruta rakendust Azure'i ega katseta reaalajas pilvekutseid. Juurutamine
võib kaasa tuua kulusid. Enne selle demo avalikult
kättesaadavaks tegemist seadistage autentimine ja kontrollige pilvekäitumist eraldi.

Kaasasolev `azure.yaml` kirjeldab Azure Container Appsi juurutamist, kuid
kohalik näidis ei paku kaugautentimist ega autoriseerimist.
Ärge avaldage seda muutmata kujul ega kasutage näidisjuurutuse URL-i enda omana. Järgige
kaugjuurutuse [kontroll-loendit,](../../README.md#secure-a-remote-deployment),
seadistage ja kontrollige juurdepääsukontrolle ning korraldage enne ressursside
loomist nende hilisem puhastamine.

## Mis järgmiseks?

**Kontrollige::** Kas HTTP-aadress annab helistajale õiguse neid tööriistu kasutada? Ei.
HTTP edastab päringuid; kaugjuurdepääsuga server peab ka
helistajaid autentima ja nende toiminguid autoriseerima.

HTTP-server pakub aritmeetikatööriistu kohalikult; ainuüksi HTTP ei kaitse
neid kaugkasutajate eest. Naaske [õppetunni ülesande juurde](../../README.md#exercise)
või jätkake jaotisega [head tavad](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->