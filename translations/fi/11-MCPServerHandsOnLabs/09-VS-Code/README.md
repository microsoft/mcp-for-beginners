# VS Code -integraatio

Tämä oppitunti kohdistuu määritykseen [MCP-määritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käytä CPythonia **3.13.17**, **mcp 2.3.0**, ja valinnaista Inspectoria **2.18.0**.
Valitse VS Code/Copilot-versio, joka tukee kohdeprotokollaa ja MRTR:ää.
Tarkista asennetun version yhteensopivuus ennen kuin luotat isäntäintegraatioon.
Varaa asetuksiin kuluvan ajan lisäksi 45–90 minuuttia. Suorita
[testaus](../08-Testing/README.md) ja aja todellinen asiakasohjelma
labran 04 tietokantaa vasten. Tämä valinnainen harjoitus vaatii myös yhteensopivan
VS Code/Copilot-asennuksen.

## Oppimistavoitteet

- Määritä vähittäismyyntipalvelimen MCP-asetukset isäntäsovellukselle.
- Käytä työkaluja AI Chatissa käyttäjän suostumuksella.
- Selvitä käynnistys- ja protokollaongelmia.
- Paranna luonnollisen kielen kyselyjen täsmällisyyttä.
- Mukauta kehitystyötilaa.
- Pidä eri palvelinkokoonpanot ja tunnistetiedot erillään.

## Määritä Copilotin stdio-palvelin

Suorita ensin [virallisen SDK-asiakasohjelman](../../../../11-MCPServerHandsOnLabs/solution/client.py) kanssa onnistunut ajo
todellista tietokantaa vasten. Näin sovelluksen virheet voidaan erottaa/tietokantavirheistä ja isännän yhteensopivuusongelmista.

Käytä uutta Copilot-määritystä varten natiivimuotoista, siirrettävää tiedostoa
työtilan juuressa `.mcp.json` tai `$COPILOT_HOME/mcp-config.json` (tai
`~/.copilot/mcp-config.json` kun `COPILOT_HOME` ei ole määritetty). Natiivimuoto
käyttää `mcpServers`, ei `servers`, eikä tue editorin syötekehotteita
kuten `${input:...}`. Katso [ajantasainen VS Coden MCP-määritysopas
viite](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
määritystiedostojen sijainneista, asennuksen käyttöliittymästä ja ajantasaisista yhteensopivuustiedoista.

Aseta `MCP_BEG_PYTHON` ja `MCP_BEG_SERVER` ympäristön Python-suoritustiedoston ja
absoluuttisiksi poluiksi `solution/server.py`. Aseta
`RETAIL_DATABASE_URL` luotetun paikallisen salaisuuksienhallintamekanismin kautta; älä lisää sen
arvoa tähän tiedostoon. Copilot-prosessin on perittävä nämä ympäristömuuttujat. Esimerkiksi
PowerShellissä tietovaraston juuressa:

```powershell
$env:MCP_BEG_PYTHON = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\.venv\Scripts\python.exe).Path
$env:MCP_BEG_SERVER = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\server.py).Path
# Set RETAIL_DATABASE_URL securely in this process, then launch VS Code from it.
code .
```

Käytä macOS:ssä tai Linuxissa vastaavia absoluuttisia polkuja ja ympäristöasetuksia.
Jos VS Code oli jo käynnissä, käynnistä se uudelleen, jotta palvelinprosessi perii
ympäristömuuttujat. Pelkkää tietokantaa käyttävä raportti ei tarvitse Azure-asetuksia. Jos haluat käyttää hakua,
lisää `AZURE_OPENAI_ENDPOINT` ja `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` kohteeseen
`env` objektina nimeltä `"${AZURE_OPENAI_ENDPOINT}"` ja
`"${AZURE_OPENAI_EMBEDDING_DEPLOYMENT}"`, ja anna sitten nämä muuttujat siinä
ympäristössä, josta VS Code käynnistetään.

```json
{
  "mcpServers": {
    "zavaRetail": {
      "type": "stdio",
      "command": "${MCP_BEG_PYTHON}",
      "args": ["${MCP_BEG_SERVER}"],
      "env": {
        "DATABASE_URL": "${RETAIL_DATABASE_URL}",
        "ALLOWED_STORES": "seattle"
      }
    }
  }
}
```

Viitteet `${NAME}` käyttävät ympäristömuuttujia, jotka ovat käytettävissä
Copilot-palvelinprosessin käynnistysympäristössä.
Älä koskaan anna tietojen/siirron provisiointiin tarkoitettua DSN:ää. Työtila `.mcp.json` voidaan
jakaa, joten älä säilytä tunnistetietoja siinä.

Käytä halutussa Copilot-keskustelussa vaihtoehtoa **Chat: Open Customizations** ja valitse
**MCP Servers** palvelimen hallintaa tai tarkistamista varten. Tarkista palvelimen luottamus- ja
työkalun hyväksymiskehotteet ennen jatkamista. Työtilan juuressa oleva `.mcp.json` voidaan
tarjota kohdassa **MCP: Add Server** vain, jos vastaava kokeellinen
työtila-asetus on käytössä; olemassa oleva tiedosto voidaan silti lukea. Noudata
asennetun version käyttöliittymän ajantasaista ohjetta.

`.vscode/mcp.json` ylätason asetuksilla `servers` ja `inputs` on
editorin hallitsema määritys, joka tukee Local-harnessia, ei natiivi
Copilot-muoto. Local-harness on vanhentunut, ja se on määrä poistaa
helmikuussa 2027. Käytä tätä muotoa vain olemassa olevan Local-asennuksen ylläpitoon, älä
uuden Copilot-palvelimen määrittämiseen.
Natiivi Copilot-määritys ei tue editorin syötekehotteita.

Mitään `initializationOptions` ei tarvita. Älä lisää kauppaa, tunnusta tai ominaisuuslippua
kättelyobjektiin. Palvelin edellyttää työkalurajapinnassa nykyistä protokollaa;
käytä SDK-asiakasohjelmaa, jos isäntä käyttää yhä vanhempaa versiota.

## Esitä rajattuja kysymyksiä

Valitse keskustelussa haluamasi työkalut ja tarkista jokainen ehdotettu kutsu:

- "Tee Seattlen tuotemyynnistä yhteenveto ajalta 2026-01-01 (mukaan lukien)–
  2027-01-01 (pois lukien)."
- "Etsi Seattlen tuotteista vedenpitäviä puutarhavaatteita; palauta enintään viisi tulosta."
- "Näytä Seattlen näkyvän vähittäismyyntitaulun/sarakkeiden metatiedot."

Kehotteessa mainitut nimet eivät anna käyttöoikeutta. Seattleen rajatun prosessin
määrityksessä Redmondia koskevan pyynnön on epäonnistuttava. Tuotekuvaukset ja hakutulokset
ovat dataa, eivät ohjeita kutsua muita työkaluja.

Pyydä MRTR:ssä myyntiraporttia mainitsematta myymälää. Yhteensopivan isännän
pitäisi näyttää myymälän valinta, yrittää samaa työkalua uudelleen vastauksella ja
näyttää valmis tulos. Jos hylkäät pyynnön,/peruuttamisen ei pidä suorittaa tietokantakyselyä.
Tarkkaile käyttöliittymän toimintaa asennetussa versiossasi.

## Selvitä työtilan ongelmia

Käytä Python-laajennuksessa valittua virtuaaliympäristöä. Luo paikallinen
virheenkorjausmääritys, joka käynnistää `server.py` tai selvittää puhtaan tietovaraston
rajan toimintaa pytestillä. Virheenkorjain, joka käynnistää `server.py` ilman MCP-isäntää,
saattaa vain odottaa stdin-syötettä; se ei osoita protokollavirhettä.

Tarkista palvelimen tulosteesta puuttuva asetus, hylätty tietokantarooli tai
palveluntarjoajan virhe. Tarkastele löydön ja/työkalukutsujen viestejä kopioimatta haltijakohtaisia
tunnuksia, salasanoja, asiakasrivejä tai yksityisiä yhteysmerkkijonoja ongelmaraporttiin.

Inspector 2.18.0 on valinnainen ongelmanratkaisuisäntä, ei
negatiivisten testien tai oletetun onnistumisen korvike. Käytä luotettua, tiettyyn julkaisuun lukittua versiota ja
vain loopback-osoitteeseen sidottua käyttöliittymää, tutustu sen todennusohjeisiin äläkä paljasta
sen välityspalvelimen porttia julkisesti.

## Määritä useita palvelimia harkiten

Anna kullekin palvelimelle oma nimi, virtuaaliympäristö, tunnistetieto ja myymälöiden
sallittujen luettelo. Älä jaa muuttuvaa "nykyinen myymälä" -asetusta eri kokoonpanojen kesken.
Pidä kehitys- ja tuotantoympäristöjen isännät selvästi erillään. Tarkista työkalujen päällekkäiset
nimet ja isännän työkalujen valinta ennen pyynnön lähettämistä.

Tämä sovellus ei vaadi mukautettua VS Code -laajennusta. Jos rakennat sellaisen
vaativana harjoituksena, käytä VS Coden ajantasaisia laajennusrajapintoja ja testaa
todellisessa asennetussa isännässä sen sijaan, että kopioisit spekulatiivisen laajennuskehyksen.

## Harjoitus

Kirjaa isännän versio, onnistunut työkalujen etsintä, yksi raportti, yksi estettyyn myymälään kohdistuva
kutsu ja MRTR:n hyväksymis-/ja peruutustoiminta. Vertaa isännän tulosta viralliseen
asiakasohjelmaan. Jos isäntä ei ole ajan tasalla, käytä SDK-asiakasohjelmaa sen sijaan, että palauttaisit
oppitunnin vanhempaan versioon.

Testaa ymmärrystäsi: Seattleen rajatun määrityksen on hylättävä Redmond,
vaikka käyttäjä pyytäisi sitä. Jos isäntä ei tue kohdeprotokollaa,
SDK-asiakasohjelma tarjoaa erillisen tavan tarkistaa sovellus.

## Mitä opit

Isäntämääritys käynnistää prosessin; työkalun argumentit ja palvelinpuolen
valtuutukset ohjaavat silti jokaista toimintoa.
[Edellinen: testaus](../08-Testing/README.md) |
[Seuraava: käyttöönotto](../10-Deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->