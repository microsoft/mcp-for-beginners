# MCP-andmebaasi- ja päringulaborid

See õppetund lähtub [MCP spetsifikatsioonist 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

See valikuline edasijõudnutele mõeldud õpperada järgneb moodulile 10 ja rakendab varasemaid MCP kontseptsioone
jaemüügi stsenaariumi puhul. Loo kirjutuskaitstud jaemüügi analüütikaserver, kasutades PostgreSQL-i,
reataseme turvet (RLS)ning toodete otsingut Azure OpenAI abil Microsoft
Foundrys. Kasuta **CPython 3.13.17**, **mcp 2.3.0**, ja soovi korral
**MCP Inspector 2.18.0**.
Selle [fikseeritud sõltuvused](../../../11-MCPServerHandsOnLabs/solution/requirements.txt) ja
[käivitatav lahendus](./solution/README.md) kuuluvad selle õppekava juurde.
Otsinguga täiendatud genereerimine (RAG) kasutab mudeli vastuse põhjendamiseks otsitud andmeid
Mitme edasi-tagasi päringuga päring (MRTR) võimaldab serveril enne toimingu lõpuleviimist kliendilt küsida
puuduvat sisendit.

## Vali järgmine labor

Need 13 laborit kasutavad üht jagatud rakendust; need pole eraldi serverid. Varu
iga labori jaoks 45–90 minutit, arvestamata seadistamist, allalaadimisi ja pilveteenuste ettevalmistamist.
Esimesed laborid selgitavad ülesehitust; hilisemad laborid tuginevad seadistusele ja andmebaasi
loomisele. Pilve- ja hostiharjutused on valikulised ning vajavad lisateenuseid.
See õppenäidis ei tõenda tootmiskeskkonnaks sobivust.

| Õppetund | Fookus | Allikas või harjutus |
| --- | --- | --- |
| [00 Sissejuhatus](./00-Introduction/README.md) | MCP eelised, jaemüügi nõuded, arhitektuur, ettevõttemustrid, tehnoloogiad | Äriline põhjendus ja usalduspiirid |
| [01 Arhitektuur](./01-Architecture/README.md) | Kihid, mitme rentniku tugi, ühenduste haldus, ressursi elutsükkel, vead ja kompromissid | `server.py`, `retail.py`, `schema.sql` |
| [02 Turve](./02-Security/README.md) | RLS, Azure’i identiteet, autoriseerimine, audit, testimine ja ohtudele reageerimine | Põhikasutaja kontrollid, tehingupõhine kohalik kontekst, praegune HTTP autoriseerimise ülesehitus |
| [03 Seadistamine](./03-Setup/README.md) | Tööriistad, Azure’i ettevalmistamine, konteinerid, ühenduvus, tõrkeotsing, töövoog | Kõigepealt võrguühenduseta seadistus; valikulised, haldaja juhitavad teenused |
| [04 Andmebaas](./04-Database/README.md) | Jaemüügi skeem, pgvector, RLS, sünteetilised andmed, jõudlus, varundamine ja taastamine | `schema.sql`, `seed.sql`, andmebaasi tegelik kontrollimine |
| [05 Server](./05-MCP-Server/README.md) | SDK-server, ühenduste haldus, introspektsioon, päringute käivitamine, kontekst, seisundikontroll, kohalik testimine | Ametlik `MCPServer`, avastamine, stdio-koostamine |
| [06 Tööriistad](./06-Tools/README.md) | Valideerimine, turvalised päringud, introspektsioon, analüütika, vead, optimeerimine | Viis suunatud tööriista ja MRTR-i abil poe valimine |
| [07 Otsing](./07-Semantic-Search/README.md) | Manustused, pgvector, semantiline/hübriidotsing, optimeerimine, soovitused | Teenusepakkuja adapter, andmete sisestamine, järjestamine ja soovitustööriistad |
| [08 Testimine](./08-Testing/README.md) | Ühiktestid/integratsioonitestid, silumine, realistlik koormus, seire, CI | Võrguühenduseta SDK/traadiprotokolli testid ning valikuline reaalajas RLS-test |
| [09 VS Code](./09-VS-Code/README.md) | Hosti sätted, vestlus, silumine, viibad, tööruum ja mitu serverit | Praegune stdio konfiguratsioon ja selgesõnalised päringuargumendid |
| [10 Juurutamine](./10-Deployment/README.md) | Mitmeetapiline konteiner, Container Apps, võrgundus, PostgreSQL HA, CI/CD, skaleerimine, seire | stdio-konteiner ja tingimusega kaugjuurutamise harjutus; valikuline [kahe replikaga labor](./10-Deployment/two-replicas/README.md) |
| [11 Seire](./11-Monitoring/README.md) | Application Insights, logid, mõõdikud, hoiatused, armatuurlauad, käitusjuhendid | Kohaliku telemeetria ja valikulised pilveseire harjutused |
| [12 Head tavad](./12-Best-Practices/README.md) | Jõudlus, turvalisuse tugevdamine, skaleerimine, käitamine, kulud, kogukond | Mõõdetav lõputöö ja tootmiskeskkonda lubamise kontrollpunktid |

## Alusta siit

**Eelmine õpperada:** [moodul 10](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).
Kui sul on MCP-serveri ja -kliendi käitamisel juba samaväärne kogemus,
jätka selle valikulise etapiga. Kasuks tuleb Pythoni, terminali, põhilise
SQL-i ja keskkonnamuutujate tundmine.
Loe [sissejuhatust](./00-Introduction/README.md), seejärel tee laborid järjekorras läbi
Alusta [võrguühenduseta testidega](./solution/README.md#run-without-external-services)
enne millegi ettevalmistamist. Vajalikud on Python ja sõltuvuste allalaadimine;
võrguühenduseta testideks pole Azure, PostgreSQL, Docker ega VS Code vajalikud.

Rakendus pakub nimelisi, parameetritega kirjutuskaitstud toiminguid, mitte piiramatult
mudeli kirjutatud SQL-i. Turvaliste päringute õppetund käsitleb siiski introspektsiooni ja
analüütikat, vihjamata, et SQL-i märksõnade filtreerimine moodustab turvapiiri.
Poe valik määratakse igas väljakutses selgesõnaliselt; valiku puudumisel kasutatakse
mitme edasi-tagasi sõnumivahetusega päringut (MRTR), mitte ühenduse olekut.

## Vali sobivad kontrollid

Võrguühenduseta testid katsetavad **tegelikku ametlikku SDK-d**, avastamist, JSON-RPC stdio’t,
kohustuslike argumentide kontrollimist `resultType`, versiooni tagasilükkamist, kõiki viit tööriista, MRTR-i, argumentide
valideerimist, operaatori logimist stderr-i ning sisestatud andmebaasi/teenusepakkuja piire.
Need **ei** tõesta PostgreSQL RLS-i, pgvectori järjestuse kvaliteeti, Azure’i identiteeti,
Foundry juurutuse kättesaadavust, VS Code’i koostalitlusvõimet, konteinerite järke
ega Azure’i taristut.

Andmebaasi reaalajas test käivitub ainult siis, kui `TEST_DATABASE_URL` määrab juba ettevalmistatud
andmetega täidetud ja ajutise laboriandmebaasi. Selle sätte puudumisel jätab pytest
reaalajas testi vahele; RLS-i kontrollimiseks kasuta päris andmebaasi. Vaikimisi testikäsk
ei juuruta pilveressursse, käivita Dockerit ega tekita pilveteenuste tasusid.

## Ametlikud viited

- [Versioonimuudatuste logi](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Python SDK 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
- [Autoriseerimine](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Turvalisuse head tavad](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [MCP kogukond](https://modelcontextprotocol.io/community/communication)

Pärast lõputööd jätka [mooduliga 12](../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->