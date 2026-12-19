# Lab 3: Rakenna ja debuggaa sääpalvelin

Julkaise tyypitetty säätyökalu, resurssi ja kehote MCP SDK:n avulla **2.3.0**,
ja tarkastele sitten niiden toimintaa stdio- ja Streamable HTTP -yhteyksien kautta.
Tämä oppitunti perustuu määrityksen versioon [MCP-määritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Taso:** Keskitaso. **Kesto:** 45–90 minuuttia, asennukseen, latauksiin
ja pilvipalveluiden käyttöönottoon kuluvaa aikaa lukuun ottamatta.

## Oppimistavoitteet

- Määritä syötteiden rajoitukset ja työkalujen jäsennellyt tulosteet.
- Erota työkalun suoritusvirheet JSON-RPC-protokollavirheistä.
- Tuo työkalun rinnalle resurssi ja kehote.
- Debuggaa nykyisen protokollan palvelinta ilman vanhaa kättelyä.
- Yhdistä yhteensopiva työpöytäisäntä olettamatta, että Toolkitin tiedostot on luotu automaattisesti.

## Edellytykset

Suorita ensin [Lab 2](../lab2/README.md). Käytä CPython-versiota **3.13.17**, valinnaista
debugpy:tä **1.8.22**, ja valinnaista Inspectoria **2.18.0** Node.js:n kanssa **26.14.0 LTS**.
Kaikki asennuksen/suorittamiseen tarvittavat komennot ovat [sääesimerkin README-tiedostossa](code/weather_mcp/README.md).

## Tutki palvelinta

MCP- **työkalu** suorittaa toiminnon, ja **resurssi** tarjoaa URI:n avulla tunnistettavaa dataa
ja **kehote** on uudelleenkäytettävä viestimalli. Skeema kuvaa
kentät ja rajoitukset, joita asiakas voi tarkastella ennen työkalun kutsumista.

Avaa [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/src/server.py).
`MCPServer` on SDK 2.x:n korkean tason palvelinluokka; se korvaa 1.x:n
`FastMCP` nimen. Tämä `get_weather` funktio hyväksyy rajatun, ei-tyhjän
sijainnin ja palauttaa Pydantic- `Weather` mallin. SDK luo sekä syöte-
että tulosskeemat ja tuottaa `structuredContent`.

Työkalu palauttaa satunnaisen sääennusteen sijaan determinististä opetuskäyttöön tarkoitettua dataa.
Sen `source` kenttä kertoo, ettei tulos ole reaaliaikaista säätä. Tyhjä tai pelkkää välilyöntiä sisältävä
sijainti aiheuttaa virheen; virhettä ei palauteta onnistuneena merkkijonona.

Resurssi `weather://guide` kuvaa tätä rajoitusta. Kehote pyytää mallia kertomaan siitä. Luettele ja kutsu kaikkia kolmea toimintotyyppiä `weather_report`
Inspectorilla; älä sekoita kehote-mallia ohjeeseen, joka suorittaa työkalun
automaattisesti.
Älä suorita työkalua automaattisesti.

## Suorita ja yhdistä

Noudata [esimerkin määritysohjeita](code/weather_mcp/README.md#install-and-run).
Sisääntulopiste tukee `stdio`, `http`sekä `streamable-http` -aliasta.
HTTP kuuntelee osoitteessa `http://127.0.0.1:3001/mcp`ja siinä on eksplisiittiset Host-/Origin-tarkistukset,
JSON-vastaukset ja tilattomat pyynnöt.

Lisää tämä päätepiste nykyisen protokollan Toolkit Agent Builderissa mukautetuksi
Streamable HTTP MCP -palvelimeksi ja valitse käytettävissä oleva mallin käyttöönotto. Kysy:
`What does the Seattle weather fixture say, and is it a live forecast?`
Varmista, että vastaus kertoo datan olevan synteettistä.

Jos sinulla ei ole hyväksyttyä käyttöönottoa, ohita Agent Builder ja käytä
Inspectoria tai alla olevia automaattisia testejä. Esimerkki ei tarjoa
Agent Builderin automaattista käynnistysprofiilia.

## Debuggaa ja varmista

Käytä [Inspectorin lähteen määritysohjeita ja CLI-komentoja](../inspector/README.md).
Etsi palvelin ja luettele työkalut,/resurssit/ja kehotteet; kutsu `get_weather`, lue
`weather://guide`ja hae `weather_report` sijaintiargumentilla.
Tarkastele jäsenneltyä työkalusisältöä ja saatavilla olevia välimuistivihjeitä. Inspectorin
CLI saattaa jättää pois siirtotason kirjekuoren `resultType: "complete"`.
Seattlen tapauksessa odotusarvot ovat `temperature_c` 21, `condition` `Sunny`, sekä `source`
, joka ilmaisee tuloksen olevan opetuskäyttöön tarkoitettu testidata. Samat arvot eivät ole minkään kaupungin
sääennuste.

Esimerkin [debuggausohjeet](code/weather_mcp/README.md#debug-and-test)
käynnistävät debugpy:n vain loopback-liittymässä. Aseta keskeytyskohta tiedostoon `get_weather`, liitä
VS Code ja kutsu sitä asiakkaastasi. Debugger-prosessin käynnistyminen ei
todista, että visuaalinen isäntä olisi yhdistänyt.

Suorita moduulin juuren validointiympäristössä:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Nämä ovat SDK:n todellisia reittejä, eivät pelkkiä kutsuja Python-funktioon. Testit kattavat
nykyiset metatiedot ja reititysotsakkeet, resurssit/kehotteet, virheelliset syötteet,
puuttuvan resurssin virheen `-32602`sekä erilliset HTTP-pyynnöt ilman
alustusta tai istuntotunnusta.

## Tarkista ja selvitä ongelmat

Miksi tarjota sekä työkalu että resurssi? Työkalu palauttaa jäsennellyn
sijaintia koskevan havainnon; resurssi selittää, miten sitä tulkitaan.
Kehote on malli, eikä se itsessään kutsu työkalua. Tyhjä sijainti on
virhe, ei sääennuste.

Jos HTTP-portti on varattu tai Inspector ei saa yhteyttä, pysäytä toinen kuuntelija
ja tarkista URL ja siirtotapa kohdassa
[esimerkin vianmääritysohjeet](code/weather_mcp/README.md#troubleshooting).

Tutustuit kaikkiin kolmeen toimintotyyppiin ja niiden rajoituksiin. Palaa
[edelliseen oppituntiin: Lab 2](../lab2/README.md)tai jatka
[Lab 4: Automatisoi kehitystyönkulku](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->