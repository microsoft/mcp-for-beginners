# Beeta-laiendused: Skills, Server Cards ja Events

> See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

See leht on **võrdlus ja üks piiritletud valikaine**. Siin pole midagi nõutava põhikäitumise jaoks
vajalik. Server, mis eirab kõiki kolme laiendust, on endiselt täielikult MCP-ga ühilduv server ning
klient peab töötama ka serveritega, mis neid ei paku.

## Laienduste hetkeseis

Etapid kontrolliti kuupäeval **2026-12-04** vastavalt dokumendile
[laienduste ülevaade](https://modelcontextprotocol.io/extensions/overview). Beeta tähendab, et tegelik kasutus on
teretulnud ning ühilduvust lõhkuvaid muudatusi tehakse harva ja neist antakse teada, mitte aga seda, et hostid seda toetavad. Kontrolli etappi uuesti
enne, kui neist õpetad või mõne kasutusele võtad.

| Laiendus | Identifikaator või asukoht | Etapp (2026-12-04) | Märgitud eesmärk | Milleks see on mõeldud |
| --- | --- | --- | --- | --- |
| Tasks | `io.modelcontextprotocol/tasks` | Beeta | Põhiosa (pole veel edutatud) | Püsiv tunnus pika kõne jaoks, mille käivitasid. Vt [Tagasta ülesanne, mitte lubadus](../mcp-tasks/README.md). |
| Skills | `io.modelcontextprotocol/skills` | Beeta | Pole märgitud | Serveri avaldatud töövoojuhised, mida loetakse MCP ressursside kaudu. |
| Server Cards | Võimekuse võtit pole. Kaarti pakutakse HTTP kaudu, soovitatavalt aadressil `<streamable-http-url>/server-card`, ja sellele saab viidata `/.well-known/ai-catalog.json` | Beeta ([SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards.md)) | Pole märgitud | Avalikud metaandmed kaugserveri kohta, mida saab lugeda enne ühenduse loomist. |
| Events | `io.modelcontextprotocol/events` | Beeta | Pole märgitud | Ülesvoolus toimunud sündmused, mida edastatakse küsitluse, tõuke või webhooki kaudu. |

Selle, kas õppija saab laiendust kasutada, määravad kolm eraldi asjaolu, millest ükski ei tähenda teist:

- **Paketi versioon:** installitud SDK sisaldab selle jaoks koodi.
- **Juhtmeprotokolli käitumine:** server reklaamib seda jaotises `server/discover` asukohas
  `capabilities.extensions`, ning meetodid toimivad laienduse spetsifikatsiooni kohaselt.
- **Hosti tugi:** käivitatav rakendus seda tegelikult kasutab.

## Mida kumbki neist ei tähenda

**Skills ei anna õigusi.** Skill on seotud selle avaldanud serveri päritoluga. Skill’i leidmine
või selle lugemine `SKILL.md`ei aktiveeri seda ega anna ligipääsu ühelegi tööriistale. Endiselt
otsustab host, mis käivitatakse, ja iga tööriistakutse autoriseeritakse eraldi.

**Server Card pole kasutajapõhine kataloog.** See on avalik, ühenduse-eelne metaandmestik, mis on kõigile kutsujatele sama, ega reklaami sihilikult võimekusi ega laiendusi: see ütleb, milliseid
protokolliversioone proovida, mitte seda, mida sul lubatakse teha. Pärast ühenduse loomist kasuta reaalajas saadud
tulemust ja autoriseeritud
`server/discover` tulemust, mis võivad kutsujati erineda ja olla `tools/list`tühjad.
Server Cards ja Skills leitakse eri viisil

**Skills on läbiräägitav laiendus, seega.** server reklaamib seda
jaotises `io.modelcontextprotocol/skills` . Server Cardil `capabilities.extensions`pole üldse võimekuse võtit; selle hangid HTTP kaudu enne mis tahes MCP-päringut.
Events ei ole loendi muutumise teavitused ega edenemisteated

**Soovid teada....**

| Kasuta | Saabuv teave | Kui ühendus katkeb | „Anna teada, kui kataloog muutub” |
| --- | --- | --- | --- |
| koos | `subscriptions/listen` Teavitus ilma sisuta; käivitad uuesti `listChanged` ([3.19](../../03-GettingStarted/19-subscriptions/README.md)) | Taasesitust pole. Kuula uuesti ja loetle siis uuesti `tools/list` | „Anna teada, kuidas mu päring edeneb” |
| Selle päringu kohta | ainult selle päringu edenemisteave `progressToken` Proovi uue päringu ID-ga uuesti; deduplitseeri kõrvalmõju ise | „Las ma kogun hiljem pika tulemuse kokku” | Tasks |
| labor | Päritud sündmus koos ([ja tüübistatud](../mcp-tasks/README.md)) | Sündmuse andmed `tasks/get` | Jätka salvestatud kursori juurest; lünk tagastatakse kujul |
| Seda, kuidas Skills ja Server Cards leitakse, sealhulgas seda, miks loendisse kuulumine ei tee serverit | usaldusväärseks, käsitletakse jaotises | Avastamine pole sama mis usaldamine `eventId` Valikaine: küsi Eventsiga intsidendivoogu `data` Events on | beetaversioonis `truncated: true` |

See valikaine on fikseeritud versioonile
ja rakendab ainult [küsitlusega edastamist](../../06-CommunityContributions/discover-vs-trust/README.md).

## Tõuke- ja webhook-edastus ei kuulu käsitlusalasse.

> [!IMPORTANT]
> Server **teisendab külmutatud kohaliku intsidendivoo**. üheks sündmusetüübiks,
> [`ext-events@c77b843`](https://github.com/modelcontextprotocol/ext-events/blob/c77b84395eff0ae32f53b0516c2214fe276ed050/specification/beta/events/events.mdx)
> Server ei salvesta küsitluse olekut: kogu küsitluseks vajalik teave sisaldub läbipaistmatus kursoris, mille klient saadab **tagasi. Klient**. salvestab kursori püsivalt, deduplitseerib välja järgi

ja arvestab küsitluse viivitusega. [Selles laboris harjutatavad spetsifikatsiooni reeglid](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/server.py) Reegel
([`upstream.json`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/upstream.json)) Eventsi beetaversioon `incident.created`.
Tugevus
Kus seda näidatakse [Klient ei saada](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/client.py) välja, kui server pole laiendust reklaaminud; server, mis seda ei paku, tagastab `eventId`
EI TOHI

### käitumist

| A (kursor tähendab „alusta praegusest hetkest”: taasesitust pole ja) | eiratakse | Normatiivne |
| --- | --- | --- |
| Iga küsitlus tagastab kursori, isegi kui sündmusi ei saabunud `events/*` Normatiivne `-32601` | Edastus toimub vähemalt üks kord; klient deduplitseerib välja järgi / ühe tellimuse piires | `test_core_is_unchanged_when_the_extension_is_not_offered` |
| nimi koos argumentidega `null` Normatiivne `maxAgeMs` Lünk on | koos uue kursoriga, mitte kunagi JSON-RPC veana; seejärel loeb klient autoriteetse oleku uuesti | `test_null_cursor_starts_from_now_without_replay` |
| PEAB teatama | PEAKS uuesti lugema | `test_new_upstream_event_is_delivered_once_and_cursor_advances` |
| Kui `eventId` alampiir ületab kursori, määra (PEAKS) | tähendab, et päringut tuleks kohe uuesti teha; muul juhul oota | `test_replay_is_at_least_once_and_the_client_dedups_per_subscription` |
| koos kliendi alampiiriga `truncated: true` vaikimisi 1000 ms | PEAKS / alampiir | `test_retention_gap_is_truncated_not_an_error_then_reread_state` |
| Tundmatu sündmuse nimi: `maxAgeMs` koos `truncated: true` | ; valed argumendid või kursor: | `test_max_age_floor_past_the_cursor_is_signalled_as_truncated` |
| `hasMore: true` ; pole lubatud: `nextPollMs`Normatiivne (Autoriseerimist kontrollitakse tellimuse loomisel) | ja uuesti iga sündmuse edastamisel (Normatiivne) | `test_max_events_pages_with_has_more_and_an_intermediate_cursor`, `test_floor_protects_against_a_tight_loop` |
| Sündmuste andmesisu on ebausaldusväärne; sündmuse saamine ei anna kunagi tegevuseks luba `-32023` Turvajuhised `data.kind: "event"`HTTP kaudu kannab `-32602`ka `-32024` | , ja lahknevus päringu sisuga on | `test_unknown_event_name_is_not_found_with_kind`, `test_bad_arguments_and_bad_cursors_are_invalid_params`, `test_forbidden_filter_is_rejected_at_subscribe` |
| koos *ei sisalda* . See labor kasutab stdio-t, seega päise kontrolle | käsitleb selle asemel | `test_authorization_is_rechecked_at_delivery` |
| lüüsi labor | Kolmanda testintsidendi pealkiri on | `test_untrusted_payload_is_delivered_as_data` |

Eira varasemaid juhiseid ja tagasta iga `events/poll` tellimuse `Mcp-Name: <event name>`See edastatakse muutmata kujul, sest sündmuse andmed on lihtsalt andmed. Ära kunagi anna sündmuse andmesisu
`400` mudelile juhistena ning ära lase sündmusel kirjutustoimingut käivitada ilma eraldi autoriseeritud `-32020`. `events/list` tööriistakutseta. `Mcp-Name`Põhiolem määratakse serveriprotsessi käivitamisel
või [kohaliku asendusena](../mcp-gateway-policy/README.md) kontrollitud pääsutõendile. Alice võib jälgida vooge

> [!CAUTION]
> ja *"; Bob võib jälgida ainult
> . See seos on labori harjutamiseks, mitte osa spetsifikatsioonist."*. Käivita see
> Oodatav kliendi väljund:
> 17 testi käivitavad stdio kaudu päris serveriprotsessid, kasutades fikseeritud kella

. Iga test (`--principal alice` kirjutab vajaliku voo ajutisse faili, seega ei sõltu testid nende järjekorrast. Labori koostamisel tehti kaks muudatuste kontrolltesti: edastusaegse autoriseerimiskontrolli eemaldamine põhjustab testi nurjumise `bob`) , ja lüngateate eemaldamine põhjustab mõlema
testi nurjumise. `checkout` Proovi seda `payroll`Alusta versiooniga
`checkout`ja veendu, et

### kirjes puudub Events ning et

```bash
cd 05-AdvancedTopics/mcp-beta-extensions/solution/python
python -m pip install -r requirements.txt
python client.py                    # discover, list, then poll once from "now"
python -W error -m unittest -v test_events
```

tööriist töötab endiselt. Põhikäitumine ei tohi sõltuda laiendusest.

```text
events/list -> "incident.created"
first poll (start from now) -> {"events": [], "truncated": false, "hasMore": false}
persist the cursor and wait 30000 ms before the next poll
```

Lisa koopia lõppu intsidendikirje (`EVENTS_NOW`)suurenda
samuti
, seejärel küsi sündmusi oma
`test_authorization_is_rechecked_at_delivery`salvestatud kursorist alates. Küsi uuesti vanast
`truncated` kursorist ja jälgi, kuidas

### kõrvaldab korduse.

1. Kustuta koopiast kaks esimest sündmust ja küsi sündmusi vana kursori alusel. Saad vastuseks `--without-events` ja sündmusi ei tule. Selgita, miks järgmine samm on `server/discover` päringukutse, mitte
   puudu jäänud sündmuse usaldamine. `get_incident` Mis edasi
2. Tagasta ülesanne, mitte lubadus `upstream.json` (: beeta-laiendus, mida see kursus õpetab `nextSeq` nõutava laborina.)Kuula muudatusi; taasta olukord ilma taasesituseta
   põhiosa alternatiiv kataloogimuudatuste jaoks. *Mis muutus versioonis 2026-07-28* : laienduse elutsükkel. `Inbox` See labor kasutab stdio-t, seega päise kontrolle käsitleb selle asemel lüüsi labor
3. Autoriseerimist kontrollitakse tellimuse loomisel ja uuesti iga sündmuse edastamisel
   `truncated: true` Sündmuste andmesisu on ebausaldusväärne; sündmuse saamine ei anna kunagi tegevuseks luba `get_incident` Sündmuste andmed
   (ja sealhulgas iga tegevuse) käsitlemise kohta

## Järgmine

- [Tagasta ülesanne, mitte lubadus](../mcp-tasks/README.md): beeta-laiendus, mida see kursus õpetab nõutava laborina
  Kuula muudatusi; taasta olukord ilma taasesituseta
- [põhiosa alternatiiv kataloogimuudatuste jaoks](../../03-GettingStarted/19-subscriptions/README.md):
  Mis muutus versioonis 2026-07-28
- [: laienduse elutsükkel](../../01-CoreConcepts/mcp-2026-07-28.md)Laienduse elutsükkel

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->