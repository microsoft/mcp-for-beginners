# Tämän esimerkin suorittaminen

Tässä oppitunnissa käytetään [MCP-määritystä 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tässä esimerkissä käytetään virallista Rust SDK:ta `rmcp` 3.12.1.

Suorita asiakas, joka yhdistää mallin paikalliseen laskinpalvelimeen.

## Mitä opit

Anna mallin valita työkalu ja palauta työkalun tulos lopullista vastausta varten.

## Edellytykset

Käytä Rust 1.100.1 -versiota (edition 2024); katso [virallinen asennusopas](https://www.rust-lang.org/tools/install).
Käytä koko repositoriokloonia, joka sisältää viereisen Rust-palvelimen ja Microsoft
Foundry-mallin käyttöönoton. Suorita komennot tästä hakemistosta. Palveluntarjoajalle lähetettävistä pyynnöistä
voi aiheutua kuluja.
Palveluntarjoajalle lähetetään kiinteä aritmeettinen kehote ja työkalumääritykset sekä
työkalun tulos, jos malli valitsee työkalun. Käytä ei-arkaluonteisia esimerkkejä,
jos muutat kehotetta.

Asiakas kutsuu käyttöönotettua Microsoft Foundry -mallia Azure OpenAI
v1-päätepisteen kautta.

> [!NOTE]
> Arvo, joka välitetään parametrina `model` on Foundry-käyttöönoton nimi, joka ei välttämättä ole
> taustalla olevan mallin nimi.

## -0- Microsoft Foundryn määrittäminen

```bash
# zsh/bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

```powershell
# PowerShell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

## -1- Esimerkin koonti

```bash
cargo build --locked
```

## -2- Esimerkin suorittaminen

```bash
cargo run --locked
```

Asiakas käynnistää laskimen MCP-palvelimen hakemistosta `01-first-server/solution/rust`
itsestään (komennolla `cargo run`), noutaa sen työkaluluettelon ja pyytää käyttöönotettua mallia
laskemaan kahden luvun summan. Jos malli valitsee `add`, asiakas näyttää ehdotetun
nimen ja argumentit hyväksyttäväksi. Kirjoita `y` suorittaaksesi
sen; mikä tahansa muu vastaus tai suorittaminen ilman vuorovaikutteista päätettä estää
kutsun. Hyväksyminen ei takaa, että työkalu on turvallinen. Jos kutsu hyväksytään, asiakas
lähettää tuloksen takaisin mallille ja tulostaa lopullisen vastauksen. Sanamuoto ja mallin
toiminta voivat vaihdella. Tuloste voi näyttää esimerkiksi tältä:

```text
Approve tool call {"arguments":{"a":3,"b":2},"tool":"add"}? [y/N] y
⚡ Calling tool: add
🤖 The sum of 3 and 2 is 5.
```

MCP-yhteys käyttää `server/discover` ilman alustuskättelyä.
SDK liittää jokaiseen pyyntöön version ja asiakkaan ominaisuudet.

## -3- Testaaminen ilman pilvipalvelun tunnistetietoja

```bash
cargo test --locked
```

Testissä käytetään paikallista mallinnettua päätepistettä ja oikeaa Rust MCP -palvelinta.
Testissä varmistetaan, että mallin valitsema työkalu estetään, jos syötettä ei anneta vuorovaikutteisesti.
Hyväksymisapuria testataan myös hyväksytyillä, hylätyillä ja tyhjillä vastauksilla.
Testi ei kutsu Azurea eikä edellytä avainta. Käynnissä oleva Foundry
-ajo edellyttää omaa käyttöönottoa ja tunnistetietoja.

## Mitä opit

Muunna MCP-työkalujen skeemat mallin funktiomäärityksiksi ja palauta työkalujen tulokset mallille.

## Vianmääritys

Jos palvelin ei käynnisty, tarkista, että koko klooni sisältää viereisen Rust
-palvelimen. Palveluntarjoajan virheiden yhteydessä tarkista samassa päätelaitteessa päätepiste, käyttöönotto ja avain
jakamatta avainta.

## Testaa ymmärryksesi

Ottaako `cargo test` yhteyttä pilvimalliin? Ei. Se käyttää paikallista mallimukaelmaa.

## Yhteenveto

Asiakas suorittaa mallin valitseman työkalun ja palauttaa tuloksen mallille.

## Seuraavaksi

Jatka kohdasta [palvelimen käyttäminen VS Codessa](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->