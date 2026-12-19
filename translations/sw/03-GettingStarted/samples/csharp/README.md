# Huduma ya MCP ya Kikokotoo Rahisi

Somo hili linalenga [vipimo vya MCP vya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) pamoja na rasmi ya C# SDK 2.4.1.

Huduma hii hutoa shughuli za msingi za kikokotoo kupitia Itifaki ya Muktadha wa Modeli (MCP). Imeundwa kama mfano rahisi kwa wanaoanza kujifunza kuhusu utekelezaji wa MCP.

Kwa maelezo zaidi, angalia [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

## Utakachojifunza

Unganisha mwenyeji na kikokotoo cha ndani na ukague matokeo ya zana.

## Masharti ya awali na majaribio ya kiotomatiki

Tumia [SDK ya .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (muda wa utekelezaji 10.0.15). Kutoka kwenye nakala kamili ya hazina, fuata [maelekezo ya majaribio ya .NET](../../tests/dotnet/README.md) ili kuunda sampuli na kuendesha majaribio ya kitengo cha hesabu pamoja na jaribio kali la `2026-07-28` stdio.
Kagua [somo la seva ya kwanza](../../01-first-server/README.md).

SDK hushughulikia ugunduzi, metadata ya kila ombi, na vifungashio vya matokeo. Jaribio la stdio huita kila zana na kuthibitisha kwamba kugawa kwa sifuri hurudisha hitilafu ya zana.

## Vipengele

Huduma hii ya kikokotoo inatoa uwezo ufuatao:

1. **Shughuli za Msingi za Hesabu**:
   - Jumlisha nambari mbili
   - Toa nambari moja kutoka kwa nyingine
   - Zidisha nambari mbili
   - Gawanya nambari moja kwa nyingine (pamoja na ukaguzi wa kugawa kwa sifuri)

## Usanidi

Kwa kipindi kipya cha Copilot, fuata [somo la VS Code](../../04-vscode/README.md)
ili kuongeza seva ya **Amri (stdio)** . Tumia `dotnet run --project` ikifuatiwa na
njia kamili ya `03-GettingStarted/samples/csharp/src/calculator.csproj`
katika nakala yako ya hazina. Weka njia hiyo ndani ya alama za kunukuu ikiwa ina nafasi.

Usanidi ufuatao unaodhibitiwa na kihariri ni wa
harness ya zamani ya Local. Kidokezo chake cha ingizo hakiwezi kutumwa kwa Copilot. Tazama
[marejeleo ya usanidi](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
kabla ya kuutumia tena.

1. **Sanidi seva ya zamani ya MCP**:
   - Fungua nafasi yako ya kazi katika VS Code.
   - Unda faili ya `.vscode/mcp.json` katika folda ya nafasi yako ya kazi ili kusanidi seva za MCP. Mfano wa usanidi:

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

   - Utaombwa uweke mzizi wa hazina ya GitHub, ambao unaweza kupatikana kwa amri ya `git rev-parse --show-toplevel`.

## Kutumia Huduma

Huduma hii hutoa vituo vifuatavyo vya API kupitia itifaki ya MCP:

- `add(numberA, numberB)`: Jumlisha nambari mbili
- `subtract(numberA, numberB)`: Toa nambari ya pili kutoka kwa ya kwanza
- `multiply(numberA, numberB)`: Zidisha nambari mbili
- `divide(numberA, numberB)`: Gawanya nambari ya kwanza kwa ya pili (kwa ukaguzi wa sifuri)
- `is_prime(number)`: Angalia ikiwa nambari ni nambari ya msingi

## Jaribu kwa kutumia Github Copilot Chat katika VS Code

1. Jaribu kutuma ombi kwa huduma kwa kutumia itifaki ya MCP. Kwa mfano, unaweza kuuliza:
   - "Jumlisha 5 na 3"
   - "Toa 10 kutoka kwa 4"
   - "Zidisha 6 na 7"
   - "Gawanya 8 kwa 2"
   - "Je, 37854 ni nambari ya msingi?"
2. Chagua zana za seva ya kikokotoo iliyosanidiwa katika Copilot. Kagua
   maelezo ya mwito wa zana na matokeo ili kuthibitisha kwamba zana iliendeshwa.


## Toleo Lililowekwa Kwenye Kontena

Suluhisho lililotangulia ni zuri unapokuwa na SDK ya .NET iliyosakinishwa na vitegemezi vyote vimewekwa. Hata hivyo, ikiwa ungependa kushiriki suluhisho au kuliendesha katika mazingira tofauti, unaweza kutumia toleo lililowekwa kwenye kontena.

1. Anzisha Docker na uhakikishe kuwa inaendeshwa.
1. Kutoka kwenye terminal, nenda kwenye folda `03-GettingStarted\samples\csharp\src` 
1. Ili kuunda taswira ya Docker ya ndani kwa huduma ya kikokotoo, endesha:
   ```bash
   docker build -t mcp-calculator .
   ``` 

Kuchapisha taswira ni hiari na kunahitaji sajili na ruhusa zinazofaa.
Mfano wa ndani hauhitaji kupakia.

## Tumia Toleo la Docker lenye usanidi wa zamani

Ifuatayo `servers` na `envFile` mfano unasimamiwa na kihariri na si usanidi wa
asili wa Copilot. Kwa kipindi kipya cha Copilot, ongeza amri ya
`docker run --rm -i mcp-calculator` ukitumia **MCP: Ongeza Seva** badala yake.

1. Katika faili ya `.vscode/mcp.json` , badilisha usanidi wa seva kwa huu ufuatao:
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
   Alama ya `--rm` huondoa kontena baada ya kusimama, na `-i` huweka
   ingizo sanifu wazi kwa ajili ya ujumbe wa MCP. Hoja ya mwisho ni taswira ya ndani.

## Jaribu Toleo la Docker

Katika usanidi wa zamani unaosimamiwa na kihariri, anzisha seva kwa kutumia kitendo chake cha
**Anzisha** . Katika kipindi cha Copilot, tumia amri iliyosanidiwa badala yake.
Kisha iombe kikokotoo kifanye operesheni na ukague matokeo ya zana.

## Utatuzi wa Matatizo

Ikiwa seva haitaanza, angalia njia ya mradi na SDK ya .NET iliyochaguliwa.
Kwa chaguo la kontena, thibitisha kuwa Docker inaendeshwa na taswira ya ndani
iliundwa kwa mafanikio.

## Kagua uelewa wako

Kwa nini amri ya Docker hutumia `-i`? Huweka ingizo sanifu wazi kwa ajili ya
ujumbe.

## Muhtasari

Kikokotoo cha ndani hutoa zana za hesabu na ukaguzi wa nambari za msingi kupitia stdio.

## Hatua inayofuata

Endelea na [mteja wako wa kwanza](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->