# Käivita see näidis

See õppetükk on mõeldud versioonile [MCP spetsifikatsioon 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) koos ametliku C# SDK 2.4.1.

Käivita .NET-i klient, mis ühendab mudeli kohaliku kalkulaatoriserveriga.

## Mida õpid

Teisenda MCP tööriistad mudeli tööriistade definitsioonideks ja käivita valitud tööriist.

## Eeltingimused

> [!NOTE]
> Juuruta aktiivne mudel, näiteks `gpt-5.1` Microsoft Foundrys, ja seadista
> selle lõpp-punkt, API-võti ja juurutuse nimi.
>
> ```bash
> # zsh/bash
> export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
> export AZURE_OPENAI_API_KEY="<api-key>"
> export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
> ```
>
> ```powershell
> # PowerShell
> $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
> $env:AZURE_OPENAI_API_KEY = "<api-key>"
> $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
> ```

Kasuta [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (käituskeskkond 10.0.15).
Kasuta kogu hoidla klooni ja käivita käsud sellest kataloogist. Pakkuja
päringud võivad olla tasulised. Fikseeritud aritmeetiline viip ja tööriistade definitsioonid
saadetakse mudeli pakkujale; kui muudad neid, kasuta mittetundlikke näiteid.
Tööriistakutse argumendid prinditakse välja, seega vaata väljund enne jagamist üle.

MCP klient määrab kasutatava protokolliversiooni `2026-07-28` et tööriistade leidmine ja päringupõhised metaandmed ei läheks märkamatult üle pärandkäepigistusele. OpenAI klient kutsub mudelit otse; see näidis ei kasuta serveri algatatud MCP valimit.

## Koosta server

Klient käivitab kompileeritud .NET-i serveri asukohast `02-client/solution/server`, seega koosta see esmalt:

```sh
cd ../../../02-client/solution/server
dotnet build
cd ../../../03-llm-client/solution/dotnet
```

## Paigalda teegid

```sh
dotnet restore
```

See paigaldab OpenAI .NET-i kliendi ja Model Context Protocoli SDK.

## Käivita

```sh
dotnet run
```

Mudeliga, mis valib `add` tööriista, vaata üle selle nimi ja argumendid ning
sisesta `y` kinnitamiseks. Keeldumine või mitteinteraktiivne sisend katkestab toimingu. Väljund
võib sarnaneda järgmisega; mudeli valik ja vastus võivad erineda.

```text
Setting up stdio transport
Listing tools
Connected to server with tools: add
Tool description: Adds two numbers
Tool parameters: {"type":"object","properties":{"a":{"type":"integer"},"b":{"type":"integer"}},"required":["a","b"]}
Tool definition: OpenAI.Chat.ChatTool
MCP Tools def: 0: OpenAI.Chat.ChatTool
Approve tool call {"tool":"add","arguments":{"a":2,"b":4}}? [y/N] y
Sum 6
```

Klient loetleb serveri tööriistad, edastab nende definitsioonid mudelile
ja prindib tulemuse, kui mudel valib tööriista. See näidis ei saada
tööriista tulemust mudelile uue vastuse saamiseks tagasi.

## Testi ilma pilve mandaatideta

Täieliku hoidla klooni puhul järgi [.NET-i testimisjuhiseid](../../../tests/dotnet/README.md). Testikomplekt käivitab kohaliku mudeli näivlõpp-punkti, kontrollib loodud tööriista definitsiooni ja veendub, et mitteinteraktiivne tööriistakutse lükatakse tagasi. See ei tee pilvepäringuid ega vaja mandaate.

Microsoft Foundry kasutamine päris keskkonnas nõuab mandaate ja aktiivset juurutust.
Näivlahendus ei kontrolli pilve autoriseerimist ega mudeli kättesaadavust.

## Tõrkeotsing

Kui klient ei saa serverit käivitada, kontrolli, kas `dotnet build` on serveri kataloogis lõpule viidud. Pakkuja tõrgete korral kontrolli lõpp-punkti, juurutuse nime
ja API-võtit samas terminalis; ära jaga võtit.
Kontrolli oma arusaamist

## Kas võrguühenduseta näivlahendus kontrollib juurdepääsu sinu pilve juurutusele? Ei. See testib

klienti ja MCP serverit pilvepäringut tegemata.
Kokkuvõte

## Klient edastab mudelile MCP tööriistade definitsioonid ja kutsub serverit.

Järgmised sammud

## Jätka juhendiga

serveri kasutamise kohta VS Code'is [serveri kasutamise kohta VS Code'is](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->