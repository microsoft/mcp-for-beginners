# Juhtumiuuring: Azure AI reisibotid

## Ülevaade

[Azure AI reisibotid](https://github.com/Azure-Samples/azure-ai-travel-agents)
on mitme agendiga näidisrakendus. Selle orkestraator tõlgendab reisi
päringut ja kutsub MCP-klientide kaudu spetsiaalseid tööriistu. MCP standardib nende
tööriistade kasutamist; see ei orkestreeri ise agente ega salvesta vestlusi.

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tase:** Kesktase. **Aeg:** 20–40 minutit, seadistamiseks, allalaadimiseks
ja pilvekeskkonna ettevalmistamiseks kuluvat aega arvestamata. Lõpeta esmalt [dokumentatsiooni juhtumiuuring](./docs-mcp/README.md)
. Uurimiseks on vaja brauserit ja lingitud lähtekoodi; rakenduse käivitamine
on valikuline.

Orkestraator *orchestraator* on rakenduse kood, mis koordineerib samme. MCP-klient
ühendab rakenduse serveriga, mis pakub toiminguid ehk tööriistu.

See kirjeldus põhineb algsel
[README-l versioonil c80ca461](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md),
, mida kontrolliti 3. detsembril 2026. Välise rakenduse ühilduvust
MCP 2026-07-28-ga pole siin kontrollitud. Arhitektuuri kirjeldus ei tõenda
protokolli tuge ega tootmiskõlblikkust.

## Õpieesmärgid

- Eristada rakenduse orkestreerimist MCP-tööriistade kasutamisest.
- Jälgida kasutaja päringut spetsialiseeritud teenusteni ja tagasi kasutajaliidesesse.
- Võrrelda orkestreerimisraamistikke, hoides tööriistade piiri samana.
- Teha kindlaks, kuhu kuuluvad juurutus, identiteet, mudeli järeldamine ja jälgitavus.

## Arhitektuur

![Reisirakenduse kasutajaliides, orkestraatorid ja eraldi majutatud MCP-tööriistaserverid](https://raw.githubusercontent.com/Azure-Samples/azure-ai-travel-agents/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/docs/ai-travel-agents-architecture-diagram.png)

Ülesvoolu rakenduse dokumentatsioonis kirjeldatakse kolme eraldiseisvat orkestreerimisvalikut:
**LangChain.js**, **LlamaIndex.TS**, ja **Microsoft Agent Framework**. Iga
orkestraator koordineerib agente ja MCP-kliente. MCP-serverid on loodud
iseseisvalt Pythonis, Node.js-is, Javas ja .NET-is.

Dokumenteeritud agentide ülesanded on järgmised:

| Komponent | Ülesanne |
|---|---|
| Kliendi päringu mõistmine | Reisieelistuste tuvastamine kasutaja päringust. |
| Sihtkoha soovitamine | Sihtkohtade soovitamine nende eelistuste põhjal. |
| Reisikava koostamine | Reisikava ja reisiplaani kokkupanek. |
| Echo Ping | Väikese MCP-serveri näite pakkumine ühenduvuse kontrollimiseks. |

Konteinerid toetavad juurutamist Azure Container Appsi. Ülesvoolu README
kirjeldab ka OpenTelemetry instrumenteerimist ja Aspire Dashboardi. Orkestraator,
mudeliteenuse pakkuja ja MCP-serverid on eraldi osad:
mudeli lõpp-punkti muutmine ei pea tööriista sisendskeemi muutma.

Ära eelda, et iga juurutus sisaldab Azure AI Searchi, et MCP
server haldab vestlust või et identiteedikontrollid on lubatud pelgalt
seetõttu, et rakendus töötab Azure'is. Nende omaduste tuvastamiseks vaata üle
valitud ülesvoolu variant ja juurutuse konfiguratsioon.

## Jälgi reisipäringut

Võta näiteks päring: „Planeeri kolmepäevane külastus Pariisi, kus käiksin muuseumides ja kasutaksin ühistransporti
.“

1. Kasutajaliides saadab päringu valitud rakenduse orkestraatorile.
2. Päringu mõistmise komponent tuvastab sihtkoha, kestuse ja
   eelistused. Host säilitab vajaliku vestluse oleku.
3. Orkestraator kasutab MCP-kliente, et kutsuda sobivaid sihtkoha- ja
   reisikava tööriistu. Iga server valideerib tööriista argumente eraldi.
4. Orkestraator ühendab tööriistade tulemused mudeli väljundiga ning saadab plaani
   kasutajaliidesesse.
5. Jälgitavus salvestab üksikud päringud, et tõrkeid saaks
   eristada puudulikust või toetamata soovitusest.

See on dokumenteeritud komponentide kontseptuaalne jälg, mitte salvestatud
käivituse tulemus. Reisisoovitused ei ole kinnitatud broneeringud. Kõik laiendused,
mis teevad broneeringuid või makseid, vajavad selgesõnalist heakskiitu ja serveripoolset autoriseerimist;
tööriista märkused on vihjed, mitte õiguste jõustamise vahend.

## Praktiline uurimine

Kasuta valitud versiooni jaoks ülesvoolu projekti
[seadistus- ja arhitektuurijuhiseid](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md)
selle asemel, et kopeerida vana juurutusskripti.

1. Leia lingitud README-st arhitektuuriskeem ja vali üks
   orkestraator. Tuvasta skeemil kasutajaliides, orkestraator ja tööriistaserverid.
2. Pane kirja Pariisi päringu teekond kasutajalt reisikava teenuseni
   ja tagasi. Võrdle seda [ülaltoodud kontseptuaalse jäljega](#follow-a-travel-request).
3. Valikuline: uuri valitud teostust, et jälgida tööriista skeemi ja
   teostust. Pane kirja selle sisendid, väljundid, andmeallikad ja tõrked.
4. Kui käivitad selle enda keskkonnas, kontrolli tegelikku protokolliversiooni.
   MCP 2026-07-28 puhul saada päring, mille `2026-07-28` versioon on
   `_meta` (näiteks `server/discover`, seejärel kontrolli `supportedVersions`),
   ja loetle ning käivita kirjutuskaitstud tööriist. Edukas `initialize` käepigistus tõendab
   ainult pärandühilduvust, mitte praeguse protokolli tuge.
5. Võrdle sama tööriistapiiri teises orkestreerimisvariandis. Erista
   raamistikupõhine olek protokollisõnumitest ja äriloogikast.

Ülesvoolu kohalik eelvaade kasutab Docker Model Runnerit ja suurt mudelit; see
ei kuulu selle mooduli võrguühenduseta Pythoni testikomplekti. Azure'i juurutus võib tekitada
tasulisi ressursse. Vaata enne käivitamist üle eeldused, kuluhinnangud, identiteedisätted
ja eemaldamisjuhised.

Kui lähtekoodi asukoht on muutunud, kasuta eespool lingitud fikseeritud versiooniga README-d, selle asemel et eeldada,
et uusim haru on samasugune. Kui kohalik mudel või konteiner ei käivitu,
kontrolli ülesvoolu eeldusi ja logisid; skeemi uurimiseks
pole juurutust vaja.

## Kontrolli oma arusaamist

Milline komponent koordineerib agente? Seda teeb orkestraator; MCP vahendab
kliendi ja serveri vahelisi tööriistapäringuid. Soovitus ei ole kinnitatud broneering.
Broneerimistööriista puhul nõua selgesõnalist heakskiitu ja jõusta autoriseerimine
serveris, mitte ainult viibas.

## Ülekantavad mustrid

Hoia orkestreerimine rakenduses, paku kitsaid tööriistaliideseid ja
valideeri andmeid serveripiiril. Kasuta kaitstud HTTP-tööriistade puhul iga päringu jaoks identiteeti ja autoriseerimist,
selle asemel et tugineda varasemale ühendusele või
seansi identifikaatorile. Eelista
[kehtivat MCP autoriseerimisvoogu](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
kaitstud kaugserverite jaoks; hangi stdio-mandaadid keskkonnast.

Need on sinu teostuse kujundussoovitused, mitte väited selle kohta, et
iga ülesvoolu variant neid juba rakendab.

## Viited

- [Azure AI Travel Agentsi lähtekood](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [MCP 2026-07-28 versioonimine](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/)
- [Kaasaegse kohaliku MCP dokumentatsiooni klient](./docs-mcp/solution/python/README.md)

## Mis järgmiseks

- Eelmine: [Dokumentatsiooniotsing](./docs-mcp/README.md)
- Valikuline järgmine juhtumiuuring: [Azure DevOpsi üksuste värskendamine YouTube'i põhjal](./UpdateADOItemsFromYT.md)
- Tagasi: [Juhtumiuuringute ülevaade](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->