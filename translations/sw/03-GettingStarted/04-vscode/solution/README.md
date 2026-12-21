# Mfano wa usanidi wa VS Code

Somo hili linahusu [Vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sanidi seva ya ndani kwa Copilot katika VS Code, kisha linganisha umbizo la zamani la usanidi linalodhibitiwa na
kihariri.

## Utajifunza nini

Ongeza seva ya stdio na uangalie matokeo ya mwito wa zana.

## Mahitaji ya awali

Tumia VS Code pamoja na Copilot na [seva ya kwanza ya TypeScript](../../01-first-server/solution/typescript/README.md)
iliyoundwa ndani ya nakala kamili ya hazina.

## Usanidi wa sasa wa Copilot

Tengeneza [seva ya kwanza ya TypeScript](../../01-first-server/solution/typescript/README.md).
Katika kipindi cha Copilot, endesha **MCP: Add Server**, chagua **Command (stdio)**,
na uweke `node` ikifuatiwa na njia kamili hadi iliyojengwa `build/index.js`.
Ipe jina `hello-mcp` na uchague **Global** > **Copilot Global**. Mwombe Copilot
itumie `add` zana yake na uangalie matokeo ya zana. Tazama [somo](../README.md)
kwa hatua zote.

## Mfano wa usanidi wa zamani

Usanidi ulio hapa chini ni mfano wa zamani unaodhibitiwa na kihariri kwa
Local harness. Maingizo yanayostahiki yanaweza kutumwa kwa Copilot, lakini
kidokezo cha ingizo mahususi cha Local katika mfano wa .NET hakiwezi. Tazama
[marejeleo ya usanidi](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
kabla ya kuitumia tena.

### mcp.json ya zamani inayodhibitiwa na kihariri

Hii hapa faili ya kutumia kama rejeleo, [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json). Nakili kwenye `.vscode` folda ndani ya nafasi ya kazi unayofungua katika VS Code.

Badilisha ingizo la seva inapohitajika ili lielekee kwenye seva yako, ikijumuisha amri kamili ya kuiendesha. Tumia njia kamili au `${workspaceFolder}`: njia ya jamaa kama `build/index.js` hufanya kazi tu wakati nafasi ya kazi uliyofungua ni folda ya seva yenyewe.

Katika faili ya mfano iliyorejelewa hapo juu, ingizo la seva linaonekana hivi. Inadhania kuwa ulifungua hazina hii kama nafasi ya kazi na inaanzisha seva ya TypeScript kutoka [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript), kwa hiyo jenga seva hiyo kwanza:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

<details>
<summary>Node.js</summary>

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

Huenda ukahitaji kuweka mzizi wa hazina ya GitHub, unaoweza kupatikana kutoka kwa amri, `git rev-parse --show-toplevel`.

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

Ingizo la node.js linalingana na kuendesha `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`. Ingizo la .NET pia hufanya kazi na `${workspaceFolder}` badala ya `${input:repository-root}` unapofungua hazina kama nafasi ya kazi.

- Badilisha ingizo hili la seva ili lilingane na mahali faili ya seva yako ilipo au mahitaji ya kuwasha seva yako, kutegemea muda wa utekelezaji na eneo la seva ulilochagua.

## Tumia vipengele katika seva ya zamani

- Bofya `play` ikoni, baada ya kuongeza *mcp.json* kwenye *.vscode* folda,

    Angalia ikoni ya zana ikibadilika na kuongeza idadi ya zana zinazopatikana. Ikoni ya zana iko juu kidogo ya sehemu ya gumzo katika GitHub Copilot.

## Endesha zana katika kiolesura cha zamani

- Andika kidokezo kwenye dirisha la gumzo kinacholingana na maelezo ya zana yako. Kwa mfano, ili kuanzisha zana `add` andika kitu kama "ongeza 3 kwa 20".

    Unapaswa kuona zana ikionyeshwa juu ya kisanduku cha maandishi ya gumzo, ikikuonyesha uchague kuiendesha kama kwenye picha hii:

    ![Kiolesura cha awali cha gumzo kikiomba idhini ya kuendesha zana ya kuongeza.](../../../../../translated_images/sw/vscode-agent.d5a0e0b897331060.webp)

    Kuchagua zana kunapaswa kutoa matokeo ya nambari "23" ikiwa kidokezo chako kilikuwa kama tulivyotaja hapo awali.

## Utatuzi wa matatizo

Ikiwa Copilot haiwezi kuanzisha seva, hakikisha seva imejengwa na kwamba
njia kamili iliyosanidiwa inaelekeza kwenye `build/index.js`.

## Jipime uelewa

Je, nini `${workspaceFolder}` kinarejelea katika mfano unaodhibitiwa na kihariri? Ni
folda uliyofungua katika VS Code, kwa hiyo njia ya seva lazima iwe ya jamaa na
folda. Usanidi asilia wa Copilot hutumia umbizo tofauti.

## Muhtasari

Usanidi wa sasa wa Copilot na usanidi wa zamani unaodhibitiwa na kihariri hutumia
miundo tofauti ya kusajili seva.

## Hatua inayofuata

Endelea na [usafirishaji wa stdio](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->