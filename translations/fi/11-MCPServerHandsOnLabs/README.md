# MCP-tietokanta- ja tiedonhakulaboratoriot

Tämä oppitunti perustuu [MCP-määritykseen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tämä valinnainen edistyneen tason polku seuraa moduulia 10 ja soveltaa aiempia MCP-käsitteitä
vähittäiskaupan käyttötapaukseen. Rakenna vain luku -tilassa toimiva vähittäiskaupan analytiikkapalvelin PostgreSQL:n avulla,
rivitason tietoturva (RLS)ja tuotteiden haku Azure OpenAIlla Microsoft
Foundryssa. Käytä **CPython 3.13.17**, **mcp 2.3.0**, ja halutessasi
**MCP Inspector 2.18.0**.
Seuraavat [kiinnitetyt riippuvuudet](../../../11-MCPServerHandsOnLabs/solution/requirements.txt) ja
[suoritettava ratkaisu](./solution/README.md) kuuluvat tähän opetuskokonaisuuteen.
Tiedonhaulla täydennetty generointi (RAG) ankkuroida mallin
Usean edestakaisen viestin pyyntö (MRTR) antaa palvelimen pyytää asiakkaalta
puuttuvia syötteitä ennen toiminnon suorittamista.

## Valitse seuraava laboratoriotyösi

Näissä 13 laboratoriossa käytetään yhtä jaettua sovellusta; ne eivät ole erillisiä palvelimia. Varaa
45–90 minuuttia laboratorioon, asetuksia, latauksia ja pilvipalvelujen käyttöönottoa lukuun ottamatta.
Alkuvaiheen laboratoriot selittävät suunnittelun; myöhemmät perustuvat asennukseen ja tietokantatyöhön.
Pilvi- ja isäntäkoneharjoitukset ovat valinnaisia ja edellyttävät lisäpalveluja.
Tämä opetusesimerkki ei ole tuotantokäyttöön hyväksyntä.

| Oppitunti | Painopiste | Lähde tai harjoitus |
| --- | --- | --- |
| [00 Johdanto](./00-Introduction/README.md) | MCP:n hyödyt, vähittäiskaupan vaatimukset, arkkitehtuuri, yritysmallit, teknologiat | Liiketoimintaperusteet ja luottamusrajat |
| [01 Arkkitehtuuri](./01-Architecture/README.md) | Kerrokset, usean vuokraajan tuki, yhteyksien poolaus, resurssien elinkaari, virheet ja kompromissit | `server.py`, `retail.py`, `schema.sql` |
| [02 Tietoturva](./02-Security/README.md) | RLS, Azure-identiteetti, valtuutus, auditointi, testaus ja uhkiin vastaaminen | Pääkäyttäjän tarkistukset, tapahtumakohtainen paikallinen konteksti, nykyinen HTTP-valtuutuksen suunnittelu |
| [03 Asennus ja määritys](./03-Setup/README.md) | Työkalut, Azuren käyttöönotto, säilöt, yhteydet, vianmääritys, työnkulku | Ensin offline-asennus; valinnaiset operaattorin hallitsemat palvelut |
| [04 Tietokanta](./04-Database/README.md) | Vähittäiskaupan skeema, pgvector, RLS, synteettiset tiedot, suorituskyky, varmuuskopiointi ja palautus | `schema.sql`, `seed.sql`, todellisen tietokannan varmennus |
| [05 Palvelin](./05-MCP-Server/README.md) | SDK-palvelin, yhteyspoolaus, introspektio, kyselyjen suoritus, konteksti, kunnonvalvonta, paikallinen testaus | Virallinen `MCPServer`, etsintä, stdio-kokoonpano |
| [06 Työkalut](./06-Tools/README.md) | Validointi, turvalliset kyselyt, introspektio, analytiikka, virheet, optimointi | Viisi reititettyä työkalua ja MRTR-myymälävalinta |
| [07 Haku](./07-Semantic-Search/README.md) | Upotukset, pgvector, semanttinen/hybridihaku, optimointi, suositukset | Palveluntarjoajasovitin, tietojen syöttö, järjestäminen ja suositustyökalut |
| [08 Testaus](./08-Testing/README.md) | Yksikkö-/integraatiotestit, virheenkorjaus, realistinen kuormitus, valvonta, CI | Offline-SDK:n/protokollatestit sekä valinnainen live-RLS-testi |
| [09 VS Code](./09-VS-Code/README.md) | Isäntäasetukset, chat, virheenkorjaus, kehotteet, työtila ja useat palvelimet | Nykyinen stdio-määritys ja eksplisiittiset pyyntöargumentit |
| [10 Käyttöönotto](./10-Deployment/README.md) | Monivaiheinen säilö, Container Apps, verkotus, PostgreSQL HA, CI/CD, skaalaus, valvonta | Stdio-säilö ja ehdollinen etäkäyttöönoton harjoitus; valinnainen [kahden replikan laboratorio](./10-Deployment/two-replicas/README.md) |
| [11 Valvonta](./11-Monitoring/README.md) | Application Insights, lokit, mittarit, hälytykset, koontinäytöt, toimintakäsikirjat | Paikallisen telemetrian ja valinnaisen pilvipalvelujen havainnoinnin harjoitukset |
| [12 Parhaat käytännöt](./12-Best-Practices/README.md) | Suorituskyky, vahvistaminen, skaalaus, ylläpito, kustannukset, yhteisö | Mitattava lopputyö ja tuotantokäytön hyväksymiskriteerit |

## Aloita tästä

**Edellinen oppimispolku:** [moduuli 10](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).
Jos sinulla on jo vastaavaa kokemusta MCP-palvelimen ja -asiakkaan käytöstä,
jatka tähän valinnaiseen vaiheeseen. Pythonin, komentorivin, perusasioiden
SQL:n ja ympäristömuuttujien tuntemuksesta on hyötyä.
Lue [johdanto](./00-Introduction/README.md), ja käy sitten laboratoriot läpi
järjestyksessä. Aloita [offline-testeistä](./solution/README.md#run-without-external-services)
ennen minkään käyttöönottoa. Python ja riippuvuuksien lataaminen ovat tarpeen;
Azurea, PostgreSQL:ää, Dockeria eikä VS Codea tarvita offline-testeihin.

Sovellus tarjoaa nimettyjä, parametrisoituja lukuoperaatioita rajoittamattoman
mallin kirjoittaman SQL:n sijaan. Turvallisia kyselyitä käsittelevässä oppitunnissa käsitellään silti introspektiota ja
analytiikkaa väittämättä, että SQL-avainsanojen suodatin olisi tietoturvaraja.
Myymälän valinta annetaan eksplisiittisesti jokaisessa kutsussa; puuttuva valinta käyttää
usean edestakaisen viestin pyyntöä (MRTR), ei yhteyden tilaa.

## Valitse oikeat tarkistukset

Offline-testit testaavat **virallista SDK:ta**, etsintää, JSON-RPC-stdioa,
pakollista `resultType`, version hylkäämistä, kaikkia viittä työkalua, MRTR:ää, argumenttien
validointia, operaattorin lokitusta stderr-virtaan ja injektoituja tietokannan/palveluntarjoajarajoja.
Ne **eivät** osoita PostgreSQL:n RLS:ää, pgvectorin järjestyksen laatua, Azure-identiteettiä,
Foundry-käyttöönoton saatavuutta, VS Code -yhteentoimivuutta, säilökoosteita,
eivätkä Azure-infrastruktuuria.

Live-tietokantatesti suoritetaan vain, kun `TEST_DATABASE_URL` osoittaa jo
käyttöön otettua, alustettua, kertakäyttöistä laboratorion tietokantaa. Ilman kyseistä asetusta pytest
ohittaa live-testin; tarkista RLS oikealla tietokannalla. Oletusarvoinen testikomento
ei ota käyttöön pilviresursseja, käynnistä Dockeria eikä aiheuta pilvikuluja.

## Viralliset lähteet

- [Muutoshistoria](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Python SDK 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
- [Valtuutus](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Tietoturvan parhaat käytännöt](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [MCP-yhteisö](https://modelcontextprotocol.io/community/communication)

Lopputyön jälkeen siirry [moduuliin 12](../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->