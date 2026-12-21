# Yritystason todennuslaboratorio: TypeScript-ratkaisu

> Tämä oppitunti perustuu määritykseen [MCP-määritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tässä porttauksessa laboratorion keskeinen sopimus toteutetaan saman prosessin sisällä samoilla paikallisilla myöntäjillä,
audience-arvoilla ja asiakastunnuksilla kuin [Python-ratkaisussa](../python/README.md). Se
ei tarvitse MCP SDK:ta, koska se käsittelee tunnusten myöntämistä ja tarkistamista eikä
MCP-siirtotapaa. Jokaisella ajokerralla luodaan allekirjoitusavaimet, joten tietovarastossa ei ole
avaimia.

## Edellytykset

- Node.js 26.14.0
- Ei pilviresursseja, tilejä eikä verkkoyhteyttä

## Suorittaminen

Suorita tästä kansiosta:

```powershell
npm ci
npm run build
npm test
```

Odota `tests 13`, `pass 13`sekä `fail 0`. Voit tulostaa kunkin skenaarion
tunnisteettoman yhteenvedon suorittamalla `npm start`.

## Mitä testit osoittavat

Jokainen testi päättyy auditointiin, joka `src/audit.ts`varmistaa jokaisen myönnetyn tai hyväksytyn tunnuksen ja keskeyttää suorituksen, jos jokin työnkulku laajensi käyttöoikeuksia. Työnkulusta, jonka on pysähdyttävä, ei myöskään palauteta tunnusta eikä työkalun tulosta.
Myönnetty tai hyväksytty tunnus; keskeyttää suorituksen, jos jokin työnkulku laajensi käyttöoikeuksia. Työnkulusta, jonka on pysähdyttävä, ei myöskään palauteta tunnusta eikä työkalun tulosta.
Edellytyksenä on myös, ettei pysäytettävä työnkulku palauta tunnusta eikä työkalun tulosta.

| Kriteeri | Testi |
| --- | --- |
| ID-JAG-vaihdossa käytetään kolmea eri audience-arvoa, ja MCP-palvelin hylkää ID-JAG-tunnuksen | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| Asiakastunnistetunnuksella ei ole käyttäjän subjektia, eikä sillä voi kutsua käyttäjän delegointia edellyttävää työkalua | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| Väärän audience-arvon tunnus hylätään, ja mukana on oikein kohdistettu vertailutapaus | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| Siirtyminen käyttäjän delegointiin, kun EMA:ta ei ole ilmoitettu | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| Siisti virhetilanne, kun EMA on pakollinen tai varavaihtoehtoa ei ole | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| RFC 9207:n `iss` ristiriita pysäyttää asiakkaan ennen tunnuksen pyytämistä | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| Hylätty päivitystunnus johtaa uuteen valtuutukseen samoilla käyttöoikeusalueilla | `handles a declined refresh token by re-authorizing with the same scopes` |
| Ei `offline_access` pyyntöä, jos AS ei ilmoita sitä | `doesn't ask for offline_access when the AS doesn't list it` |
| Päivitys ei koskaan lisää käyttöoikeusalueita | `never lets a refresh add scopes` |
| Polulliset metatietojen URL-osoitteet SEP-2351:n mukaisessa järjestyksessä | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| Tunnistetiedot indeksoidaan myöntäjän mukaan | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| Käyttäjän delegointi PKCE:llä, `resource`, ja vahvemmalla tunnistautumisella | `user delegation steps up to notes:write and acts for Alice` |

Jos poistat `iss` vertailun `checkAuthorizationResponse` kohdasta
`src/client.ts`, kaksi RFC 9207 -testiä epäonnistuu.

## Mitä tämä porttaus ei toista

Python-laboratorio käsittelee myös seuraavat asiat, joita tämä porttaus ei kata:

- MCP Python SDK:n todennuspalveluntarjoajat testifixtureja vasten
- CIMD- ja DCR-rekisteröinti palvelimen siirron jälkeen sekä DCR `application_type`
- ID-JAG-vaatimustenmukaisuuspoikkeamien ja IdP-ryhmäkäytäntöjen taulukot
- Testi, joka lähettää ristiriitaiset `Mcp-Method` tai `Mcp-Name` -otsakkeet. Resurssipalvelin
  tarkistaa ne, mutta mikään tämän porttauksen testi ei lähetä ristiriitaa.
- Transkription ja README-tiedoston yhdenmukaisuustarkistukset

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->