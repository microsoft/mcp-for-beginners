# Ensimmäinen MCP-palvelin Pythonilla

Tässä oppitunnissa käsitellään [MCP-määritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Rakenna paikallinen palvelin, joka tarjoaa aritmeettisia työkaluja ja tervehdysresurssin.
Palvelin käyttää vakiotulovirtaa ja -tulostetta (stdio) vaihtaakseen jäsenneltyjä
JSON-RPC-viestejä asiakkaan kanssa.

## Mitä opit

Käynnistä stdio-palvelin ja yhdistä asiakas sen työkaluihin ja resurssiin.

## Vaatimukset

Käytä CPythonia **3.13.17** ja virallista Python SDK:ta **mcp==2.3.0**.

## Määritä ja suorita

Luo tässä hakemistossa virtuaaliympäristö ja aktivoi se:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

macOS- tai Linux-käyttöjärjestelmässä aktivoi se komennolla `source .venv/bin/activate` sen sijaan.
Palvelin odottaa JSON-RPC-viestejä stdin-syötteessä; toimettomalta näyttävä pääte on odotettua.
Lopeta painamalla Ctrl+C. Jos haluat kokeilla esimerkkiasiakasta, avaa toinen pääte,
aktivoi sama virtuaaliympäristö ja suorita tästä hakemistosta:

```sh
python ../../../02-client/client_example_python.py
```

Asiakas käynnistää oman palvelimensa, etsii sen ja kutsuu `add` ja `subtract`,
sekä lukee `greeting://World`. Sen tuloste sisältää tulokset `8` ja `6` sekä
tervehdyksen `Hello, World!`. Se määrittää palvelimen polun riippumatta nykyisestä
hakemistostasi. Kun olet valmis, pysäytä ensimmäinen palvelin erikseen.

## Mitä opit

`MCPServer` johtaa tyyppivihjeistä työkalujen skeemat ja rekisteröi dynaamisen
resurssimallin. Skeema kuvaa työkalun odotettuja syötteitä; resurssimalli
sisältää muuttujan, kuten `{name}` osoitteessa `greeting://{name}`Tyyppi-
vihje, kuten `a: int`määrittää odotetun Python-arvotyypin. SDK hoitaa
etsinnän, pyyntömetatiedot (pyynnön mukana välitettävät tiedot), ja virheet.
Mukautettua protokollavirran sovitinta tai alustusvaiheen kättelyä ei tarvita.

Seuraa repositorion juuresta käsin
[yhteisiä Python-testiohjeita](../../../tests/python/README.md).
Niissä testataan varsinaista stdio-palvelinta, molempia työkaluja, resurssimallia,
virheellisiä argumentteja, deterministisiä listoja, välimuistivihjeitä ja tukemattomia versioita.

Lähde-esimerkki: [virallisen SDK:n ensiaskeleet](https://py.sdk.modelcontextprotocol.io/get-started/first-steps/).

## Vianmääritys

Jos asiakas ei pysty tuomaan moduulia `mcp`, aktivoi ympäristö, johon asensit
vaatimukset. Jos palvelin vaikuttaa toimettomalta, se on odotettua, kunnes asiakas
lähettää pyynnön stdio-yhteyden kautta.

## Testaa ymmärrystäsi

Tarvitseeko esimerkkiasiakas palvelinta, jonka käynnistit ensimmäisessä päätteessä?
Ei. Se käynnistää oman palvelinprosessinsa.

## Yhteenveto

Palvelin tarjoaa aritmeettisia työkaluja ja tervehdysresurssin stdio-yhteyden kautta.

## Seuraavaksi

Jatka oppaaseen [ensimmäiseen asiakkaaseesi.](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->