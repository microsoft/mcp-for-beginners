# Zaženite ta primer

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) z uradnim C# SDK 2.4.1.

Zaženite odjemalca .NET, ki poveže model z lokalnim strežnikom kalkulatorja.

## Kaj se boste naučili

Pretvoriti orodja MCP v definicije orodij za model in izvesti izbrano orodje.

## Predpogoji

> [!NOTE]
> Namestite aktiven model, na primer `gpt-5.1` v Microsoft Foundry in nastavite
> njegovo končno točko, ključ API in ime uvedbe.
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

Uporabite [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (z izvajalnim okoljem 10.0.15).
Uporabite celoten klon repozitorija in ukaze izvajajte iz tega imenika. Zahteve ponudniku
lahko povzročijo stroške. Fiksni aritmetični poziv in definicije orodij
se pošljejo ponudniku modela; če jih spremenite, uporabite primere brez občutljivih podatkov.
Argumenti klicev orodij se izpišejo, zato pred deljenjem preglejte izhod.

Odjemalec MCP določa različico protokola `2026-07-28` tako da se odkrivanje in metapodatki za posamezne zahteve ne vrnejo tiho na zastarelo rokovanje. Odjemalec OpenAI kliče model neposredno; ta primer ne uporablja vzorčenja MCP, ki ga sproži strežnik.

## Zgradite strežnik

Odjemalec zažene prevedeni strežnik .NET iz `02-client/solution/server`, zato ga najprej zgradite:

```sh
cd ../../../02-client/solution/server
dotnet build
cd ../../../03-llm-client/solution/dotnet
```

## Namestite knjižnice

```sh
dotnet restore
```

S tem namestite odjemalca OpenAI .NET in SDK za Model Context Protocol.

## Zaženite

```sh
dotnet run
```

Če model izbere orodje `add` , preglejte njegovo ime in argumente ter
vnesite `y` za odobritev. Ob zavrnitvi ali neinteraktivnem vnosu se postopek varno prekine. Izhod
je lahko podoben naslednjemu; izbira in odgovor modela se lahko razlikujeta.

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

Odjemalec navede orodja strežnika, modelu posreduje njihove definicije
in izpiše rezultat, ko model izbere orodje. Ta primer rezultata orodja ne pošlje
nazaj modelu, da bi ta podal še en odgovor.

## Preizkus brez poverilnic za oblak

V celotnem klonu repozitorija sledite [navodilom za preizkušanje .NET](../../../tests/dotnet/README.md). Zbirka preizkusov zažene lokalno končno točko navideznega modela, preveri ustvarjeno definicijo orodja in potrdi, da je neinteraktivni klic orodja zavrnjen. Ne pošilja zahtev v oblak in ne potrebuje poverilnic.

Za izvajanje v živo v Microsoft Foundry so potrebne poverilnice in aktivna uvedba.
Navidezni strežnik ne preverja avtorizacije v oblaku ali razpoložljivosti modela.

## Odpravljanje težav

Če odjemalec ne more zagnati strežnika, preverite, ali je `dotnet build` uspešno dokončano v
imeniku strežnika. Pri napakah ponudnika preverite končno točko, ime uvedbe
in ključ API v istem terminalu; ključa ne delite.

## Preverite svoje razumevanje

Ali navidezni strežnik brez povezave preveri dostop do vaše uvedbe v oblaku? Ne. Preizkusi
odjemalca in strežnik MCP, ne da bi poslal zahtevo v oblak.

## Povzetek

Odjemalec modelu posreduje definicije orodij MCP in kliče strežnik.

## Kaj sledi

Nadaljujte z [uporabo strežnika v VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->