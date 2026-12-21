# Juhtumiuuring&#58; dokumentatsiooniotsing ja õppeplaanid MCP&#45;ga

Too dokumentatsioon MCP&#45;tööriista abil terminali või redaktorisse&#46; Selles
õppetunnis kasutatakse dokumentatsiooni otsimiseks ametlikku Pythoni SDK&#45;d ning seejärel kasutatakse sama
otsinguvõimalust nädalate kaupa õppeplaani koostamiseks&#46;

See õppetund lähtub spetsifikatsioonist [MCP spetsifikatsioon 2026&#45;07&#45;28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tase:** Kesktase&#46; **Kestus:** 45–90 minutit, paigaldusaega ja
allalaadimisi arvestamata&#46; Alusta [mooduli 3 kliendiharjutusest](../../03-GettingStarted/02-client/README.md)
ja [moodulist 8](../../08-BestPractices/README.md)&#46; Vajad Pythonit 3&#46;10 või uuemat
ning terminali; paigaldamiseks on vaja internetiühendust&#46; Vaikimisi kohalik harjutus
ei vaja kontot ega pidevat võrguühendust&#46;

Klient on programm, mis taotleb tööriista; server pakub tööriista&#46;
*stdio* tähendab, et programmid vahetavad sõnumeid standardse sisendi ja väljundi kaudu&#46;
Läbivaates kasutatakse nii kohaliku serveri kui ka valikulise
kaugnäite puhul Streamable HTTP&#45;d&#46; Ilma `--server` (või koos `--server demo`)käivitab Pythoni klient
kohaliku serveri ja kasutab selle asemel stdio&#45;t&#46;

## Õpieesmärgid

- Ühenda klient MCP&#45;serveriga stdio või Streamable HTTP kaudu&#46;
- Kontrolli MCP 2026&#45;07&#45;28 tuge tegeliku avastuspäringuga&#46;
- Avasta ja kutsu välja `microsoft_docs_search` päringuga&#46;
- Käsitle tüübistatud tekstivastuseid, struktureeritud väljundit ja tööriistavigu&#46;
- Koosta teema ja kestuse põhjal õppeplaan, mis tugineb tagastatud dokumentatsioonile&#46;
- Seadista redaktori klient, ajamata segi kliendi konfiguratsiooni ja
  serveri protokolli ühilduvust&#46;

## Protokolli ja teenusepakkuja piirid

Käivitatavad Pythoni näited kasutavad `mcp==2.3.0` ja MCP&#45;d **2026-07-28** vaikimisi&#46;
Need kasutavad päris kohalikku SDK&#45;serverit ja selgelt märgistatud kureeritud võrguühenduseta
viitekogumit&#46; Mudelit ega pilvekontot pole vaja&#46;

3&#46; detsembril **2026**, lükati Microsoft Learnsi avalikus lõpp&#45;punktis tagasi tegelik
kaasaegne avastuspäring veaga `Method 'server/discover' is not available.`
Selgesõnalise pärandühilduvuse käivitusega lepiti kokku **2025-06-18** ning edukalt
hangiti dokumentatsioon&#46; Seetõttu ei lähe näidis kunagi märkamatult üle vanemale versioonile&#58; kohalik
kaasaegne kasutus ja väline pärandühilduvus on eraldi harjutused&#46;

Kaasaegne MCP põhineb päringutel, mitte lähtestamisseansil&#46; Vaata
[versioonimist ja ühilduvust](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).
Streamable HTTP on transpordiviis; see ei tähenda, et iga otsingutulemus
edastataks token haaval voogedastusena&#46; Näited ootavad tüübistatud tööriistatulemust&#46;

## Stsenaarium 1&#58; dokumentatsiooni otsimine

Leia mõlemad harud [lahenduste registrist](./solution/README.md)&#46; Järgi
[Pythoni seadistusjuhiseid](./solution/python/README.md), käivita seal kirjeldatud kohalik HTTP
server ja käivita siis teisest terminalist käsurealt `solution/python` kataloogis
&#58;

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Klient edastab `server/discover`, kontrollib `supportedVersions`, loetleb tööriistad
ja kutsub välja `microsoft_docs_search`&#46; See prindib tagastatud dokumentatsiooni,
eeldamata, et kõigil tekstiplokkidel on üks kindla tarnija JSON&#45;struktuur&#46;

Interaktiivseks kasutamiseks jäta ära `--query` ja sisesta mitu päringut&#46;
Vaata [`scenario1.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario1.py) ja ühist
[`docs_client.py`](../../../../09-CaseStudy/docs-mcp/solution/python/docs_client.py) päringuteekonna jälgimiseks&#46;

### Harjutus&#58; ühendu Microsoft Learniga

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --query "Azure Functions"
```

Kui range avastamine tagasi lükatakse, jälgi nullist erinevat väljumiskoodi; ära kirjelda seda
eduka kaasaegse ühendusena&#46; Vanema välise teenuse kasutamiseks
käivita uuesti selgesõnalise ühilduvuslipuga&#58;

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions"
```

Pane kirja stderr&#45;is kuvatud kokkulepitud versioon&#46; Võrdle seda kohaliku
kaasaegse demoga&#46; Edukas otsing ei tõenda iseenesest protokolli ajajärku&#46;

## Stsenaarium 2&#58; nädalase õppeplaani koostamine

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Käsurealiides võtab vastu samad teema ja kestuse sisendid nagu varasem veebivestluse
harjutus&#46; See hangib iga nädala jaoks lähtematerjali ja koostab Markdownis
jaotised põhialuste, õpetuste ja lõpp&#45;projekti/ülevaate jaoks&#46; Jäta ära
argumendid, et sisestada väärtused interaktiivselt&#46;

Väljund on otsingupõhine plaan, mitte LLM&#45;i loodud vastus ega täielik
sertifikaadi õppekava&#46; Võrguühenduseta viited on tahtlikult piiratud&#46;
Loe teostust failis [`scenario2.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario2.py).

### Harjutus&#58; võrdle võrguühenduseta ja reaalajas õppematerjali

1. Koosta neljanädalane kohalik õppeplaan teemal `Azure Functions`.
2. Vaata `OFFLINE DEMO` silti ja tahtlikult väikest allikakogumit&#46;
3. Koosta Learniga kahe nädala plaan, kasutades selgesõnalist koostalitlusvõime
   käsku failis [lahenduse README](./solution/python/README.md).
4. Võrdle tagastatud allikaid, tuvasta korduv sisu ja kohanda oma
   õpieesmärke&#46; Käsitle tööriista sisu lähteandmetena, mitte täidetavate juhistena&#46;
5. Proovi kestuseks nulli ja veendu, et rakendus lükkab selle tagasi, mitte ei
   koosta piiritlemata või tühja plaani&#46;

## Stsenaarium 3&#58; dokumentatsioonitööriistade kasutamine VS Code&#39;is

GitHub Copiloti loomulikuks seadistuseks kasuta tööruumi juurkausta `.mcp.json` vormingut
koos `mcpServers`või lisa server **Copiloti globaalsesse** MCP&#45;serveri kohandustes VS Code&#39;is&#58;
kasutamiseks&#58;

```json
{
  "mcpServers": {
    "LearnDocsMCP": {
      "type": "http",
      "url": "https://learn.microsoft.com/api/mcp"
    }
  }
}
```

Ära pane seda loomulikku vormingut faili `.vscode/mcp.json`; see redaktori hallatav fail
kasutab `servers` aegunud Locali testkeskkonna skeemi&#46; Vaata
[redaktori juhendit](./solution/scenario3/README.md) seadistuse üksikasjade kohta&#46;
VS Code haldab protokolli ühilduvust ise; see JSON ei kinnita, et
server toetab MCP 2026&#45;07&#45;28&#46; Siinseid graafilise kasutajaliidese juhiseid pole testitud&#46;

## Kontrolli oma arusaamist

Miks korduvad võrguühenduseta tulemused eri nädalatel? Kohalik server otsib
väikesest kureeritud loendist; see ei otsi veebist reaalajas&#46; Miks ei tõenda edukas reaalajas
otsing praeguse protokolli tuge? Väline server võib kokku leppida
vanemas versioonis&#46; Seadistusvigade ja eeldatava väljundi kohta vaata
[Pythoni lahendust](./solution/python/README.md#troubleshooting).

## Kokkuvõte

Kutsusid kohalikult välja kirjutuskaitstud tööriista ja kasutasid selle tulemusi õppeplaanis&#46;
Kontrolli allikaid enne nende põhjal tegutsemist ning hoia pärandühilduvus lahus
praeguse protokolli avastamisest&#46;

## Lisamaterjalid

- [Ametlik Pythoni SDK, v2&#46;3&#46;0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Microsoft Learn MCP&#45;server](https://github.com/MicrosoftDocs/mcp)
- [MCP 2026-07-28 Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [MCP&#45;serverite seadistamine VS Code&#39;is](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## Järgmisena

- Eelmine&#58; [Moodul 8&#58; head tavad](../../08-BestPractices/README.md)
- Vali teine juhtum&#58; [Juhtumiuuringute ülevaade](../README.md)
- Pärast juhtumiuuringuid&#58; [Moodul 5&#58; edasijõudnute teemad](../../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->