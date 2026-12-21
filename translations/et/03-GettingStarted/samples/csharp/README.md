# Lihtne kalkulaatori MCP-teenus

See õppetund kasutab [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) ja ametlikku C# SDK 2.4.1.

See teenus pakub Model Context Protocoli kaudu lihtsaid kalkulaatoritoiminguid (MCP). See on mõeldud lihtsa näitena algajatele, kes õpivad tundma MCP teostusi.

Lisateavet leiate [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

## Mida õpid

Ühenda host kohaliku kalkulaatoriga ja uuri tööriista tulemust.

## Eeltingimused ja automaattestid

Kasuta [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (käituskeskkond 10.0.15). Täieliku hoidla kloonimisel järgi [.NET-i testimisjuhiseid](../../tests/dotnet/README.md) näidise koostamiseks ning aritmeetika ühiktestide ja range `2026-07-28` stdio suitsutesti käivitamiseks.
Vaata üle [esimese serveri õppetund](../../01-first-server/README.md).

SDK haldab tuvastamist, päringupõhiseid metaandmeid ja tulemuste ümbriseid. Suitsutest kutsub välja kõik tööriistad ja kontrollib, et nulliga jagamisel tagastatakse tööriista viga.

## Funktsioonid

See kalkulaatoriteenus pakub järgmisi võimalusi:

1. **Põhilised aritmeetilised tehted**:
   - Kahe arvu liitmine
   - Ühe arvu lahutamine teisest
   - Kahe arvu korrutamine
   - Ühe arvu jagamine teisega (koos nulliga jagamise kontrolliga)

## Konfiguratsioon

Uue Copiloti seansi jaoks järgi [VS Code'i õppetundi](../../04-vscode/README.md)
et lisada **käsk (stdio)** server. Kasuta `dotnet run --project` millele järgneb
absoluutne tee sinu `03-GettingStarted/samples/csharp/src/calculator.csproj`
väljavõttes. Kui tee sisaldab tühikuid, pane see jutumärkidesse.

Järgmine redaktori hallatav konfiguratsioon on mõeldud aegunud Local
keskkonnale. Selle sisendviipa ei saa Copilotile edasi anda. Enne selle taaskasutamist vaata
[konfiguratsiooni juhendit](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
.

1. **Pärand-MCP-serveri seadistamine**:
   - Ava oma tööruum VS Code'is.
   - Loo `.vscode/mcp.json` fail oma tööruumi kaustas MCP-serverite seadistamiseks. Näidiskonfiguratsioon:

     ```jsonc
     {
       "inputs": [
         {
           "type": "promptString",
           "id": "repository-root",
           "description": "The absolute path to the repository root"
         }
       ],
       "servers": {
         "calculator-mcp-dotnet": {
           "type": "stdio",
           "command": "dotnet",
           "args": [
             "run",
             "--project",
             "${input:repository-root}/03-GettingStarted/samples/csharp/src/calculator.csproj"
           ]
         }
       }
     }
     ```

   - Sul palutakse sisestada GitHubi hoidla juurkaust, mille saab käsu abil leida, `git rev-parse --show-toplevel`.

## Teenuse kasutamine

Teenus pakub MCP-protokolli kaudu järgmisi API lõpp-punkte:

- `add(numberA, numberB)`: liida kaks arvu
- `subtract(numberA, numberB)`: lahuta esimene arv teisest
- `multiply(numberA, numberB)`: korruta kaks arvu
- `divide(numberA, numberB)`: jaga esimene arv teisega (koos nulliga jagamise kontrolliga)
- `is_prime(number)`: kontrolli, kas arv on algarv

## Testimine VS Code'i GitHub Copilot Chatiga

1. Proovi teenusele MCP-protokolli kaudu päring esitada. Näiteks võid küsida:
   - „Liida 5 ja 3”
   - „Lahuta 4-st 10”
   - „Korruta 6 ja 7”
   - „Jaga 8 kahega”
   - „Kas 37854 on algarv?”
2. Vali Copilotis seadistatud kalkulaatoriserveri tööriistad. Vaata üle
   tööriistakutse üksikasjad ja tulemus, et veenduda tööriista käivitumises.


## Konteineriseeritud versioon

Eelmine lahendus sobib hästi siis, kui .NET SDK on installitud ja kõik sõltuvused olemas. Kui aga soovid lahendust jagada või käivitada teises keskkonnas, võid kasutada konteineriseeritud versiooni.

1. Käivita Docker ja veendu, et see töötab.
1. Liigu terminalis vastavasse kausta `03-GettingStarted\samples\csharp\src` 
1. Kalkulaatoriteenuse kohaliku Dockeri tõmmise loomiseks käivita:
   ```bash
   docker build -t mcp-calculator .
   ``` 

Tõmmise avaldamine on valikuline ning nõuab registrit ja sobivaid juurdepääsuõigusi.
Kohaliku näite puhul pole üleslaadimine vajalik.

## Konteineriseeritud versiooni kasutamine pärandkonfiguratsiooniga

Järgmine `servers` ja `envFile` näide on redaktori hallatav ega ole
Copiloti algupärane konfiguratsioon. Uue Copiloti seansi jaoks lisa käsk
`docker run --rm -i mcp-calculator` kasutades **MCP: Add Server** selle asemel.

1. Failis `.vscode/mcp.json` asenda serveri konfiguratsioon järgmisega:
   ```json
    {
      "servers": {
        "mcp-calculator": {
          "command": "docker",
          "args": [
            "run",
            "--rm",
            "-i",
            "mcp-calculator"
          ],
          "envFile": "",
          "env": {}
        }
      }
    }
   ```
   Lipp `--rm` eemaldab konteineri pärast selle peatumist ja `-i` hoiab
   standardsisendi MCP-sõnumite jaoks avatuna. Viimane argument on kohalik tõmmis.

## Konteineriseeritud versiooni testimine

Redaktori hallatavas pärandkonfiguratsioonis käivita server selle
**Käivita** toiminguga. Copiloti seansis kasuta selle asemel seadistatud käsku.
Seejärel palu kalkulaatoril teha tehe ja uuri tööriista tulemust.

## Tõrkeotsing

Kui server ei käivitu, kontrolli projekti teed ja valitud .NET SDK-d.
Konteinerivaliku puhul veendu, et Docker töötab ja kohalik tõmmis
on edukalt loodud.

## Kontrolli oma arusaamist

Miks kasutab Dockeri käsk lippu `-i`? See hoiab standardsisendi MCP
sõnumite jaoks avatuna.

## Kokkuvõte

Kohalik kalkulaator pakub stdio kaudu aritmeetika- ja algarvukontrolli tööriistu.

## Järgmised sammud

Jätka teemaga [esimene klient](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->