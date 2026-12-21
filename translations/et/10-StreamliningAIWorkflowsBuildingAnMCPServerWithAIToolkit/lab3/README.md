# Praktikum 3: ilmaserveri loomine ja silumine

Avalda MCP SDK 2.3.0 abil tüübitud ilmatööriist, ressurss ja viip, **2.3.0**,
seejärel uuri nende käitumist stdio ja Streamable HTTP kaudu.
See õppetund põhineb [MCP spetsifikatsioonil 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Tase:** Kesktase. **Aeg:** 45–90 minutit, arvestamata seadistamist, allalaadimisi
ja pilveressursside ettevalmistamist.

## Õpieesmärgid

- Määratleda sisendipiirangud ja tööriista struktureeritud väljundid.
- Eristada tööriista täitmisvigu JSON-RPC protokollivigadest.
- Teha lisaks tööriistale kättesaadavaks ressurss ja viip.
- Siluda kehtivat protokolli kasutavat serverit ilma vananenud käepigistuseta.
- Ühendada ühilduv töölaua hostrakendus, eeldamata genereeritud Toolkit-faile.

## Eeltingimused

Läbi [praktikum 2](../lab2/README.md). Kasuta CPython versiooni **3.13.17**, valikulist
debugpy versiooni **1.8.22**, ja valikulist Inspector versiooni **2.18.0** koos Node.js versiooniga **26.14.0 LTS**.
Kõik paigaldus-/käivituskäsud on esitatud [ilmanäite README-failis](code/weather_mcp/README.md).

## Serveri uurimine

MCP **tööriist** teeb toimingu, **ressurss** annab andmeid, mis on tähistatud
URI-ga, ja **viip** on korduskasutatav sõnumimall. Skeem kirjeldab
välju ja piiranguid, mida klient saab enne tööriista väljakutsumist uurida.

Ava [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/src/server.py).
`MCPServer` on SDK 2.x-i kõrgtaseme serveriklass; see asendab versiooni 1.x
`FastMCP` nimetust. Funktsioon `get_weather` võtab vastu piiratud pikkusega mittetühja
asukoha ja tagastab Pydantic `Weather` mudeli. SDK genereerib nii sisend-
kui ka väljundskeemid ja loob `structuredContent`.

Tööriist tagastab juhusliku ilmaprognoosi asemel deterministlikud õppeandmed.
Selle `source` väli ütleb, et tulemus ei ole reaalaja ilm. Tühjad või ainult tühimärkidest koosnevad
asukohad põhjustavad vea; viga ei tagastata eduka stringina.

Ressurss `weather://guide` kirjeldab seda piirangut. Viip `weather_report`
palub mudelil selle avaldada. Loetle Inspectoriga kõik kolme tüüpi võimalused
ja kutsu need välja; ära aja viibamalli segi juhisega käivitada
tööriist automaatselt.

## Käivitamine ja ühendamine

Järgi [näite seadistamise juhiseid](code/weather_mcp/README.md#install-and-run).
Sisenemispunkt toetab `stdio`, `http`ja aliast `streamable-http` .
HTTP kuulab aadressil `http://127.0.0.1:3001/mcp`ning kontrollib selgesõnaliselt päiseid Host/Origin,
kasutab JSON-vastuseid ja olekuta päringuid.

Lisa see lõpp-punkt kehtivat protokolli kasutavas Toolkit Agent Builderis kohandatud
Streamable HTTP MCP serverina ja vali saadaolev mudelijuurutus. Küsi:
`What does the Seattle weather fixture say, and is it a live forecast?`
Kontrolli, et vastuses oleks öeldud, et andmed on sünteetilised.

Kui sul pole heakskiidetud juurutust, jäta Agent Builder vahele ja kasuta
Inspectorit või allolevaid automaatteste. Näide ei sisalda
Agent Builderi automaatset käivitusprofiili.

## Silumine ja kontrollimine

Kasuta [Inspectori lähtekoodi seadistamise ja CLI käske](../inspector/README.md).
Leia server, loetle tööriistad/ressursid/viibad, kutsu välja `get_weather`, loe
`weather://guide`ja hangi `weather_report` koos asukoha argumendiga.
Uuri tööriista struktureeritud sisu ja saadaolevaid vahemäluvihjeid. Inspectori
CLI võib ülekandeümbrisest välja jätta välja `resultType: "complete"`.
Seattle'i puhul on oodatud `temperature_c` 21, `condition` `Sunny`ja `source`
, mis tähistab tulemust õppeotstarbelise näidisandmestikuna. Samad väärtused ei ole
ühegi linna ilmaprognoos.

Näite [silumisjuhised](code/weather_mcp/README.md#debug-and-test)
käivitavad debugpy ainult loopback-liidesel. Määra katkestuspunkt kohas `get_weather`, ühenda
VS Code ja kutsu see oma kliendist välja. Silumisprotsessi käivitumine ei
tõesta, et visuaalne hostrakendus ühendus.

Käivita mooduli juurkataloogi valideerimiskeskkonnas:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Need on SDK tegelikud marsruudid, mitte ainult Pythoni funktsiooni kutsed. Testid hõlmavad
kehtivaid metaandmeid ja marsruutimise päiseid, ressursse/viipu, vigaseid sisendeid,
puuduva ressursi viga `-32602`ja sõltumatuid HTTP-päringuid ilma
lähtestamise või seansi ID-ta.

## Kontrollimine ja tõrkeotsing

Miks teha kättesaadavaks nii tööriist kui ka ressurss? Tööriist tagastab
asukoha struktureeritud vaatluse; ressurss selgitab, kuidas seda tõlgendada.
Viip on mall ega kutsu ise tööriista välja. Tühi asukoht on
viga, mitte prognoos.

Kui HTTP-port on hõivatud või Inspector ei saa ühendust, peata teine kuulaja
ning kontrolli URL-i ja transpordiviisi, järgides
[näite tõrkeotsingu juhiseid](code/weather_mcp/README.md#troubleshooting).

Uurisid kõiki kolme tüüpi võimalusi ja nende piiranguid. Naase
[eelmise õppetunni, praktikumi 2 juurde](../lab2/README.md)või jätka teemaga
[Praktikum 4: arendustöövoo automatiseerimine](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->