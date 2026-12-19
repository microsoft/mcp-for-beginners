# C# laskin HTTP:n yli

Tämä oppitunti perustuu [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) ja viralliseen C# SDK 2.4.1.

Käytä [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15) sekä koko repositorion kloonia. SDK on työkalu- ja
kirjastokokonaisuus ohjelmistojen rakentamiseen. Automaattinen testi käyttää apuohjelmaa yhdessä
Moduulin 03 kanssa, joten pelkän tämän hakemiston kopioiminen ei riitä.

Tämä on yksi vaihtoehto [käytännön toteutusoppitunnissa](../../README.md),
jonka arvioitu kesto on 60–120 minuuttia asennuksia ja latauksia lukuun ottamatta. Suorita ensin
[ensimmäinen palvelin](../../../03-GettingStarted/01-first-server/README.md) oppitunti
ja opi suorittamaan .NET-projekti.
Suoritat laskinta HTTP:n yli, kutsut sen työkaluja ja tunnistat
etäkäyttöä varten tarvittavat lisäsuojaukset.

Toisin kuin vakiotulon/vakiotulosteen kautta käynnistettävä palvelin (`stdio`), tässä esimerkissä
kuunnellaan paikallisesti HTTP:n kautta. Verkkosiirtotapa ei itsessään tee palvelimesta
turvallista asettaa etäyhteyksien saataville.

Projekti `src/Calculator` käyttää uudelleen aiemman esimerkin aritmeettisia työkaluja
ja lisää `next_five_prime_numbers`. Se käyttää `ModelContextProtocol.AspNetCore`
HTTP-pyyntöjen käsittelyyn. Alkulukujen tarkistusapuohjelma on yksityinen eikä sitä ole
tarjolla työkaluna. Alkulukutyökalu hyväksyy aloituslukuja enintään 1 000 000 asti;
suuremmat arvot palauttavat työkalun virheen. Negatiivisilla syötteillä haku alkaa luvusta 2.
Kukin pyyntö tarkistaa enintään 1 000 ehdokasta ja tukee peruutusta, joten
äärimmäiset syötteet eivät voi johtaa rajaamattomaan hakuun.

Aspire [Aspire](https://aspire.dev/get-started/what-is-aspire/) projektit
orkestroivat paikallisen palvelimen ja tarjoavat hallintapaneelin. Aspirea ei tarvita
laskimen suorittamiseen suoraan.

Löytäminen auttaa asiakasta selvittämään, mitä palvelin tukee. SDK hoitaa
löytämisen ja toisistaan riippumattomat pyynnöt: kukin pyyntö sisältää protokollatiedot ja
tarvittavat HTTP- `Mcp-Method`/`Mcp-Name` otsakkeet. Otsake on HTTP-pyyntöön
liitetty tieto. Nykyinen protokolla ei muodosta
yhteystason istuntoa.

## Koosta ja testaa ilman Azurea

Suorita repositorion juuresta:

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Testit tarkistavat aritmetiikan ja käyttävät virallista SDK-asiakasohjelmaa loopback-HTTP:n kautta,
joka pysyy koneellasi. Ne löytävät palvelimen, luettelevat ja kutsuvat jokaista
työkalua sekä tarkistavat virheet ja HTTP-otsakkeet. Ne tarkistavat myös välimuistikentät, jotka
kuvaavat, voiko asiakas käyttää tulosta uudelleen. Palvelin ei tarjoa
resursseja tai kehotteita.

Testijoukko käynnistää `Calculator` suoraan ja käynnistää sitten Aspire AppHostin ja
toistaa tarkistukset sille määritetyn HTTP-osoitteen kautta.

Jos käytät siirrettävää SDK:ta, aseta `DOTNET_HOST_PATH` sen suoritettavan tiedoston arvoksi, `DOTNET_ROOT` asennushakemiston arvoksi ja lisää kyseinen hakemisto nykyisen prosessin `PATH`PATH-muuttujan alkuun. Aspiren aliprosessit käynnistävät `dotnet`; `DOTNET_ROOT` yksinään ei valitse SDK:n suoritettavaa tiedostoa. Älä muuta koko koneen `PATH`.

Odotettu yhteenveto:

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

Jos haluat suorittaa vain laskimen ilman Aspirea, käytä tästä hakemistosta tätä komentoa:

```shell
dotnet run --project src/Calculator --launch-profile http
```

Oletusosoite on `http://127.0.0.1:5058/mcp`. Palvelin hyväksyy vain
määritettyjä paikallisia Host-nimiä ja osoitteita. `Origin` otsake yksilöi sen
sivun skeeman, isäntänimen ja portin, joka käynnisti selaimen pyynnön. Pyyntö
voi jättää `Origin`pois; jos se annetaan, sen on vastattava pyynnön skeemaa ja
osoitetta. Tämä on todentamaton paikallinen demo. Ennen etäkäyttöönottoa lisää
todennus ja
asianmukainen alkuperäkäytäntö. Aseta `AllowedHosts` käyttöönoton isäntänimeksi
eikä `*`.

Pidä pääte auki testauksen ajan ja pysäytä palvelin painamalla Ctrl+C. Jos
portti on varattu, pysäytä toinen prosessi tai määritä toinen
loopback-portti ja käytä samaa porttia asiakkaassasi. Jos koonti ilmoittaa
SDK-virheestä, tarkista `dotnet --list-sdks` tarvittava SDK.

## Käynnistä palvelin paikallisesti

1. Siirry päätteessä hakemistoon `04-PracticalImplementation/samples/csharp` .
1. Suorita seuraava komento palvelimen käynnistämiseksi:

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   Profiili `http` ei tarvitse HTTPS-varmennetta. Jos haluat käyttää oletus- `https` profiilia sen sijaan, luota ensin .NET-kehitysvarmenteeseen komennolla `dotnet dev-certs https --trust`.

1. Avaa Aspire-hallintapaneeli käyttämällä päätteessä tulostettua kirjautumislinkkiä.
   Huomaa **Resurssit** -luettelosta päätepisteen URL-osoite kohteelle `calc-mcp`. Portti
   voi poiketa erillisen palvelimen portista.

   ![Kuvakaappaus Aspire-hallintapaneelista, jossa näkyvät käynnissä oleva laskin ja sen päätepiste.](../../../../../translated_images/fi/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## Testaa Streamable HTTP:tä MCP Inspectorilla

Käytä [Node.js 26.14.0](https://nodejs.org/) ja
[lähdekoodista rakennettua Inspector CLI:tä](../../README.md#inspector-cli-setup). Kun
erillinen laskin on käynnissä, avaa toinen PowerShell-pääte, aseta
`INSPECTOR_CLI` kyseisen asennusohjeen mukaisesti ja suorita:

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

Luettelossa on viisi työkalua; alkulukukutsu palauttaa `[11,13,17,19,23]`.
Käytä todellista hallintapaneelin päätepisteosoitetta ja lisää perään `/mcp` jos testaat Aspirea
sen sijaan. Jos yhteys epäonnistuu, varmista, että palvelin on käynnissä ja että
portti täsmää.

## Testaa GitHub Copilot Chatilla VS Codessa

Kun erillinen palvelin on käynnissä, valitse VS Codessa Copilot-harness.
Suorita **Chat: Open Customizations**, valitse **MCP Servers**, sitten **Add Server**.
Valitse HTTP-palvelin ja anna `http://127.0.0.1:5058/mcp`. Valitse
työtilan juuren `.mcp.json` kohde, kun sitä tarjotaan, tai **Global** >
**Copilot Global** henkilökohtaista määritystäsi varten.

Vaihtoehtoisesti lisää tämä merkintä `mcpServers` -objektiin työtilan juuressa olevassa
`.mcp.json` tai Copilot-käyttäjämäärityksessäsi. Säilytä olemassa olevat merkinnät;
katso [määritysopas](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
tiedostojen sijainteja ja määritystä varten:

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

Vanhempi `.vscode/mcp.json` käyttää editorin hallitsemaa `servers` muotoa
paikallista yhteensopivuutta varten; kelvolliset määritelmät voidaan välittää Copilotille, mutta
Copilot-harness ei lue kyseistä tiedostoa suoraan.

Pyydä chatissa ”3 alkulukua luvun 6780 jälkeen” ja hyväksy työkalukutsu, jos
niin kehotetaan. Tarkista palautetut arvot: työkalu palauttaa viisi alkulukua, joten
avustajan on valittava niistä kolme ensimmäistä. Jos työkalu ei ole käytettävissä, varmista,
että palvelin on käynnissä ja tarkista palvelimen tila kohdassa **MCP Servers**.
Pelkän määrityksen lisääminen ei vahvista, että työkalukutsu toimii.
Voit myös pyytää seitsemän alkulukua luvun 111 jälkeen tai kysyä, miten 24 tikkaria
jaetaan tasan kolmelle lapselle, ja tarkastella, mitä työkaluja avustaja käyttää.

## Harkitse Azure-käyttöönottoa

Paikalliset testit eivät ota Azurea käyttöön eivätkä testaa todellisia pilvikutsuja. Käyttöönotosta
voi aiheutua kuluja. Määritä todennus ennen tämän demon asettamista julkisesti
saataville ja varmista pilvikäyttäytyminen erikseen.

Mukana oleva `azure.yaml` kuvaa Azure Container Apps -käyttöönottoa, mutta
paikallinen esimerkki ei tarjoa etätodennusta tai käyttöoikeuksien valvontaa.
Älä julkaise sitä sellaisenaan tai käytä esimerkin käyttöönotto-URL-osoitetta omana osoitteenasi. Noudata
etäkäyttöönoton [tarkistuslistaa](../../README.md#secure-a-remote-deployment),
määritä ja varmista käyttöoikeuksien hallinta sekä huolehdi resurssien siivouksesta ennen
käyttöönottoa.

## Mitä seuraavaksi?

**Tarkista:** Voiko HTTP-osoitteen perusteella valtuuttaa kutsujan käyttämään näitä työkaluja? Ei.
HTTP välittää pyynnöt; etäkäytettävissä olevan palvelimen on myös
todennettava kutsujat ja valtuutettava heidän toimintonsa.

HTTP-palvelin tarjoaa aritmeettiset työkalut paikallisesti; HTTP yksinään ei suojaa
niitä etäkäyttäjiä varten. Palaa [oppitunnin harjoitukseen](../../README.md#exercise)
tai jatka kohtaan [parhaat käytännöt](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->