# GitHub-työnkulun MCP-palvelin

Opi vaatimaan nimenomainen valtuutus Git-kloonaamiseen ja editorin käynnistämiseen.
Tämä oppitunti kohdistuu määritykseen [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Käytä CPythonia **3.13.17**, MCP SDK:ta **2.3.0**, valinnaista debugpy:tä **1.8.22**,
ja valinnaista Inspectoria **2.18.0**. Nämä paikalliset opetustyökalut eivät ole
todennettu tuotantopalvelu.

Tämä on [Lab 4](../../README.md):n suoritettava oheismateriaali. Palvelin tarjoaa
kaksi työkalua, mutta käyttäjän on hyväksyttävä niiden sivuvaikutukset nimenomaisesti.
Sallittujen luettelo sisältää ne repositorioiden URL-osoitteet, jotka käyttäjä hyväksyy.

## Asenna ja suorita

Suorita PowerShellissä tästä hakemistosta:

```powershell
python -m venv "$env:TEMP\mcp10-github"
$python = "$env:TEMP\mcp10-github\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Päätepiste on `http://127.0.0.1:3001/mcp`. Käytä stdio-asiakkaissa samaa
tulkkia komennon kanssa `src\__init__.py stdio`. Molemmat työkalut ovat heti luettelossa,
mutta sivuvaikutukset estetään, kunnes käyttäjä määrittää käyttöoikeudet.
Pysäytä HTTP-palvelin komennolla Ctrl+C, kun olet valmis.

Jos käytät uv:tä, aseta `UV_PROJECT_ENVIRONMENT` lyhyeksi erilliseksi poluksi, esimerkiksi
`$env:TEMP\mcp10-github-uv`. Suorita tallennetun transitiivisen riippuvuusratkaisun käyttämiseksi
`uv sync --frozen --extra dev
--python 3.13.17`, ja sitten `uv run --frozen python src/__init__.py http`.
Katso [moduulin asennus- ja alustakohtaiset huomautukset](../../../README.md#install-and-test-the-complete-module).

## Valtuuta tietty työnkulku

Pysäytä kuuntelija ennen ympäristön muuttamista. Valitse omassa päätelaitteessasi
erillinen, jo olemassa oleva työtila, joka ei ole opetussuunnitelman työkopio.
Käytä HTTPS-yhteydellä GitHub-repositoriota, jonka lukemiseen sinulla on oikeus:

```powershell
$env:MCP_WORKSPACE = "C:\mcp-workshop"
$env:MCP_ALLOWED_REPOSITORIES = "https://github.com/YOUR-OWNER/YOUR-REPOSITORY"
# Optional, only after approving desktop launches:
$env:MCP_ALLOW_EDITOR = "1"
$env:MCP_VSCODE_EXE = "C:\PATH-TO-TRUSTED-VSCODE\Code.exe"
& $python .\src\__init__.py http
```

Luo ensin itse `C:\mcp-workshop` : palvelin ei valitse työtilaa
puolestasi. macOS- ja/Linux-järjestelmissä käytä absoluuttista, natiivia VS Code -suoritustiedoston polkua, älä
komentotulkin käärettä. Insiders-versio käyttää `MCP_VSCODE_INSIDERS_EXE` ja
`use_insiders: true` työkalun argumenttia.

| Työkalu | Argumentit | Onnistunut rakenteinen tulos |
| --- | --- | --- |
| `git_clone_repo` | `repo_url`, `target_folder` | Kansio ja URL-osoite |
| `open_in_vscode` | `folder_path`, `use_insiders` | Kansio ja editori |

Käytä kloonauksessa täsmälleen sallittua URL-osoitetta ja uutta suhteellista kohdekansiota.
Editorin käynnistämiseen tarvitaan olemassa oleva suhteellinen kansio ja valinnainen `use_insiders`.
Useita hyväksyttyjä repositorioiden URL-osoitteita voi erottaa pilkuilla. Yleismerkkejä,
URL-osoitteisiin upotettuja tunnistetietoja, paikallisia Git-URL-osoitteita tai mielivaltaisia isäntiä ei hyväksytä.
Alimoduuleja ei kloonata rekursiivisesti. Kansioiden on sijaittava kokonaan
työtilan sisällä. Älä anna epäluotetuille paikallisille käyttäjille kirjoitusoikeutta tähän
työtilaan: polkutarkistukset eivät suojaa samanaikaisilta tiedostojärjestelmän muutoksilta.

Testaa ensin työkalujen löytyminen ja kieltäytymiskäyttäytyminen käyttämällä
[jaettuja Inspector-ohjeita](../../../inspector/README.md). Oikea kloonaus
edellyttää käyttäjän hyväksyntää ja verkkoyhteyttä. Työkalun tulos, joka vahvistaa editorin
käynnistämisen, ei todista, että sen graafinen käyttöliittymä näkyi tai että projekti on luotettava.
Tarkista kloonattu koodi ja käytä VS Coden työtilan luottamusta ennen laajennusten,
tehtävien tai projektiskriptien käyttöönottoa.

## Virheenkorjaus ja testaus

Pysäytä kuuntelija ja käynnistä se debugpy:n alaisuudessa:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Valitse VS Codessa ympäristö ja yhdistä Python Debugger porttiin 5678.
Yhdistä MCP-asiakas erikseen; automaattista Toolkit-käynnistysprofiilia ei ole.

Voit testata työkaluja ilman ulkoisia GitHub- tai työpöytätoimintoja käyttämällä
[moduulin juuritason validointiympäristöä](../../../README.md#install-and-test-the-complete-module).
Suorita moduulihakemistosta:

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Testit käyttävät väliaikaista Git-repositoriota, kaapattua editoriprosessia ja todellista MCP-työkalujen
suoritusta. Ne eivät kloonaa GitHubista, muuta opetussuunnitelman työkopiota
eivätkä käynnistä varsinaista editoria.

## Käyttöönoton rajat

HTTP kuuntelee loopback-osoitteessa tarkan Host-/ja Origin-sallittujen luettelon mukaisesti. Aseta `PORT` muuttaaksesi
sitä ja päivitä kaikki asiakkaiden URL-osoitteet. Älä julkaise todentamatonta kuuntelijaa.
Suosi työpöytäsovelluksissa stdio-yhteyttä. Tuotantokäyttö edellyttää
[valtuutus- ja eristyskäytäntöjä,](../../../README.md#connect-and-deploy-safely)
jotka kuvataan moduulin yleiskatsauksessa.

## Vianmääritys

- Jos kloonaus evätään, tarkista, että URL-osoite vastaa täsmälleen jotakin kohteen
  `MCP_ALLOWED_REPOSITORIES`merkintää ja että `MCP_WORKSPACE` on olemassa. Käynnistä
  palvelin uudelleen ympäristömuuttujien muuttamisen jälkeen.
- Jos kohde on jo olemassa, valitse toinen suhteellinen kansio. Jos tapahtuu
  aikakatkaisu, tarkista mahdollinen osittainen kohde ennen uudelleenyritystä.
- Jos editorin käynnistäminen evätään, varmista hyväksyntäsi, `MCP_ALLOW_EDITOR`,
  natiivi suoritustiedostopolku ja olemassa oleva kansio. Käynnistysyritys
  ei todista, että editorin ikkuna avautui.
- Jos portti 3001 on varattu, pysäytä toinen kuuntelija tai aseta `PORT` ja päivitä
  asiakkaan URL-osoite.

Palaa kohteeseen [Lab 4](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->