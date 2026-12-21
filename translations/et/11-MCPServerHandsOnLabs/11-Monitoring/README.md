# Seire ja vaadeldavus

See õppetund on suunatud [MCP spetsifikatsioonile 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kasuta CPythoni **3.13.17**, **mcp 2.3.0**, ja valikulist Inspectorit **2.18.0**.
Alusta telemeetriast, mida juba väljastavad
[server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) ja [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Arvesta 45–90 minutiga, välja arvatud seadistamine ja ressursside ettevalmistamine. Läbi
[testimine](../08-Testing/README.md); valikuline pilveharjutus vajab ka
kinnitatud Azure Monitori ressurssi ja eraldi seadistatud eksportijat.

## Õpieesmärgid

- Rakenduse Insightsi integratsiooni kavandamine.
- Struktureeritud ja privaatsust arvestavate logide kujundamine.
- Oluliste jõudlusmõõdikute kogumine.
- Kasulike hoiatuste seadistamine.
- Töö juhtimiseks vajalike armatuurlaudade koostamine.
- Intsidentide tõrkeotsingu juhendite koostamine.

## Jälgi teostatud kohalikku töövoogu

Tööriista toimingu ümbris mõõdab kulunud aega monotoonse kellaga ja
logib standardveavoogu püsiva tööriistanime ning kestuse. Oodatud tõrgete korral logitakse tõrke
tüüp; andmebaasi/pakkujaadapterid eemaldavad tööriistale kuvatavast veast privaatsed vastuse üksikasjad. Protsess ei väljasta kunagi diagnostikat MCP standardväljundi
kanalisse.
kanalisse.

`tool_finished` tähendab, et toiming lõppes, **mitte** seda, et see õnnestus. Seosta
see `tool_failed` tööriista tulemusega; ära kasuta lõpetatud sündmuste arvu
edumõõdikuna. Tootmiskeskkonna eksportija peaks salvestama selgesõnalise piiratud hulga väärtustega
tulemuse sildi ja päringu korrelatsiooni ühes sündmuses/jäljes.

Aruandetööriist kirjutab sama operaatorilogija kaudu standardveavoogu ka puhastatud ridade arvu (`sales_summary row_count=N`)
. See ei saada protokolli logiteavitusi, sest MCP logimisvõimalus on versioonis 2026-07-28 aegunud.
Aruandetööriist kirjutab sama operaatorilogija kaudu standardveavoogu ka puhastatud ridade arvu. See ei saada protokolli logiteavitusi, sest MCP logimisvõimalus on versioonis 2026-07-28 aegunud.
Päring, mis annab ette võtme `io.modelcontextprotocol/logLevel` metadata
ei saa endiselt midagi ning see ei muuda operaatorilogimist ega loo püsivat logimisolekut.
ei muuda operaatorilogimist ega loo püsivat logimisolekut.

Käivita juhtmetaseme test, et seda käitumist jälgida. See salvestab serveri standardveavoo
ja kontrollib, et standardväljund sisaldab ainult JSON-RPC-d:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_stdio.py
```

Need on operatiivsignaalid, mitte auditeerimiskõlblik püsiv sündmustehoidla ega
sõltumatu tõend autoriseerimise kohta. Ära lisa telemeetriale kunagi SQL-i väärtusi, toorpäringuid,
vektoreid, tokeneid, DSN-e, kliendiandmeid ega tundlikke tööriistatulemusi.

## Lisa Application Insights selgesõnalise harjutusena

An **eksportija** saadab rakenduse telemeetria jälgitavusteenusesse.
Application Insights on Azure'i teenus, mida selles valikulises harjutuses kasutatakse.
A **histogramm** rühmitab mõõtmised vahemikesse, aidates nende jaotust näidata.

Kinnitatud Azure'i keskkonnas järgi kehtivaid juhiseid:
[Azure Monitori OpenTelemetry juhised Pythoni jaoks](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).
Vali ja kinnita eraldi üle vaadatud sõltuvusmuudatuses ühilduv Azure Monitori distributsioon
ning seadista see üks kord protsessi käivitamisel. See kohalik rakendus
ei paigalda pilveeksportijat ega teeskle, et telemeetria on edastatud.

1. Tuvasta kinnitatud Application Insightsi ressursi säilitamis- ja/juurdepääsu
   poliitika. Anna eksportija seadistus kaitstud protsessiseadete kaudu.
1. Instrumenteeri tööriista sisenemine/ja väljumine, ühenduse hankimine, SQL-i käivitamine ning pakkuja
   kutsed vanem- ja/alamjälgedega. Ära salvesta andmebaasi lauseid ega tundlikke väärtusi sisaldavaid päringu
   kehi.
1. Seo kohalikud tulemuse/ja kestuse sündmused loendurite ja histogrammidega, kasutades piiratud hulka
   tööriista/oleku silte. Hoia hoidla-,/kliendi- ja/toote-ID-d mõõdikute siltidest väljas.
1. Kontrolli konteksti edasikandumist samaaegsete päringute ja tühistamiste korral; kasutaja
   ega rentniku kontekst ei tohi jääda korduskasutatava ühenduse/ülesande külge.
1. Loo sünteetiline õnnestumine, keelatud hoidla, ajalõpp ja pakkuja tõrge.
   Kinnita vastuvõtt, tundlike andmete eemaldamine, valimivõtt ja puhvri/sulgemiskäitumine.

Selle harjutuse jaoks tuleb paigaldada ja seadistada eksportija ning kinnitada,
et Application Insights võtab sündmused vastu. Kasuta paigaldatud
SDK/eksportija ajakohaseid API-sid, mitte ära kopeeri oletuslikku instrumentatsiooni.

## Vali mõõdikud, mis aitavad operatiivsetele küsimustele vastata

| Küsimus | Signaal | Kontroll enne hoiatuse seadmist |
| --- | --- | --- |
| Kas kasutajad saavad aruandeid? | Tööriistakutsed/tulemuse ja veamäära järgi | Päringute miinimumarv ja puuduva telemeetria kontroll |
| Kas andmebaas on üle koormatud? | Ühenduse ooteaeg ja käsu kestus | Replikate arv, ühenduse maksimumarv ja andmebaasi ühenduste piirang |
| Kas otsing muutub aeglasemaks? | Pakkuja latentsus/429-vead ja päringu kestus | Kvoot, vektorkorpuse suurus ja indeksi plaan |
| Kas piiri proovile pannakse? | Keelatud hoidla/tokeni/päritolusündmused | Korrelatsioon ja valepositiivsed tulemused ilma saladusi avaldamata |
| Kas väljalase põhjustas taandarengu? | Latentsuse/ja vigade võrdlus versiooni järgi | Sarnane päringute koosseis, ajavahemik ja valimi suurus |

Armatuurlaud peaks näitama päringumahtu, vigu, latentsuse protsentiile, andmebaasi
ooteaega, pakkuja piiranguid ja juurutuse versiooni. Erista nullaktiivsust
puuduvast telemeetriast. Kasuta mõõdetud lähteväärtusi ja teenusetaseme eesmärke,
mitte väljamõeldud protsentuaalseid/latentsuslävesid, mis on näitest kopeeritud.

## Koosta rakendatav käitusjuhend

Pane iga hoiatuse kohta kirja mõjutatud teenus, raskusaste, omanik, triaažipäring,
ohutu leevendus, eskalatsioonitee ja taastumise kontroll.

Tööriistavigade sagenemisel võrdle tööriista tulemusi ühenduse ja/pakkuja tõrgetega.
Aeglaste vastuste puhul erista ühenduse hankimine, andmebaasi aeg, manustamise aeg
ja hosti/lüüsi aeg. Isolatsiooniprobleemi korral piira juurdepääsu
kinnitatud protsessi kaudu ja säilita puhastatud tõendid; ära kunagi keela RLS-i kättesaadavuse taastamiseks
välja.

Eksportija tõrge ei tohi paista märkamatult terve tegevusetusena. Jälgi
eksportimise/ja puhvri tühjendamise tõrkeid eraldi ning määra piiratud puhvri/andmete hülgamise reegel.
Auditi- ja seiremandaatidel peavad olema vähimad vajalikud õigused ja piiratud säilitusaeg.

## Harjutus

Salvesta kohalik edukas aruanne, keelatud hoidla ja sõltuvuse tõrge
ilma privaatseid argumente talletamata. Koosta armatuurlaud ja hoiatuse reegel nende
sündmuseväljade põhjal. Pilveharjutuses jälgi samu sünteetilisi juhtumeid
ettenähtud ressursis.

Kontrolli arusaamist: `tool_finished` hõlmab nii edukaid kui ka ebaõnnestunud
toiminguid. Seda ei saa üksi eduloendurina kasutada.

## Mida õppisid

Telemeetria on kasulik, kui see säilitab päringupiirid, privaatsuse ja tulemuse
tähenduse. [Eelmine: juurutamine](../10-Deployment/README.md) |
[Järgmine: head tavad](../12-Best-Practices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->