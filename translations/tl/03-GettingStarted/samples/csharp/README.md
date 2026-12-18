# Pangunahing Serbisyo ng Calculator MCP

Tinutukan ng araling ito ang [espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) kasama ang opisyal na C# SDK 2.4.1.

Nagbibigay ang serbisyong ito ng mga pangunahing operasyon ng calculator sa pamamagitan ng Model Context Protocol (MCP). Dinisenyo ito bilang isang simpleng halimbawa para sa mga baguhan na nag-aaral tungkol sa mga implementasyon ng MCP.

Para sa higit pang impormasyon, tingnan ang [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

## Mga matututunan mo

Ikonekta ang isang host sa lokal na calculator at suriin ang resulta ng isang tool.

## Mga kinakailangan at awtomatikong pagsubok

Gamitin ang [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15). Mula sa buong clone ng repository, sundin ang [mga tagubilin sa pagsubok ng .NET](../../tests/dotnet/README.md) upang buuin ang halimbawa at patakbuhin ang mga unit test ng aritmetika at isang mahigpit na `2026-07-28` smoke test sa stdio.
Suriin ang [aralin tungkol sa unang server](../../01-first-server/README.md).

Pinangangasiwaan ng SDK ang pagtuklas, metadata para sa bawat kahilingan, at mga result envelope. Tinatawag ng smoke test ang bawat tool at tinitiyak na nagbabalik ng error ng tool ang paghahati sa zero.

## Mga Feature

Nag-aalok ang serbisyo ng calculator na ito ng mga sumusunod na kakayahan:

1. **Mga Pangunahing Operasyong Aritmetika**:
   - Pagdaragdag ng dalawang numero
   - Pagbabawas ng isang numero mula sa isa pa
   - Pagpaparami ng dalawang numero
   - Paghahati ng isang numero sa isa pa (na may pagsusuri kung zero ang panghati)

## Configuration

Para sa bagong session ng Copilot, sundin ang [aralin sa VS Code](../../04-vscode/README.md)
para magdagdag ng **Command (stdio)** server. Gamitin ang `dotnet run --project` na sinusundan ng
ganap na path papunta sa `03-GettingStarted/samples/csharp/src/calculator.csproj`
sa iyong checkout. Lagyan ng panipi ang path kung may mga espasyo ito.

Ang sumusunod na configuration na pinamamahalaan ng editor ay para sa hindi na ginagamit na Local
harness. Hindi maipapasa sa Copilot ang prompt nito para sa input. Tingnan ang
[sanggunian sa configuration](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
bago ito gamitin muli.

1. **Mag-configure ng legacy na MCP server**:
   - Buksan ang iyong workspace sa VS Code.
   - Gumawa ng `.vscode/mcp.json` file sa folder ng iyong workspace para mag-configure ng mga MCP server. Halimbawa ng configuration:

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

   - Hihilingin sa iyo na ilagay ang root ng GitHub repository, na makukuha mula sa command, `git rev-parse --show-toplevel`.

## Paggamit sa Serbisyo

Inilalantad ng serbisyo ang mga sumusunod na API endpoint sa pamamagitan ng MCP protocol:

- `add(numberA, numberB)`: Magdagdag ng dalawang numero
- `subtract(numberA, numberB)`: Ibawas ang pangalawang numero mula sa una
- `multiply(numberA, numberB)`: Magparami ng dalawang numero
- `divide(numberA, numberB)`: Hatiin ang unang numero sa pangalawa (na may pagsusuri kung zero)
- `is_prime(number)`: Suriin kung prime ang isang numero

## Subukan gamit ang Github Copilot Chat sa VS Code

1. Subukang magpadala ng kahilingan sa serbisyo gamit ang MCP protocol. Halimbawa, maaari mong hilingin ang:
   - "Idagdag ang 5 at 3"
   - "Ibawas ang 10 mula sa 4"
   - "I-multiply ang 6 at 7"
   - "Hatiin ang 8 sa 2"
   - "Prime ba ang 37854?"
2. Piliin sa Copilot ang mga tool ng naka-configure na calculator server. Suriin ang
   mga detalye ng pagtawag sa tool at ang resulta para matiyak na tumakbo ang tool.


## Bersyong Nasa Container

Mahusay ang naunang solusyon kapag naka-install ang .NET SDK at handa na ang lahat ng dependency. Gayunman, kung gusto mong ibahagi ang solusyon o patakbuhin ito sa ibang environment, maaari mong gamitin ang bersyong nasa container.

1. Simulan ang Docker at tiyaking tumatakbo ito.
1. Mula sa terminal, pumunta sa folder `03-GettingStarted\samples\csharp\src` 
1. Para bumuo ng lokal na Docker image para sa serbisyo ng calculator, patakbuhin ang:
   ```bash
   docker build -t mcp-calculator .
   ``` 

Opsyonal ang pag-publish ng image at nangangailangan ito ng registry at naaangkop na access.
Hindi nangangailangan ng pag-upload ang lokal na halimbawa.

## Gamitin ang Bersyong Dockerized kasama ang legacy na configuration

Ang sumusunod na `servers` at `envFile` halimbawa ay pinamamahalaan ng editor at hindi isang
native na configuration ng Copilot. Para sa bagong session ng Copilot, idagdag ang command
`docker run --rm -i mcp-calculator` gamit ang **MCP: Add Server** sa halip.

1. Sa `.vscode/mcp.json` file, palitan ang configuration ng server ng sumusunod:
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
   Inaalis ng flag na `--rm` ang container pagkatapos nitong huminto, at `-i` pinananatiling
   bukas ang standard input para sa mga MCP message. Ang huling argumento ay ang lokal na image.

## Subukan ang Bersyong Dockerized

Sa legacy na configuration na pinamamahalaan ng editor, simulan ang server gamit ang
**Start** na aksyon nito. Sa isang session ng Copilot, gamitin sa halip ang naka-configure na command.
Pagkatapos, hilingin sa calculator na magsagawa ng operasyon at suriin ang resulta ng tool.

## Pag-troubleshoot

Kung hindi magsisimula ang server, tingnan ang path ng proyekto at ang napiling .NET SDK.
Para sa opsyong container, tiyaking tumatakbo ang Docker at matagumpay na
nabuo ang lokal na image.

## Suriin ang iyong pagkaunawa

Bakit ginagamit ng Docker command ang `-i`? Pinananatili nitong bukas ang standard input para sa mga MCP
message.

## Buod

Inilalantad ng lokal na calculator sa pamamagitan ng stdio ang mga tool para sa aritmetika at pagsusuri kung prime ang numero.

## Ano ang susunod

Magpatuloy sa [iyong unang client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->