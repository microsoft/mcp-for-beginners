# Valinnainen harjoitus: paikallinen koodihaku stdion kautta

Tämä oppitunti kohdistuu [MCP-määritykseen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Käytä CPythonia **3.13.17** ja **mcp==2.3.0**, kuten
[Python-asiakkaan käyttöönotossa](../README.md). Tarvitset myös Gitin.

Luo väliaikainen Git-repositorio, valitse se nimenomaisesti ja käytä MCP-
asiakasta paikallisen hakutyökalun löytämiseen ja kutsumiseen. Pilvitiliä ei tarvita.
Kiinnitetyn riippuvuuden asentamisen jälkeen harjoitus ei tarvitse verkkoyhteyttä.

## Valmistele väliaikainen repositorio

Valitse tästä hakemistosta **uusi, tyhjä** kansio. Näissä esimerkeissä luodaan
kansio nimeltä `lookup-fixture` järjestelmän väliaikaishakemistoon ja kopioidaan sinne
vain mukana toimitettu esimerkki. Jos polku on jo olemassa, valitse toinen.

PowerShell:

```powershell
$env:LOOKUP_REPO = Join-Path $env:TEMP "lookup-fixture"
New-Item -ItemType Directory -Path $env:LOOKUP_REPO -ErrorAction Stop
git init $env:LOOKUP_REPO
Copy-Item fixture\example.py $env:LOOKUP_REPO
python client.py
```

macOS tai Linux:

```bash
export LOOKUP_REPO="$(mktemp -d)"
git init "$LOOKUP_REPO"
cp fixture/example.py "$LOOKUP_REPO/"
python client.py
```

Asiakas käynnistää `server.py` valitulla hakemistolla ja lähettää oikean
`server/discover`, luettelee `find_symbol`, ja kutsuu sitä haulle `parse_config`. Tuloksessa
Tulos ilmoittaa sen määritelmän rivillä 1 ja kutsun rivillä 6 tiedostossa
`load_config`Kokeile muokata väliaikaista `example.py` tiedostoa ja suorita asiakas uudelleen.
Kun olet valmis, poista vain luomasi väliaikainen kansio.

## Ymmärrä rajat

- Kansion valitseminen ei ole hiekkalaatikointia. Palvelinprosessilla on käyttöjärjestelmän
  käyttöoikeudet, jotka sen käynnistäneellä käyttäjällä on. Käytä väliaikaista kansiota,
  tarkista palvelin ennen sen suorittamista ja käytä tarvittaessa käyttöjärjestelmätason eristystä.
- Tämä esimerkkitoteutus lukee vain `example.py` eikä luo indeksiä tai välimuistia.
  Muut paikalliset koodihakupalvelimet voivat kirjoittaa indeksejä tai välimuisteja. `git init`
  itse kirjoittaa `.git` hakemiston.
- Tämä asiakas ei muodosta yhteyttä malliin. Malliin yhdistetty asiakas voi lähettää
  palautetut lähderivit palveluntarjoajalleen. Tarkista tiedot ja käyttöoikeudet ennen
  tällaisen integraation käyttöönottoa; älä lähetä salaisuuksia.
- Työkalu jäsentää Python-syntaksin suorittamatta tiedostoa. Se raportoi suorat
  nimikutsut, ei täydellistä tai varmennettua kutsugraafia: aliakset, metodit,
  dynaamiset kutsut, tuonnit ja suorituksenaikainen toiminta edellyttävät erillistä analyysia.
  Funktiodekoraattorien ja oletusarvojen kutsut liitetään ympäröivään
  funktioon tai moduulin laajuuteen, jos funktiota ei ole. Se lukee enintään 64 KiB
  ja hylkää symbolisen linkin kautta osoitetun `example.py`.

Suorita [Moduulin 03 yhteiset Python-testit](../../../../tests/python/README.md)
löytämisen, kutsut ja virheenkäsittelyn testaamiseksi. Yhteisön esimerkkinä
[Sem](https://github.com/Ataraxy-Labs/sem) on avoimen lähdekoodin koodihakupalvelin
joka soveltaa samankaltaisia ideoita oikeisiin repositorioihin. Se ei ole harjoituksen vaatima eikä
harjoituksen hyväksymä.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->