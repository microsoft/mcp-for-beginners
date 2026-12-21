# Pythonin MCP-asiakasohjelma

Tämä oppitunti perustuu määritykseen [MCP-määritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Suorita asiakasohjelma, joka käynnistää paikallisen MCP-palvelimen ja viestii sen kanssa.

## Mitä opit

Selvitä palvelimen ominaisuudet, lue resurssi ja kutsu työkalua.

## Edellytykset

Käytä CPythonia **3.13.17** ja **mcp==2.3.0**.

## Määritä ja suorita

Suorita tästä hakemistosta:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

Ota ympäristö käyttöön macOS- tai Linux-järjestelmässä komennolla `source .venv/bin/activate`.
Asiakasohjelma käynnistää `server.py` stdio-yhteyden kautta komennolla `sys.executable`, selvittää
palvelimen, luettelee työkalut ja resurssit, lukee `greeting://World`ja kutsuu
`add(1, 7)`. Työkalun tulos on `{"result": 8}`.
Stdio tarkoittaa, että prosessit vaihtavat viestejä vakiosyötteen ja vakiotulosteen kautta;
`sys.executable` ilmaisee asiakasohjelmaa suorittavan Python-tulkin.

## Mitä opit

`Client(..., mode="2026-07-28")` estää automaattisen siirtymisen vanhaan
kättelyyn (alkuperäiseen protokollan neuvotteluvaihtoon). Kiinnitetyssä tilassa välimuistiin tallennetaan
synteettinen löytämistulos: arvo, joka luodaan
paikallisesti eikä saada palvelimelta. Tämän seurauksena
`session.discover()` voi palauttaa tuloksen ottamatta yhteyttä palvelimeen. Asiakasohjelma
käyttää nimenomaisesti `send_discover("2026-07-28")`, vahvistaa `DiscoverResult`ja
ottaa palautetun tuloksen käyttöön myöhemmissä pyynnöissä.
Tyypitetyt tulosoliot tarjoavat `.tools`, `.resources`ja `.resource_templates`;
ne eivät ole pelkkiä listoja.

Suorita repositorion juurihakemistosta
[yhteiset Python-testit](../../../tests/python/README.md).
Ne suorittavat asiakasohjelman myös toisesta työhakemistosta.

Katso valinnaista paikallista koodihakuharjoitusta varten
[koodihakua stdion kautta](./code-lookup/README.md). Siinä tarkastellaan eroa
kansion valitsemisen, prosessin käyttöoikeuksien ja mallidatan näkyvyyden välillä.

Lähdemalli: [virallisen SDK:n asiakasohjelmien siirtotavat](https://py.sdk.modelcontextprotocol.io/client/transports/).

## Vianmääritys

Jos asiakasohjelma ei pysty tuomaan moduulia `mcp`, ota käyttöön ympäristö, johon asensit
riippuvuudet. Jos ominaisuuksien selvittäminen epäonnistuu, tarkista virheilmoitus ja varmista, että
asiakas- ja palvelintiedostot ovat tässä ratkaisuhakemistossa.

## Testaa ymmärrystäsi

Miksi tämä asiakasohjelma lähettää eksplisiittisen ominaisuuksien selvityspyynnön? Pelkkä kiinnitetty tila voi
palauttaa välimuistiin tallennetun synteettisen tuloksen ottamatta yhteyttä palvelimeen.

## Yhteenveto

Asiakasohjelma käynnistää palvelimen, selvittää sen ominaisuudet ja kutsuu työkalua.

## Seuraavaksi

Jatka oppituntiin [LLM-asiakasohjelma](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->