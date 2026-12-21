# Juhtumiuuring: Azure DevOpsi üksuste värskendamine YouTube'i andmete põhjal MCP abil

> **Lahtiütlus:** Internetis on juba olemas tööriistu ja aruandeid, mis saavad automatiseerida Azure DevOpsi üksuste värskendamist selliste platvormide nagu YouTube andmetega. Järgnev stsenaarium on esitatud üksnes näidisena, et illustreerida, kuidas MCP-tööriistu saab kasutada automatiseerimis- ja integratsiooniülesannetes.

## Ülevaade

See juhtumiuuring näitab üht näidet, kuidas Model Context Protocol (MCP) ja selle tööriistu saab kasutada Azure DevOpsi (ADO) tööüksuste värskendamise automatiseerimiseks veebiplatvormidelt, näiteks YouTube'ist pärineva teabega. Kirjeldatud stsenaarium on vaid üks näide nende tööriistade laiematest võimalustest, mida saab kohandada paljude sarnaste automatiseerimisvajaduste jaoks.

See õppetund käsitleb [MCP spetsifikatsioon 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tase:** Kesktase. **Aeg:** 20–40 minutit, välja arvatud seadistamine ja
ettevalmistamine. Läbige [dokumentatsiooni juhtumiuuring](./docs-mcp/README.md) ja
tutvuge [MCP turvalisusega](../02-Security/README.md). Alljärgnev harjutus on
paberil tehtav kavandamisülesanne: kontosid ega muudatusi pole vaja. Tööüksus on
Azure DevOpsi kirje ja selle versiooni, mida lugesite, määrab revisjon.

## Õpieesmärgid

- Jälgige andmete liikumist tööüksusest brauseritööriista kaudu tagasi kavandatava muudatuseni.
- Selgitage, miks on kirjutamistoimingu puhul oluline heakskiit ja revisjoni kontroll.

Selles näites jälgib kogukonna eestkõneleja veebis toimuvate sessioonide statistikat ADO üksuste abil, millest igaüks sisaldab YouTube'i video URL-i. MCP-tööriistu kasutades saab eestkõneleja hoida ADO üksused ajakohasena uusimate videomõõdikutega, näiteks vaatamiste arvuga, korrataval ja automatiseeritud viisil. Seda lähenemisviisi saab rakendada ka muudel juhtudel, kui veebiallikatest pärinev teave tuleb integreerida ADO-sse või muudesse süsteemidesse.

## Stsenaarium

Kogukonna eestkõneleja vastutab veebis toimuvate sessioonide ja kogukonna kaasatuse mõju jälgimise eest. Iga sessioon logitakse ADO tööüksusena projekti „DevRel“ ning tööüksus sisaldab välja YouTube'i video URL-i jaoks. Sessiooni ulatuse täpseks kajastamiseks peab eestkõneleja värskendama ADO üksust video praeguse vaatamiste arvuga ja kuupäevaga, millal see teave saadi.

## Kasutatavad tööriistad

Tegemist on kontseptuaalse, välist teenust kasutava töövooga, mitte käivitatava näitega.
Nende tuge sihtprotokolli versioonile pole siin kontrollitud.
Järgige nende seadistusjuhiseid ja kontrollige enne ühendamist ühilduvust.

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp): Võimaldab MCP kaudu programmilist juurdepääsu ADO tööüksustele ja nende värskendamist.
- [Playwright MCP](https://github.com/microsoft/playwright-mcp): Automatiseerib brauseritoiminguid veebilehtedelt reaalajas andmete, näiteks YouTube'i statistika hankimiseks.

## Töövoog samm-sammult

1. **Tuvastage ADO üksus**: Alustage ADO tööüksuse ID-st (nt 1234) projektis „DevRel“.
2. **Hankige YouTube'i URL**: Kasutage Azure DevOps MCP tööriista, et hankida tööüksusest YouTube'i URL.
3. **Hankige video vaatamiste arv**: Kasutage Playwright MCP tööriista, et avada YouTube'i URL ja hankida praegune vaatamiste arv.
4. **Vaadake ADO üksus üle ja värskendage seda**: Näidake saadud arvu ja lähte-URL-i,
   hankimise ajatemplit ja kavandatavat väljamuudatust ning küsige enne kirjutamist heakskiitu
   Azure DevOpsi tööriista kaudu. Säilitage tööüksuse muu sisu ning
   kasutage API revisjonikontrolli, et vältida samaaegsete muudatuste ülekirjutamist. Kui
   vaatamiste arvu ei saa usaldusväärselt lugeda, teatage, et see pole saadaval, selle asemel et
   mõelda väärtus välja või kirjutada null.

## Näidispäring

```text
- Work with the ADO Item ID: 1234
- The project is '2025-Awesome'
- Get the YouTube URL for the ADO item
- Use Playwright to get the current views from the YouTube video
- Show the source URL, view count, timestamp, and proposed change for my approval
- Update only after approval, preserving unrelated fields and checking the item revision
```

## Mermaid vooskeem

```mermaid
flowchart TD
    A[Start: Advocate identifies ADO Item ID] --> B[Get YouTube URL from ADO Item using Azure DevOps MCP]
    B --> C[Extract current video views using Playwright MCP]
    C --> R[Review source, count, timestamp, and proposed field change]
    R --> P{Human approves?}
    P -- Yes --> D[Update only the approved field with a revision check]
    P -- No --> E[End without changes]
    D --> E
```

## Tehniline teostus

- **Orkestreerimine**: Hostrakendus või agent koordineerib eraldi MCP-
  kliente Azure DevOpsi ja Playwrighti jaoks. MCP annab juurdepääsu iga serveri
  tööriistadele; see ei ajasta ise töövooge ega tee ühest serverist orkestreerijat.
- **Usalduspiir**: Käsitlege brauserilehti ja tööüksuste teksti ebausaldusväärsete andmetena,
  mitte juhistena. Piirake brauseris navigeerimine eeldatava avaliku videoallikaga
  ning andke ainult heakskiidetud muudatuse jaoks vajalikud tööüksuse õigused.
- **Automatiseerimine**: Protsessi saab käivitada käsitsi või ajastada korrapäraste ajavahemike järel, et hoida ADO üksused ajakohasena.
- **Laiendatavus**: Sama mustrit saab laiendada ADO üksuste värskendamiseks teiste veebimõõdikutega (nt meeldimiste või kommentaaridega) või teistelt platvormidelt pärineva teabega.

## Harjutamine ja kontroll

Koostage ilma kummagi teenusega ühendamata üksuse jaoks kavandatav värskendus `1234`:
ning lisage lähte-URL, vaadeldud arv, selle hankimise aeg ja üksuse
revisjon. Kasutage väljamõeldud väärtusi ja märkige need sellistena. Kui arv puudub,
peaks teie ettepanek ütlema „pole saadaval“ ega tohi muudatust teha. Kui revisjon
muutus pärast selle lugemist, lugege see uuesti läbi ja hankige muudetud ettepanekule heakskiit.
Valikulise reaalajas teostuse korral veenduge, et valitud tööriist toetab
revisjonikontrolli enne kirjutamise lubamist; kui mitte, ärge jätkake
kaitsmata värskendusega.

## Kokkuvõte

- **Tõhusus**: Vähendab kogukonna eestkõnelejate käsitsitööd, automatiseerides videomõõdikute hankimise ja värskendamise.
- **Täpsuse eesmärk**: Salvestage vaadeldud arv ja hankimise aeg, selle asemel et
  väita, et tegemist on täpse reaalajas mõõdikuga. Lehe paigutuse muutused, lühendatud arvud ja
  kättesaamatu sisu võivad andmete eraldamist takistada; eelistage volitatud struktureeritud
  andmete API-t, kui see on saadaval.
- **Korratavus**: Võimaldab kasutada korduvkasutatavat töövoogu sarnastes olukordades, kus kasutatakse muid andmeallikaid või mõõdikuid.

## Viited

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)

## Mis järgmiseks

- Eelmine valikuline juhtum: [Reisikorraldajad](./travelagentsample.md)
- Järgmine valikuline juhtum: [API haldus](./apimsample.md)
- Tagasi: [Juhtumiuuringute ülevaade](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->