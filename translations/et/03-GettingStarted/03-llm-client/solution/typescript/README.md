# Selle näidise käivitamine

See õppetund järgib [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

See klient kasutab suurt keelemudelit (LLM) teenusepakkujalt: see loetleb
MCP-serveri tööriistad, edastab need mudelile ja kutsub välja mudeli valitud tööriista.

## Mida õpid

Edasta mudelile MCP-tööriistade kirjeldused ja käivita selle valitud tööriist.

## Eeldused

Vaja on [Node.js](https://nodejs.org/) 26.14.0 LTS-i ja mudeli juurutust keskkonnas
Microsoft Foundry (Azure OpenAI). Kasutage toetatud Node.js LTS-versiooni.
Käivitage alltoodud käsud sellest kataloogist. Teenusepakkuja päringud võivad olla tasulised.

## -1- Sõltuvuste installimine

```bash
npm ci
```

## -2- Microsoft Foundry konfigureerimine

Võrguühenduseta kontrollimiseks käivitage `npm test`. See koostab näidise, matkib mudeli
lõpp-punkti aadressil localhost ning testib heakskiitmist ja mitteinteraktiivset tagasilükkamist. See
ei kontrolli aktiivset Microsoft Foundry juurutust.

Juurutage Microsoft Foundry's aktiivne mudel, näiteks `gpt-5.1` ja seejärel määrake:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

PowerShellis määrake samad väärtused käsuga:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

Asendage kohatäited enda väärtustega. `AZURE_OPENAI_DEPLOYMENT` on
juurutuse nimi, mis võib mudeli nimest erineda. Ärge lisage võtmeid versioonihaldusse.
Teenusepakkuja saab päringu ja tööriistade kirjeldused. Kasutage mittetundlikke
näiteid ning tutvuge teenusepakkuja andmekäitluse põhimõtetega.

## -3- Näidise koostamine

```bash
npm run build
```

## -4- Kliendi käivitamine

```sh
npm run client
```

Klient käivitab serveri (`build/index.js`) standardse sisendi ja
väljundi (stdio) kaudu ning lõpetab töö, kui on valmis. Peaksite nägema midagi sellist:
Kui mudel valib tööriista, kontrollige selle nime ja argumente ning sisestage `y` selle
kinnitamiseks. Keeldumise või mitteinteraktiivse sisendi korral katkestatakse tegevus turvaliselt. Mudel võib
vastata ka tööriista valimata.

```text
MCPClient started on stdin/stdout
Asking server for available tools
Querying LLM:  What is the sum of 2 and 3?
Making tool call
Approve tool call {"tool":"add","arguments":{"a":2,"b":3}}? [y/N] y
Tool result:  { content: [ { type: 'text', text: '5' } ] }
```

See näidis kuvab tööriista tulemuse, kuid ei saada seda lõpliku vastuse saamiseks
mudelile tagasi. Logid sisaldavad tööriista argumente ja tulemusi, seega kasutage
mittetundlikke sisendeid ning vaadake logid enne jagamist üle.

## Tõrkeotsing

Kui klient teatab, et `AZURE_OPENAI_ENDPOINT` ja
`AZURE_OPENAI_API_KEY` on nõutavad, määrake mõlemad terminalis, kus käivitate
kliendi. Kui juurutust ei leita, kontrollige lõpp-punkti ja
`AZURE_OPENAI_DEPLOYMENT` oma Foundry juurutuse põhjal.

## Kontrolli oma arusaamist

Kas võrguühenduseta test tõestab, et teie Foundry juurutus töötab? Ei. See matkib
mudeli lõpp-punkti ega kontrolli pilve autoriseerimist.

## Kokkuvõte

Mudel valib tööriista ja MCP-klient käivitab selle.

## Järgmisena

Jätkake [serveri kasutamisega VS Code'is](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->