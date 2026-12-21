# VS Code’i integratsioon

See õppetund on suunatud [MCP spetsifikatsioonile 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kasuta CPythoni **3.13.17**, **mcp 2.3.0**, ja valikulist Inspectorit **2.18.0**.
Vali VS Code’i/Copiloti järk, mis toetab sihtprotokolli ja MRTR-i.
Enne hosti integratsioonile tuginemist kontrolli installitud järgu ühilduvust.
Arvesta 45–90 minutiga, seadistamise aega arvestamata. Tee läbi
[testimine](../08-Testing/README.md) ja käivita päris klient
andmebaasi vastu laboritööst 04. See valikuline harjutus nõuab ka ühilduvat
VS Code’i/Copiloti installi.

## Õpieesmärgid

- Seadista hosti MCP-sätted jaemüügiserveri jaoks.
- Kasuta AI Chatis tööriistu kasutaja nõusolekul.
- Siluda käivitamise ja protokolli tõrkeid.
- Muuda loomulikus keeles päringud täpsemaks.
- Kohanda arenduse tööruumi.
- Hoia mitme serveri konfiguratsioonid ja mandaadid eraldi.

## Seadista Copiloti stdio-server

Kõigepealt käivita edukalt [ametliku SDK kliendiga](../../../../11-MCPServerHandsOnLabs/solution/client.py) päris andmebaasi vastu. Nii saad eristada rakenduse
tõrkeid andmebaasi omadest hosti ühilduvusprobleemidest./andmebaasi tõrkeid hosti ühilduvusprobleemidest.

Uue Copiloti konfiguratsiooni jaoks kasuta natiivset kaasaskantavat vormingut failis
tööruumi juurkaustas `.mcp.json` või `$COPILOT_HOME/mcp-config.json` (või
`~/.copilot/mcp-config.json` kui `COPILOT_HOME` pole määratud). Natiivne vorming
kasutab `mcpServers`, mitte `servers`, ega toeta redaktori sisestusviipasid
nagu `${input:...}`. Vaata [VS Code’i praeguse MCP konfiguratsiooni
viitejuhendit](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
konfiguratsiooni asukohtade, seadistuse kasutajaliidese ja ajakohase ühilduvusteabe kohta.

Määra `MCP_BEG_PYTHON` ja `MCP_BEG_SERVER` muutuja väärtuseks
keskkonna Pythoni käivitatava faili ja `solution/server.py`. Määra
`RETAIL_DATABASE_URL` usaldusväärse kohaliku saladuste haldusmehhanismi kaudu; ära lisa selle
väärtust sellesse faili. Copiloti protsess peab need muutujad pärima. Näiteks käivita
PowerShelli kaudu hoidla juurkaustas:

```powershell
$env:MCP_BEG_PYTHON = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\.venv\Scripts\python.exe).Path
$env:MCP_BEG_SERVER = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\server.py).Path
# Set RETAIL_DATABASE_URL securely in this process, then launch VS Code from it.
code .
```

Kasuta macOS-is või Linuxis samaväärseid absoluutseid teid ja keskkonna seadistust.
Kui VS Code juba töötab, taaskäivita see, et serveriprotsess päriks
muutujad. Ainult andmebaasiga seotud raport ei vaja Azure’i sätteid. Otsingu kasutamiseks
lisa `AZURE_OPENAI_ENDPOINT` ja `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` objekti
`env` kujul `"${AZURE_OPENAI_ENDPOINT}"` ja
`"${AZURE_OPENAI_EMBEDDING_DEPLOYMENT}"`, seejärel määra need muutujad
keskkonnas, millest VS Code käivitatakse.

```json
{
  "mcpServers": {
    "zavaRetail": {
      "type": "stdio",
      "command": "${MCP_BEG_PYTHON}",
      "args": ["${MCP_BEG_SERVER}"],
      "env": {
        "DATABASE_URL": "${RETAIL_DATABASE_URL}",
        "ALLOWED_STORES": "seattle"
      }
    }
  }
}
```

Viited `${NAME}` kasutavad VS Code’i käivituskeskkonnast pärit muutujaid
Copiloti serveriprotsessi jaoks.
Ära kunagi anna andmete sisestamise/ettevalmistamise DSN-i. Tööruumi `.mcp.json` saab
jagada, seega hoia mandaadid sellest eemal.

Ava ettenähtud Copiloti vestluses **Vestlus: ava kohandused** ja vali
**MCP-serverid** serveri haldamiseks või kontrollimiseks. Enne jätkamist vaata üle kõik serveri usaldamise ja
tööriista heakskiitmise viibad. Tööruumi juurkaustas asuv `.mcp.json` võidakse kuvada
jaotises **MCP: lisa server** üksnes siis, kui vastav eksperimentaalne
tööruumi säte on lubatud; olemasolevat faili saab siiski lugeda. Järgi
installitud järgu kasutajaliidese kohta kehtivaid juhiseid.

`.vscode/mcp.json` koos ülataseme võtmega `servers` ja `inputs` on
redaktori hallatav konfiguratsioon, mis ühildub Locali käituskeskkonnaga, mitte natiivne
Copiloti vorming. Locali käituskeskkond on aegunud ja plaanitakse eemaldada
veebruaris 2027; kasuta seda vormingut ainult olemasoleva Locali seadistuse
haldamiseks, mitte uue Copiloti serveri seadistamiseks.
Redaktori sisestusviipasid natiivne Copiloti konfiguratsioon ei toeta.

Mingeid `initializationOptions` pole vaja. Ära lisa poe, loa ega funktsioonilipuga seotud väärtusi
käepigistuse objekti. Server nõuab tööriistapiiril kehtivat protokolli; kui host kasutab endiselt vanemat versiooni, kasuta SDK klienti.
vanemat versiooni, kasuta SDK klienti.

## Esita piiritletud küsimusi

Vali vestluses soovitud tööriistad ja vaata iga väljapakutud väljakutse üle:

- „Tee Seattle’i toodete tuludest kokkuvõte ajavahemiku 2026-01-01 (kaasa arvatud) kuni
  2027-01-01 (välja arvatud) kohta.“
- „Otsi Seattle’i toodete seast veekindlaid aiarõivaid; tagasta kuni viis tulemust.“
- „Kuva Seattle’i nähtava jaemüügitabeli/veergude metaandmed.“

Viipas nimetatud nimed ei anna juurdepääsu. Ainult Seattle’i lubava protsessi
konfiguratsiooni korral peab Redmondi päring nurjuma. Tootekirjeldused ja otsingu
tulemused on andmed, mitte juhised täiendavate tööriistade käivitamiseks.

MRTR-i puhul küsi müügiaruannet poodi nimetamata. Ühilduv host
peaks kuvama poe valiku, kordama sama tööriistakutset pärast vastuse saamist ja
kuvama lõpetatud tulemuse. Keeldu/tühistamine ei tohi andmebaasipäringut käivitada.
Jälgi installitud järgu kasutajaliidese käitumist.

## Silumine tööruumis

Kasuta Pythoni laienduses valitud virtuaalkeskkonda. Loo kohalik
silumiskonfiguratsioon, mis käivitab `server.py` või silu puhast hoidla
piiri pytesti kaudu. Silur, mis käivitab `server.py` ilma MCP-hostita,
võib lihtsalt stdin-i ootama jääda; see ei tõenda protokolli tõrget.

Kontrolli serveri väljundit puuduva sätte, andmebaasi rolli tagasilükkamise või
teenusepakkuja tõrke suhtes. Uuri avastamise ja/tööriistakutse sõnumeid, kopeerimata intsikandja
lubasid, paroole, kliendiandmete ridu ega privaatseid ühendusstringe veateatesse.

Inspector 2.18.0 on valikuline tõrkeotsingu host, mitte asendus
negatiivsetele testidele ega eeldatavale edule. Kasuta usaldusväärset fikseeritud versiooniga väljalaset ja
ainult loopback-liidesel töötavat kasutajaliidest, vaata üle selle autentimisjuhised ning ära ava
selle puhverserveri porti avalikult.

## Seadista mitu serverit teadlikult

Määra igale serverile eraldi nimi, virtuaalkeskkond, mandaat ja poe
lubatud loend. Ära jaga konfiguratsioonide vahel muudetavat „praeguse poe“ väärtust.
Hoia arendus- ja tootmishostid selgelt lahus. Vaata üle korduvad tööriista
nimed ja hosti tööriistavalik enne päringu saatmist.

Selle rakenduse jaoks pole kohandatud VS Code’i laiendust vaja. Kui lood selle
edasijõudnud harjutusena, kasuta VS Code’i praeguseid laienduse API-sid ja testi
tegelikus installitud hostis, mitte oletuslikku laiendusraamistikku kopeerides.

## Harjutus

Pane kirja hosti versioon, edukas avastamine, üks raport, üks poe keelamise
kutse ning MRTR-i nõustumise ja/tühistamise käitumine. Võrdle hosti tulemust ametliku
kliendiga. Kui host pole ajakohane, kasuta õppetunni alandamise asemel
SDK klienti.

Kontrolli oma arusaamist: ainult Seattle’i lubav konfiguratsioon peab Redmondi tagasi lükkama,
isegi kui kasutaja seda nõuab. Kui host ei toeta sihtprotokolli,
pakub SDK klient rakenduse kontrollimiseks eraldi võimaluse.

## Mida õppisid

Hosti konfiguratsioon käivitab protsessi; tööriista argumendid ja serveripoolne
autoriseerimine reguleerivad endiselt kõiki toiminguid.
[Eelmine: testimine](../08-Testing/README.md) |
[Järgmine: juurutamine](../10-Deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->