# Rekisteröi Python-työkalut skeemojen avulla

Tämä oppitunti perustuu [MCP-määritykseen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Suorita matalan tason Python-palvelin, joka kuvaa ja validoi työkalun argumentit.
Skeema kuvaa odotetut argumenttien nimet ja tyypit.

## Mitä opit

Rekisteröi työkalu skeeman avulla ja kutsu sitä MCP-asiakasohjelmasta.

## Edellytykset

Käytä CPythonia **3.13.17** ja **mcp==2.3.0**.

## Asennus ja suoritus

Tästä hakemistosta:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

Aktivoi macOS- tai Linux-järjestelmässä komennolla `source .venv/bin/activate`.
Asiakas käynnistää matalan tason stdio-palvelimen ja kutsuu `add(5, 3)`.
Tulosteessa luetellaan `add` työkalu, ja tuloksen sisältö sisältää `8.0`.

## Mitä opit

`tools/schema.py` määrittää syötemallin Pydanticilla, Pythonin tietojen
validointikirjastolla;
`tools/add.py` yhdistää skeeman käsittelijään. Palvelin ilmoittaa
täydellisen `model_json_schema()` sen sijaan, että rakentaisi häviöllisen skeeman käsin uudelleen.
Se rekisteröi SDK:n `on_*` käsittelijät ja palauttaa työkalun virheet virheellisille syötteille.

Suorita [jaetut Python-testit](../../../tests/python/README.md) tietovaraston juuresta
Ne varmistavat työkalujen löytämisen, oikeat ja virheelliset kutsut, luettelon
vakauden sekä asiakasohjelman suorittamisen tämän hakemiston ulkopuolella.

Lähdemalli: [virallinen matalan tason palvelinopas](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Vianmääritys

Jos Python ei pysty tuomaan `mcp` tai `pydantic`, aktivoi virtuaaliympäristö ja
suorita uudelleen `python -m pip install -r requirements.txt` tästä hakemistosta.

## Tarkista ymmärryksesi

Miksi kannattaa antaa täydellinen syöteskeema? Se kertoo asiakasohjelmille, mitä argumentteja työkalu
hyväksyy, ja tukee validointia.

## Yhteenveto

Palvelin validoi työkalun argumentit skeemaa vasten ja käsittelee jokaisen kutsun.

## Seuraavaksi

Palaa [edistyneen palvelimen oppituntiin](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->