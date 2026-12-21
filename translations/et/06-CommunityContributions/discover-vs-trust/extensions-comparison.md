# Oskuste, serverikaartide ja sündmuste võrdlus

> See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Oskused, serverikaardid ja sündmused on MCP ametlikud laiendused. Kõik kolm on
olekus **Beeta**: "Tegelik kasutamine on teretulnud. Muudatused, mis võivad ühilduvust rikkuda, dokumenteeritakse." Igaüks neist
on lihtne segi ajada millegagi, mis ta pole, ja ükski neist ei anna luba
midagi teha. Sellel lehel selgitatakse, mida igaüks standardiseerib, kuidas selle voog
toimib ja mida see ei tõesta.

Kujutle hotelli. Oskus on trükitud juhis, mille administraator sulle ulatab,
ning sellel on tempel, mis näitab, milline administraator selle andis. Serverikaart on silt
välisukse juures. Sündmus on administraatori kõne sinu tuppa, kui pakk saabub. Sa
loeksid juhise enne selle järgimist läbi, kontrolliksid silti administraatori järgi
ja otsustaksid ikkagi ise, kas minna pakile järele.

Laiendused on vaikimisi välja lülitatud. Server annab laiendusest teada väljal
`server/discover`, ning klient kasutab seda ainult pärast lubamist ja selle
reklaamimise nägemist. Selles laboris kasutatav Pythoni SDK, `mcp==2.3.0`, ei sisalda sisseehitatud
tuge ühelegi neist kolmest: selle lähtekoodi otsing ei leia `skills/list`,
`skills/get`, `events/list`, `events/poll`ega `server-card`. Seetõttu on selle lehe
ainus käivitatav osa serverikaardi valikuline osa, mille labor
teostab käsitsi.

## Lühidalt

| | Oskused | Serverikaardid | Sündmused |
| --- | --- | --- | --- |
| **Laiendus** | `io.modelcontextprotocol/skills` | MCP serverikaart, meediatüüp `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **Etapp** | Beeta, sihtkohta pole veel määratud | Beeta, sihtkohta pole veel määratud | Beeta, sihtkohta pole veel määratud |
| **Laienduste ülevaates märgiti beetaolek alates** | 2026-10-29 (spetsifikatsioon viidi samuti üle `specification/beta/` samal päeval) | 2026-10-29 | 2026-11-20 (spetsifikatsioon lisati beetaversioonina 2026-11-19) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), lõplik. Avati 2026-04-23, ühendati 2026-09-13. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), lõplik. Avati 2026-01-21, ühendati 2026-10-06. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), lõplik. Avati 2026-10-05, ühendati 2026-11-19. |
| **Mida see standardiseerib** | Agent Skillsi edastamine MCP kaudu: `skills/list`, `skills/get`, valikuline `resources/directory/read`ning oskuse kirje koos päiseandmete ja failide räside manifestiga. Faile loetakse funktsiooniga `resources/read`. | JSON-dokument, mis kirjeldab ühe serveri identiteeti ja ühenduse üksikasju enne ühenduse loomist; selle leiab AI-kataloogi kaudu aadressil `/.well-known/ai-catalog.json` | Ülesvoolu sündmuste tellimine argumentidega: `events/list`, seejärel päringute abil (`events/poll`), tõukega (`events/stream`)või veebikonksuga (`events/subscribe`) edastus jätkatava kursoriga |
| **Kes seda pakub** | Ühendatud MCP-server sinu MCP-ühenduse kaudu | Serveri käitaja HTTP-päritolul. Kataloog võib viidata teiste domeenide kaartidele. | Ühendatud MCP-server, mis vahendab ülesvoolu süsteemi, näiteks e-posti või intsidentide süsteemi |
| **Millal seda loetakse** | Pärast seda, kui `server/discover` on laiendusest teada andnud, kui host koostab oskuste loendi või mudel või kasutaja valib oskuse | Enne kaugserveriga HTTP kaudu ühenduse loomist, näiteks ühenduse konfigureerimiseks | Pärast seda, kui `server/discover` on laiendusest teada andnud, tellimuse loomisel ja iga sündmuse saabumisel |
| **Mida see ei tõesta** | Et oskus on ohutu või selle on kirjutanud inimene, kelleks teda pead. Räsid tõestavad, et fail vastab kirjele, mitte seda, et kumbki neist on usaldusväärne. Oskuse nimi ei näita autorlust ega kinnitust. | Mitte midagi autoriteetset. Kliendid EI TOHI käsitada kaardi sisu turbe- ega juurdepääsukontrolli otsuste puhul autoriteetsena. Laienduse tugi võib kasutajati erineda. Kaardil pole tööriistu loetletud. | Et koormusandmed on tõesed või ohutud. Koormusandmed on ebausaldusväärsed nagu tööriistade tulemused. Sündmuse saamine ei anna agendile kunagi tegevuseks luba. |
| **Pole sama mis** | Tarnijaoskused, näiteks [oskused Microsoft Foundry agentides (eelvaade)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), mille autoriks oled sina ja mida versioonid selles tootes. Kohaliku failisüsteemi oskused, mida hostid EI TOHI lasta MCP kaudu pakutaval oskusel jäljendada. Tööriist, mis käivitub serveris, mitte ei juhenda mudelit. | register `server.json`, kuhu avaldaja esitab oskuse MCP registrisse autentitud nimeruumi alt. `server/discover`, mis on reaalajas ja ühendusepõhine. Tööriistade kasutajapõhine kataloog, mida sul on lubatud kasutada. | `notifications/tools/list_changed` ja ülejäänud `list_changed` perekond, mis ütleb ainult, et loend on muutunud, ega sisalda argumente, koormusandmeid ega kursorit. `notifications/resources/updated`. Ülesanded, mis jälgivad toimingut, mille klient ise käivitas. |
| **Tugi `mcp==2.3.0`** | Puudub | Puudub. See labor hangib ja valideerib kaarte oma koodiga. | Puudub |
| **Selles laboris** | Võrreldakse siin, ei käivitata | Beeta [valikuline osa](README.md#elective-check-a-server-card-against-serverdiscover) | Võrreldakse siin, ei käivitata |

Registrikirje, serverikaardi, `server/discover`ja `tools/list`
kõrvuti võrdluseks vaata
[Neli võimalust serveri kohta teabe saamiseks](README.md#four-ways-to-learn-about-a-server).

## Päritoluga seotud oskuste avastamine

Oskuse identiteedi moodustavad kaks elementi: hosti määratud silt oskuse edastanud serverile
ja oskuse URI. Kaks serverit võivad mõlemad edastada
`skill://refunds/SKILL.md`, kuid tegu on kahe omavahel seostamata oskusega.

```mermaid
sequenceDiagram
    participant User
    participant Host
    participant Server as Server labeled docs-server
    Host->>Server: server/discover
    Server-->>Host: capabilities: resources + io.modelcontextprotocol/skills
    Host->>Server: skills/list
    Server-->>Host: entries: uri, frontmatter, resources[uri, digest, size]
    Host->>User: Show skill, its origin, and its content on request
    User-->>Host: Approve this skill (bound to every uri and digest)
    Host->>Server: resources/read skill://pdf-processing/SKILL.md
    Server-->>Host: SKILL.md bytes
    Host->>Host: Verify size, digest, and frontmatter, then tag with origin
    Note over Host,Server: Later, skills/list or skills/get shows a different resources set
    Host->>User: Prior approval is revoked. Ask again before loading.
```

1. Server deklareerib `resources` ja `io.modelcontextprotocol/skills` jaotises
   `server/discover`Kliendid kutsuvad `skills/list` ja `skills/get` ainult pärast seda, kui
   nad seda deklaratsiooni näevad.
2. `skills/list` tagastab iga oskuse päiseandmed ja kõigi
   selle failide täieliku manifesti koos SHA-256 räside ja suurustega. Kui hostil on ainult URI,
   `skills/get` tagastab selle ühe kirje. Tundmatu URI korral tagastatakse `-32602`.
3. Kui host loeb loetletud faili, PEAB ta kontrollima selle suurust ja räsi ning
   EI TOHI kasutada sisu, mis neile ei vasta. Samuti PEAB ta võrdlema
   `SKILL.md` päiseandmeid kirjega.
4. Hostid PEAVAD märkima oskuse sisu päritoluserveriga hetkel, mil see
   jõuab mudeli konteksti, ning PEAVAD tuvastama serverid hosti määratud sildi,
   mitte `serverInfo.name`.
5. Kui host salvestab kinnituse, PEAB ta siduma selle iga `uri` ja
   `digest` kirjes oleva elemendiga. Teistsugune komplekt tühistab kinnituse ning
   host PEAB enne laadimist või käivitamist uuesti küsima.

Avastamine ei tähenda luba. Hostid PEAVAD käsitama oskuse sisu ebausaldusväärse sisendina
ega TOHI anda sellele teiste konteksti osadega võrreldes suuremat autoriteeti. Hostipoolne koodi
käivitamine ja väli `allowed-tools` vajavad iga oskuse puhul selgesõnalist kinnitust. Spetsifikatsioon
lubab hostidel seada laadimisele endale kinnituse eeltingimuseks; selles laboris on tavaks
seda teha ja manifesti muutumisel uuesti luba küsida.

Oskuste [valikuline osa](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
kontrollib iga nummerdatud sammu salvestatud hetktõmmiste põhjal failis
`SkillsElectiveTests` asuvate hetktõmmiste põhjal
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
Selles laboris pole reaalajas `skills/list` serverit.

## Avaliku serverikaardi hankimine

```mermaid
sequenceDiagram
    participant Client
    participant Origin as Operator origin
    participant Server as MCP server
    Client->>Origin: GET /.well-known/ai-catalog.json
    Origin-->>Client: AI Catalog (application/ai-catalog+json)
    Client->>Client: Pick entries of type application/mcp-server-card+json
    Client->>Origin: GET card url, Accept: application/mcp-server-card+json
    Origin-->>Client: Server Card
    Client->>Client: Validate against the pinned card schema
    Client->>Server: Connect, then server/discover
    Server-->>Client: serverInfo, supportedVersions, capabilities
    Client->>Client: Compare. Where they disagree, prefer server/discover.
    Note over Client,Server: The card grants nothing. Tools still go through host approval.
```

1. Domeenipõhist avastamist tegevad kliendid PEAKSID proovima
   `/.well-known/ai-catalog.json`.
2. Serverikaardi kirjel on `identifier`, `type` väärtus
   `application/mcp-server-card+json`, ning täpselt üks järgmistest: `url` või `data`.
3. Klient PEAKS saatma `Accept: application/mcp-server-card+json` kaardi hankimisel
   Selle kaardi võib server majutada aadressil
   `<streamable-http-url>/server-card`.
4. Majutatud kaardid PEAVAD kasutama tootmiskeskkonnas HTTPS-i. HTTP on mõeldud ainult kohalikuks arenduseks,
   mistõttu jääb valikuline osa aadressile `127.0.0.1`.
5. Kliendid PEAKSID kontrollima kaardi väiteid aktiivse ühenduse põhjal ning
   lahknevuse korral eelistama käitusaja väärtusi. Kliendid EI TOHI käsitada kaardi
   sisu turbe- ega juurdepääsukontrolli otsuste puhul autoriteetsena.

Avastamine ei tähenda luba. Kaart on avalik kirjeldus, mis antakse ette. See
ei loetle tööriistu, pole kasutajapõhine ning laienduse toe üle
peetakse läbirääkimisi jaotises `server/discover`.

## Ülesvoolu sündmuste edastamine

See jada näitab sündmuste edastamist päringutega. Tõukemeetod ja veebikonks edastavad sama
sündmuse struktuuri.

```mermaid
sequenceDiagram
    participant Agent as Agent runtime
    participant Client
    participant Server
    Client->>Server: server/discover
    Server-->>Client: capabilities: io.modelcontextprotocol/events
    Client->>Server: events/list
    Server-->>Client: name, inputSchema, payloadSchema, delivery
    Client->>Server: events/poll {name, arguments, cursor: null}
    Server-->>Client: {events: [], cursor, nextPollMs}
    Client->>Server: events/poll {name, arguments, cursor}
    Server-->>Client: {events: [eventId, name, timestamp, data, cursor], cursor}
    Client->>Client: Persist cursor, deduplicate by eventId
    Client->>Agent: Hand over the payload as untrusted data
    Note over Agent,Server: Any follow-up tool call goes through normal authorization
    Client->>Server: After a restart, events/poll with the stored cursor
    Server-->>Client: If it can't resume there, {events: [], cursor: fresh, truncated: true}
```

1. Klient EI TOHI saata `events/*` päringuid serverile, mis pole
   laiendusest teada andnud.
2. `events/list` kirjeldab iga sündmuse tüüpi. Klient tellib nime
   ja argumentidega ning `null` kursor tähendab „alusta nüüd”.
3. Iga sündmus on `{eventId, name, timestamp, data, cursor}`. Klient
   salvestab kursori ja jätkab sellelt.
4. `truncated: true` tähendab, et mõned sündmused võisid vahele jääda. Kliendid PEAKSID käsitama
   seda lüngana ja salvestama värske kursori.
5. Koormusandmetesse TULEB suhtuda sama ettevaatlikult nagu tööriistade tulemustesse ning
   kliendid PEAKSID need enne mudelini jõudmist puhastama või liivakastis käitlema.

Avastamine ei tähenda luba. Sündmuse saamine ei anna agendile õigust
tegutseda. Selle järel tehtavad tööriistakutsed läbivad tavalise MCP autoriseerimise ning
sellise hosti puhul nagu see labor ka sama tööriistakasutuse kinnitamise etapi.

> [!NOTE]
> Need kolm voogu on beetaversioonis ja valikulised. Labori läbimiseks pole neid vaja.
> Kontrolli [laienduste ülevaatest](https://modelcontextprotocol.io/extensions/overview)
> enne nende kasutuselevõttu, milline on nende praegune etapp.

## Allikate päritolu

Etapid ja etappide kuupäevad:

- [Laienduste ülevaade](https://modelcontextprotocol.io/extensions/overview),
  iga etapisildi ja beetakirjelduse allikas. Selle ajaloos
  `modelcontextprotocol/modelcontextprotocol` on sildid kuupäevastatud järgmiselt:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, oskused ja serveri
  kaardid) ning `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, sündmused).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  „Oskuste spetsifikatsiooni viimine spetsifikatsiooni/beetaversiooni/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  „Sündmuste laienduse spetsifikatsiooni lisamine beetaversioonina”, 2026-11-19.
- SEP-i tõmbetaotluste kuupäevad pärinevad GitHubist:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  ja [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

Voogude ja reeglite allikad:

- Oskused:
  [ülevaade](https://modelcontextprotocol.io/extensions/skills/overview) ja
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (võimaluste üle läbirääkimine L35–67, oskuste URI-d L196–205, tervikluse kontroll L476–512,
  turbealased kaalutlused L921–958).
- Serverikaardid:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) ja
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (tuntud URI L20–31, kataloogikirjed L33–43, kliendi voog L102–126,
  kooskõla L146–179, majutuskoht L181–200, transporditurve
  L287–290).
- Sündmused:
  [ülevaade](https://modelcontextprotocol.io/extensions/events/overview) ja
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (sissejuhatus L11–17, varuvariant L78, päringukursor L281, lüngad L689,
  eba usaldusväärsed koormusandmed L823–831, autoriseerimine L837–843).
- Tarnijaoskused:
  [Oskuste kasutamine Microsoft Foundry agentidega (eelvaade)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  Kas see funktsioon suudab kasutada MCP kaudu pakutavaid oskusi, pole KINNITATUD.
- SDK tugi: installitud `mcp==2.3.0` paketist meetodinimede
  ja ülaltoodud laienduste identifikaatorite otsing ei leidnud vasteid.

Tagasi [labori juurde](README.md) või [kogukonna kaastööde juurde](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->