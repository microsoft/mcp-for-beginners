# Missä oppitunti 3.14 siirtyi: kysy käyttäjältä tai mallilta

Tämä oppitunti perustuu määritykseen [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Erilliset blogitiivistelmän ja tuotekuvauksen esimerkit on
poistettu. Sampling on vanhentunut SEP-2577:n myötä, vaikka sen hyötykuorma kulkee
usean edestakaisen kierroksen pyynnön (MRTR). Uusissa toteutuksissa tulisi käyttää
suoria mallipalveluntarjoajien rajapintoja. Katso [käytöstä poistettujen ominaisuuksien rekisteri](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
ja [versiohistoria](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Mikä korvasi tämän

Valitse rivi sen mukaan, mitä yrität tehdä:

| Haluat… | Siirry kohtaan | Miksi |
| --- | --- | --- |
| **Kysy käyttäjältä** puuttuvaa, arkaluonteetonta arvoa | [3.18 usean edestakaisen kierroksen pyynnöt](../18-multi-round-trip/README.md) | Palvelin palauttaa `input_required` tuloksen, joka sisältää elicitation-pyynnön, ja asiakas yrittää uudelleen käyttäjän vastauksella. Python-, TypeScript- ja C# esimerkit ovat suoritettavissa. |
| **Kysy mallilta** tekstin luomista palvelimeltasi | [5.6 Kutsu mallia suoraan](../../05-AdvancedTopics/mcp-sampling/README.md) | Palvelin vastaa palveluntarjoajan määrityksistä, kustannusrajoista ja tunnistetiedoista. Tämä korvaa myös poistetun suoran LLM-vertailun. |
| **Kysy mallilta** asiakkaaltasi tai isännältäsi | [3.3 LLM-asiakkaat](../03-llm-client/README.md) | Asiakas hallitsee palveluntarjoajan tunnistetietoja, mallin valintaa ja työkalujen hyväksyntää. Esimerkeissä ovat mukana Python, TypeScript, C#, Java ja Rust. |
| **Anna palvelimelle kontekstia**, kuten tieto siitä, mitä asiakirjaa käytetään | [3.17 tilaton ydin](../17-stateless-core/README.md) ja [5.4 eksplisiittinen konteksti](../../05-AdvancedTopics/mcp-root-contexts/README.md) | Käytä sallittujen listalla olevia argumentteja, resurssien URI-tunnisteita ja kutsujaan sidottuja kahvoja Roots-ominaisuuden sijaan. |

Pidä jatkotila läpinäkymättömänä ja palauta se muuttumattomana. Tilan eheys ja
vanheneminen eivät korvaa kutsujan valtuutusta eivätkä estä päällekkäisiä kirjoituksia:
valtuuta jokainen uudelleenyritys ja käytä muutoksissa pysyvää, kutsujaan sidottua idempotenssia.
Jaetut [Python-tarkistukset](../tests/python/README.md#protocol-and-security-checks)
säilyttävät peukaloinnin, vanhenemisen ja pyynnön/kutsujaan sitomisen ja toiston kattavuuden
vain elicitationia käyttävällä testifixturella.

Tämä reitti säilyy korvaavana huomautuksena olemassa olevia kirjanmerkkejä varten. Sampling-määritystä
tai suoritettavaa Sampling-esimerkkiä ei enää ole tässä.

## Mitä seuraavaksi

Jatka aiheeseen [MCP Apps](../15-mcp-apps/README.md) tai palaa kohtaan
[oppimispolku](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->