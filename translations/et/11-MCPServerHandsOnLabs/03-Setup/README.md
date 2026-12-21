# Keskkonna seadistamine

See õppetund põhineb [MCP spetsifikatsioonil 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kasutage CPythonit **3.13.17**, **mcp 2.3.0**, ja valikulist Inspectorit. **2.18.0**.
Lahenduse [seadistus](../solution/README.md) on autoriteetne käitusjuhend.
Varuge laboritööks 45–90 minutit, allalaadimisi ja pilveressursside ettevalmistamist arvestamata.
Lugege [turvalisuse kohta](../02-Security/README.md) kõigepealt ning veenduge, et Python, Git ja
redaktor oleksid saadaval. Andmebaas ja Azure on võrguühenduseta harjutuse jaoks valikulised.

## Õpieesmärgid

- Paigaldada ja seadistada arendustööriistad.
- Luua valikulisteks pakkuja harjutusteks vajalikud Azure'i ressursid.
- Seadistada PostgreSQL ja valikulised konteinerid.
- Kontrollida ühenduvust enne MCP kasutamist.
- Tuvastada ja lahendada konfiguratsiooni- ja sõltuvusprobleeme.
- Mõista failistruktuuri ja arenduse töövoogu.

## Alustage võrguühenduseta

Paigaldage toetatud CPythoni väljalase veebilehelt
[Pythoni allalaadimised](https://www.python.org/downloads/release/python-31317/).
Kasutage Giti ja redaktorit. Käivitage hoidla juurkaustas PowerShellis:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Kontrollige, et interpretaator näitab `3.13.17`. Võrguühenduseta testikomplekt kasutab testide jaoks ainult
väliseid sõltuvusi koos tegeliku MCP SDK-ga. See ei vaja andmebaasi/ega pilve
mandaate. Kui reaalajas RLS-test jäetakse selgesõnaliselt vahele, on see ootuspärane, kui puudub
`TEST_DATABASE_URL`; see ei tähenda, et RLS-i test läbis.

macOS-is/ja Linuxis kasutage samu käske, kuid `.venv/bin/python` asemel
Windowsi käivitatava faili teed ja oma shelli kataloogi/keskkonnamuutuja süntaksit.
Ärge lülitage paketiallalaadimise parandamiseks sertifikaadi kontrolli välja.

## Pärisandmebaasi seadistamine

Kasutage **spetsiaalset ja ajutiseks kasutamiseks mõeldud** PostgreSQL-i andmebaasi, kuhu on paigaldatud pgvector.
PostgreSQL-i ja pgvectori versioonide saadavus varieerub teenusepakkuja ja
paigalduse järgi. Kasutage
[andmebaasi laborit](../04-Database/README.md) skeemi loomiseks, selle algandmetega täitmiseks ja
piiratud õigustega sisselogimise loomiseks. Transpordikihi turvalisus (TLS) kaitseb võrgu
liiklust rakenduse ja andmebaasiteenuse vahel.

Kopeerige `.env.example` faili `.env` enda konfiguratsiooni võrdluseks. Python
ei laadi seda faili automaatselt. Andke väärtused ette shelli või oma
hosti keskkonna/saladuste haldusmehhanismi kaudu. `.env` jäetakse Giti poolt eiratuks ja konteineri ehituskontekstist välja.
Keskkonnamuutuja on protsessile edastatav nimega väärtus;
andmeallika nimi (DSN) on ühendusstring, mis identifitseerib
andmebaasi ja sisselogimise.

Määrake `DATABASE_URL` piiratud õigustega käituskonto DSN-iks ja määrake
`ALLOWED_STORES=seattle` usaldatud protsessi konfiguratsioonis. Ärge pange paroole
käsuajaloosse ega jälgitavasse faili. VS Code'is kasutage viibapõhist
konfiguratsiooni [laboritöös 09](../09-VS-Code/README.md).

## Lisage Microsoft Foundry ainult vajaduse korral

Müügi/skeemi/tervisetööriistad ei vaja manustamismudeli juurutust. Otsing ja
andmete sisestamine vajavad seda. Kasutage oma organisatsiooni heakskiidetud ressursside ettevalmistamise protsessi:

1. Valige soovitud Azure'i tellimus, regioon, ressursirühm ja eelarve.
1. Looge Microsoft Foundrys Azure OpenAI ressurss ja juurutage
   manustamismudel, mis toetab näidises nõutavat 1536 mõõdet.
1. Andke käituskeskkonna/andmete sisestamise identiteedile vähimad vajalikud õigused, näiteks
   `Cognitive Services OpenAI User`, piirates need selle ressursiga.
1. Määrake `AZURE_OPENAI_ENDPOINT` ressursi lõpp-punktiks ja
   `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` väärtuseks **oma juurutuse nimi**.
1. Logige kohapeal sisse heakskiidetud Azure CLI identiteediga või kasutage hallatavat
   identiteeti heakskiidetud Azure'i keskkonnas.

Ressursi lõpp-punkt ei ole Foundry projekti URL. Ärge oletage mudeli
juurutuse nime, saadavust, tokenipiiranguid ega maksumust näite põhjal.
Järgige [kehtivat manustamise juhendit](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).
Pilveressursside ettevalmistamine ja tasulised päringud on valikulised harjutused, mitte
vaikimisi testikäskluse osa.

## Valikuline konteineripõhine töövoog

Kasutage [kaasasolevat Dockerfile'i](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) kohaliku stdio
pakendamise harjutusena. Lugege [juurutamise piiranguid](../10-Deployment/README.md)
enne käivitamist. Dockeri paigaldamine, virtualiseerimise lubamine või
pilvetaristu juurutamine pole võrguühenduseta töövoo jaoks vajalik.

## Tuvastage ja lahendage probleeme kiht kihi haaval

| Sümptom | Kontrollige |
| --- | --- |
| SDK importimise viga | Kontrollige valitud interpretaatorit ja `mcp==2.3.0` selles keskkonnas. |
| Keskkonnamuutuja puudub | Andke usaldatud `DATABASE_URL` ja `ALLOWED_STORES`ette; ärge lisage lubavaid vaikeväärtusi. |
| Andmebaasile ligipääs ebaõnnestub | Kontrollige eraldi parooli, TLS-i, võrguteed, rollikuuluvust, skeemi ja pgvectori paigaldust. |
| Tühi aruanne | Kontrollige sünteetilisi algandmeid, kuupäevi ja volitatud poodi. Ärge lülitage RLS-i välja. |
| Pakkuja 401/403 | Kontrollige eraldi pakkuja tokeni sihtrühma ja identiteedile ressursipõhiselt määratud rolli. |
| Pakkuja 404 | Kontrollige ressursi lõpp-punkti ja tegelikku juurutuse nime. |
| Vektori mõõtmete viga | Viige omavahel kokku skeem, andmete sisestamise ja päringute vektorid ning juurutuse konfiguratsioon. Mudeli muutmise järel sisestage andmed uuesti. |
| Host kasutab vana protokolli | Uuendage hosti või kasutage ametlikku klienti; ärge muutke seda näidist tagasi käepigistust kasutavaks. |

## Harjutus

Käivitage võrguühenduseta töövoog uues virtuaalkeskkonnas. Pange kirja interpretaator,
SDK versioon, käsu tulemus ja selgesõnalised vahelejätmised. Seejärel otsustage, kas
valmistada ette väliseid teenuseid; hoidke need tulemused võrguühenduseta tõendusmaterjalist eraldi.

Kontrollige tulemust: pytest peaks lõppema vigadeta. Ilma
`TEST_DATABASE_URL`jäetakse reaalne andmebaasitest vahele; see vahelejätmine ei tõesta,
et PostgreSQL-i isoleerimine toimib.

## Mida õppisite

Kasulik seadistus algab korratava kohaliku kontrolliga, mitte pilve juurutamisega.
[Eelmine: turvalisus](../02-Security/README.md) |
[Järgmine: andmebaasi ülesehitus](../04-Database/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->