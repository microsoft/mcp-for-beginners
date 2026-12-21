# Halimbawa ng configuration ng VS Code

Itinatampok ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

I-configure ang lokal na server para sa Copilot sa VS Code, pagkatapos ay ihambing ang lumang
format ng configuration na pinamamahalaan ng editor.

## Mga matututunan mo

Magdagdag ng stdio server at tingnan ang resulta ng isang tool call.

## Mga kailangan

Gamitin ang VS Code kasama ang Copilot at ang [TypeScript first server](../../01-first-server/solution/typescript/README.md)
na binuo sa isang buong clone ng repository.

## Kasalukuyang setup ng Copilot

Buuin ang [TypeScript first server](../../01-first-server/solution/typescript/README.md).
Sa isang Copilot session, patakbuhin ang **MCP: Add Server**, piliin ang **Command (stdio)**,
at ilagay ang `node` na sinusundan ng ganap na path papunta sa binuong `build/index.js`.
Pangalanan ito bilang `hello-mcp` at piliin ang **Global** > **Copilot Global**. Hilingin sa Copilot
na gamitin ang `add` tool nito at tingnan ang resulta ng tool. Tingnan ang [aralin](../README.md)
para sa kumpletong mga hakbang.

## Halimbawa ng legacy na configuration

Ang configuration sa ibaba ay isang mas lumang halimbawang pinamamahalaan ng editor para sa hindi na sinusuportahang
Local harness. Maaaring ipasa sa Copilot ang mga kwalipikadong entry, ngunit hindi ang
prompt ng input na partikular sa Local sa halimbawa ng .NET. Tingnan ang
[reference ng configuration](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
bago ito muling gamitin.

### Legacy na mcp.json na pinamamahalaan ng editor

Narito ang isang file na gagamitin mong sanggunian, [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json). Kopyahin ito sa isang `.vscode` folder sa workspace na binubuksan mo sa VS Code.

Baguhin ang entry ng server kung kinakailangan upang tumuro ito sa iyong server, kasama ang buong command para patakbuhin ito. Gumamit ng ganap na path o `${workspaceFolder}`: gagana lamang ang relatibong path gaya ng `build/index.js` kapag ang workspace na binuksan mo ay mismong folder ng server.

Ganito ang hitsura ng entry ng server sa halimbawang file na tinukoy sa itaas. Ipinapalagay nitong binuksan mo ang repositoryong ito bilang workspace at sinisimulan nito ang TypeScript server mula sa [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript), kaya buuin muna ang server na iyon:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

<details>
<summary>node.js</summary>

```json
{
    "servers": {
        "hello-mcp": {
            "type": "stdio",
            "command": "node",
            "args": [
                "${workspaceFolder}/03-GettingStarted/01-first-server/solution/typescript/build/index.js"
            ]
        }
    }
}
```

</details>

<details>
<summary>.NET</summary>

Maaaring kailanganin mong ilagay ang root ng GitHub repository, na maaaring kunin mula sa command, `git rev-parse --show-toplevel`.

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
        "${input:repository-root}/03-GettingStarted/02-client/solution/server/server.csproj"
      ]
    }
  }
}
```

</details>

Ang entry na node.js ay katumbas ng pagpapatakbo ng `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`. Gumagana rin ang entry na .NET sa `${workspaceFolder}` kapalit ng `${input:repository-root}` kapag binuksan mo ang repository bilang workspace.

- Baguhin ang entry ng server na ito upang tumugma sa lokasyon ng file ng iyong server o sa kailangan para simulan ito, depende sa runtime na pinili mo at sa lokasyon ng server.

## Gamitin ang mga feature sa legacy na server

- I-click ang `play` icon, pagkatapos mong idagdag ang *mcp.json* sa *.vscode* folder,

    Pansinin ang pagbabago sa tooling icon na nagpapakita ng pagdami ng mga available na tool. Matatagpuan ang tooling icon sa itaas mismo ng chat field sa GitHub Copilot.

## Magpatakbo ng tool sa legacy na interface

- Mag-type ng prompt sa chat window na tumutugma sa paglalarawan ng iyong tool. Halimbawa, upang ma-trigger ang tool na `add` mag-type ng gaya ng "add 3 to 20".

    Dapat mong makita ang isang tool na ipinapakita sa itaas ng text box ng chat, na nagpapahiwatig na maaari mo itong piliin upang patakbuhin, gaya ng nasa larawang ito:

    ![Mas lumang interface ng chat na humihingi ng pag-apruba upang patakbuhin ang add tool.](../../../../../translated_images/tl/vscode-agent.d5a0e0b897331060.webp)

    Kapag pinili ang tool, dapat itong magbigay ng numerong resultang "23" kung gaya ng nabanggit kanina ang prompt mo.

## Pag-troubleshoot

Kung hindi masimulan ng Copilot ang server, tingnan kung na-build ang server at kung ang
naka-configure na ganap na path ay tumuturo sa `build/index.js`.

## Suriin ang iyong pagkaunawa

Ano ang `${workspaceFolder}` na tinutukoy sa halimbawang pinamamahalaan ng editor? Ito ang
folder na binuksan mo sa VS Code, kaya dapat relatibo sa
folder na iyon ang path ng server. Iba ang format na ginagamit ng native na configuration ng Copilot.

## Buod

Magkaiba ang
mga format na ginagamit ng kasalukuyang setup ng Copilot at ng legacy na configuration na pinamamahalaan ng editor sa pagrerehistro ng server.

## Ano ang susunod

Magpatuloy sa [stdio transport](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->