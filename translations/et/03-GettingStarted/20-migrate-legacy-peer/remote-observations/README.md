# Jälgi hostitud lõpp-punkti selle versiooni eeldamata

See õppetund lähtub [MCP spetsifikatsioonist 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kohalik migratsioonilabor tõendab kursuse juulikuu käitumist. Hostitud teenus on
eraldi vaatlus, mitte garantii. Need kuupäevastatud salvestised näitavad avalikku
[Microsoft Learn MCP lõpp-punkti](https://github.com/MicrosoftDocs/mcp) vastamas
SDK-kliendile. Ühtegi tööriista ei kutsutud, mandaate ei esitatud ega kasutatud tasulist
ressurssi.

## Vaadeldud 5. detsembril 2026

Klient: Python 3.13.14, `mcp==2.3.0`, Windows. Lõpp-punkt:
`https://learn.microsoft.com/api/mcp`.

| UTC algus | Režiim ja tõendid | Tulemus | Mida see tõendab |
| --- | --- | --- | --- |
| 01:47:55.487194 | [Kaasaegne kohustuslik](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-modern-required.json), üks `server/discover` päring juuli `_meta` | HTTP 200, mis sisaldab JSON-RPC-d `-32601`: `Method 'server/discover' is not available.` Klient väljub koodiga 1 ega saada `initialize`. | See päring ei tõenda juuli toe olemasolu. HTTP edu üksi ei tähenda RPC edu. Viga üksi ei tuvasta vanemat versiooni. |
| 01:47:56.823829 | [Selgesõnaline pärandrežiim](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-explicit-legacy.json), eraldi ühendus `initialize`, `notifications/initialized`ja `tools/list` | Käepigistus palus versiooni 2025-11-25 ja server valis versiooni **2025-06-18**. Ainsal kataloogilehel olid loetletud `microsoft_docs_search`, `microsoft_code_sample_search`ja `microsoft_docs_fetch`, ilma järgmise kursorita. | Salvestatud ühendus kasutas versiooni 2025-06-18. Tööriistade loetlemine ei tõenda nende käivitamist, juulikuu käitumist, tellimuste edastamist ega laienduste tuge. |

Kaasaegse versiooni tõrge on selle kuupäevastatud vaatluse korral eeldatav mittetoetatud juhtum,
mitte luba vaikselt vanemale versioonile üle minna. Allolev teine käsk on eraldi
selgesõnaline ühilduvusvalik. HTTP 401 või 403 on autoriseerimistõrge,
mitte tõend vanema protokolli kohta; vaatleja tõstab vea, selle asemel et salvestada
edukas pärandprotokolli vaatlus.

Need on dekodeeritud JSON-RPC raamid ja HTTP olekuvaatlused, mitte paketi
hõive. `event` Kirjed on salvestaja märkmed. Pärand-SDK proovis samuti oma
transpordi korrashoiutoiminguid; kahel HTTP 405 olekukirjel pole RPC-meetodit ja
need ei tuvasta protokolli versiooni. Kumbki jälg ei salvesta HTTP mandaate,
küpsiseid ega seansitunnuseid.
Salvestisel olevad serveri juhised ja tööriistade kirjeldused on ebausaldusväärsed andmed,
mitte lugejale mõeldud juhised ega luba tööriistu kutsuda.

## Korda sihilikult

Tavaline labor ja CI jäävad võrguühenduseta. Pärast
[Pythoni seadistamist](../solution/python/README.md#prerequisites-and-setup), käivita
`03-GettingStarted/20-migrate-legacy-peer/solution/python`:

```powershell
python observe_learn.py --live --output learn-modern-required.json
```

Ülaltoodud vaatluse korral eelda väljumiskoodi **1**, `Wire evidence: unproven`,
ja avastamisviga. Ära proovi automaatselt pärandrežiimis uuesti. Tahtlikult eraldi pärandvaatluse tegemiseks:
iseseisev pärandvaatlus sihilikult:

```powershell
python observe_learn.py --live --legacy-server --output learn-explicit-legacy.json
```

Eelda väljumiskoodi **0** ja
`Wire evidence: legacy (initialize negotiated 2025-06-18)` salvestatud
teenuseversiooni korral. Tulevased vastused võivad erineda. Mõlema käsu kogukestus on piiratud 45 sekundiga ning need salvestavad UTC ajatemplid, kliendiversioonid ja raamid. Vaatlejal
on fikseeritud avalik lõpp-punkt, mandaatide valik puudub ning
ega `tools/call` teed.
Ilma `--live`-ta nurjub see enne ühenduse loomist või vaatluse salvestamist.

Uuesti kontrollides säilita uus kuupäevastatud fail; ära kirjuta ajaloolisi salvestisi testi läbimiseks üle
Klassifitseeri muutunud tulemus juhtmetasandi tõendite põhjal.

## Kontrolli võrguühenduseta

```powershell
python -W error -m unittest -v test_migration
```

`RemoteObservationTests` kasutab loopback-partnereid keeldumise, selgesõnalise pärandrežiimi loetlemise,
autoriseerimistõrgete ja aktiivse lubamise kontrollimiseks. Samuti loeb see sisse lisatud
salvestised ja tõendab, et **kumbki** ei vasta `require_modern`nõuetele. Need kontrollid käivitatakse
näidise CI-s ilma Microsoft Learnile päringut tegemata. Need kaitsevad kuupäevastatud tõendite
tõlgendamist, mitte reaalajas teenuse jätkuvat kättesaadavust.

## Piirangud

- Foundry Toolboxi kaks hostitud näidet jäävad **KINNITAMATA**: projekti
  lõpp-punkti ega päris mandaati ei kasutatud. Vt [õppetundi 3.16](../../16-foundry-toolbox/README.md)
  ja [Foundry edasijõudnute õppetundi](../../../05-AdvancedTopics/mcp-foundry-toolbox/README.md).
- See on Pythoni klient, mis suhtleb ühe avaliku kaugserveriga, mitte Inspector,
  VS Code, brauser, autentitud rentnik ega hostidevaheline sertifitseerimine.
- Reklaam `listChanged` ei tõenda teavituse edastamist.
  Ülesandeid, rakendusi, autoriseerimist ega tööriistade käivitamist kaugühenduse kaudu ei katsetatud.
- See [3. detsembri vaatlus](../../../09-CaseStudy/docs-mcp/solution/python/README.md#microsoft-learn-explicit-legacy-interoperability)
  säilitatakse ajaloo osana; need salvestised lisavad korratavaid tõendeid, kuid ei
  muuda kursuse juulikuist sihti.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->