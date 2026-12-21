# C# kikokotoo kupitia HTTP

Somo hili linalenga [vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) kwa kutumia C rasmi# SDK 2.4.1.

Tumia [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(mazingira ya utekelezaji 10.0.15) na nakala kamili ya hazina. SDK ni seti ya zana na
maktaba za kuunda programu. Jaribio la kiotomatiki linashiriki kisaidizi na
Moduli 03, kwa hivyo kunakili saraka hii pekee hakutoshi.

Hili ni chaguo mojawapo katika [somo la utekelezaji wa vitendo](../../README.md),
linalokadiriwa kuchukua dakika 60–120 bila kujumuisha usanidi na upakuaji. Kwanza kamilisha
[seva ya kwanza](../../../03-GettingStarted/01-first-server/README.md) somo
na ujifunze jinsi ya kuendesha mradi wa .NET.
Utaendesha kikokotoo kupitia HTTP, kuita zana zake, na kutambua
vidhibiti vya ziada vinavyohitajika kwa ufikiaji wa mbali.

Tofauti na seva iliyozinduliwa kupitia ingizo la kawaida/matokeo ya kawaida (`stdio`), mfano huu
husikiliza ndani ya nchi kupitia HTTP. Usafirishaji wa mtandao wenyewe haumfanyi seva kuwa
salama kufichuliwa kwa ufikiaji wa mbali.

Mradi `src/Calculator` hutumia tena zana za hesabu za sampuli ya awali
na kuongeza `next_five_prime_numbers`. Unatumia `ModelContextProtocol.AspNetCore`
kushughulikia maombi ya HTTP. Kazi yake saidizi ya kuangalia namba tasa ni ya faragha badala ya
kuwekwa wazi kama zana. Zana ya namba tasa hupokea namba za kuanzia hadi 1,000,000;
thamani kubwa zaidi husababisha hitilafu ya zana. Ingizo hasi huanza utafutaji kuanzia 2.
Kila ombi hukagua wagombea wasiozidi 1,000 na huruhusu kughairiwa, kwa hivyo
ingizo kali kupita kiasi haliwezi kusababisha utafutaji usio na kikomo.

Hii [Aspire](https://aspire.dev/get-started/what-is-aspire/) miradi
huratibu seva ya ndani na kutoa dashibodi. Aspire haihitajiki
ili kuendesha kikokotoo moja kwa moja.

Ugunduzi humwezesha mteja kujua seva inaunga mkono nini. SDK hushughulikia
ugunduzi na maombi huru: kila ombi hubeba maelezo ya itifaki na
HTTP zinazohitajika `Mcp-Method`/`Mcp-Name` vichwa. Kichwa ni taarifa
iliyowekwa kwenye ombi la HTTP. Itifaki ya sasa haianzishi kipindi cha
kiwango cha muunganisho.

## Jenga na ujaribu bila Azure

Kutoka kwenye mzizi wa hazina:

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Majaribio hukagua hesabu na hutumia mteja rasmi wa SDK kupitia HTTP ya loopback,
inayobaki kwenye mashine yako. Hutambua seva, huorodhesha na kuita kila
zana, na hukagua makosa na vichwa vya HTTP. Pia hukagua sehemu za akiba, ambazo
hueleza kama mteja anaweza kutumia tena matokeo. Seva haionyeshi
rasilimali au vidokezo.

Kifurushi cha majaribio huzinduliwa `Calculator` moja kwa moja, kisha huanzisha Aspire AppHost na
kurudia ukaguzi kupitia anwani yake ya HTTP iliyopewa.

Ikiwa unatumia SDK inayobebeka, weka `DOTNET_HOST_PATH` iwe njia ya faili yake inayotekelezeka, `DOTNET_ROOT` kwenye saraka yake ya usakinishaji, na uongeze saraka hiyo mwanzoni mwa mazingira ya mchakato wa sasa kupitia `PATH`. Michakato tanzu ya Aspire huendesha `dotnet`; `DOTNET_ROOT` peke yake haichagui programu inayotekelezeka ya SDK. Usifanye mabadiliko ya kiwango cha mashine kwa `PATH`.

Muhtasari unaotarajiwa:

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

Ili kuendesha kikokotoo pekee bila Aspire, tumia amri hii kutoka kwenye saraka hii:

```shell
dotnet run --project src/Calculator --launch-profile http
```

Anwani chaguomsingi ni `http://127.0.0.1:5058/mcp`. Seva hukubali tu
majina na anwani za Host za ndani zilizosanidiwa. Kichwa cha `Origin` hutambua
scheme, hosti na mlango wa ukurasa ulioanzisha ombi la kivinjari. Ombi
linaweza kuacha `Origin`; likitoa moja, lazima ilingane na scheme ya ombi na
anwani. Hili ni onyesho la ndani lisilothibitishwa. Kabla ya kusambaza kwa mbali, ongeza
uidhinishaji na
sera inayofaa ya asili. Weka `AllowedHosts` iwe jina la mpangishaji wa usambazaji wako
badala ya `*`.

Acha terminali ikiwa wazi wakati wa majaribio na ubonyeze Ctrl+C ili kusimamisha seva. Ikiwa
mlango unatumika, simamisha mchakato mwingine au sanidi mlango tofauti wa
loopback, kisha utumie mlango huo huo katika mteja wako. Ikiwa ujenzi utaripoti
hitilafu ya SDK, angalia `dotnet --list-sdks` ili kupata SDK inayohitajika.

## Anzisha seva kikanda

1. Katika terminali, nenda kwenye `04-PracticalImplementation/samples/csharp` saraka.
1. Tekeleza amri ifuatayo ili kuanzisha seva:

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   Wasifu wa `http` hauhitaji cheti cha HTTPS. Ili kutumia wasifu chaguomsingi `https` badala yake, amini cheti cha uendelezaji cha .NET kwanza kwa kutumia `dotnet dev-certs https --trust`.

1. Fungua dashibodi ya Aspire kwa kutumia kiungo cha kuingia kilichochapishwa kwenye terminali.
   Katika orodha ya **Rasilimali** , zingatia URL ya endpoint ya `calc-mcp`. Bandari
   inaweza kutofautiana na bandari ya seva inayojitegemea.

   ![Picha ya skrini ya dashibodi ya Aspire inayoonyesha kikokotoo kinachofanya kazi na endpoint yake.](../../../../../translated_images/sw/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## Jaribu Streamable HTTP na MCP Inspector

Tumia [Node.js 26.14.0](https://nodejs.org/) na
[CLI ya Inspector iliyojengwa kutoka kwenye msimbo chanzo](../../README.md#inspector-cli-setup). Wakati
kikokotozi cha kujitegemea kikiendelea kufanya kazi, fungua terminali ya pili ya PowerShell na uweke
`INSPECTOR_CLI` kama ilivyoelezwa katika usanidi huo, kisha utekeleze:

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

Orodha ina zana tano; mwito wa prime hurejesha `[11,13,17,19,23]`.
Tumia endpoint halisi ya dashibodi na uongeze `/mcp` ikiwa unajaribu Aspire
badala yake. Muunganisho ukishindwa, hakikisha seva inaendelea kufanya kazi na kwamba
nambari ya mlango inalingana.

## Jaribu GitHub Copilot Chat katika VS Code

Seva ya kujitegemea ikiwa inaendelea, chagua kiunzi cha Copilot katika VS Code.
Endesha **Gumzo: Fungua Marekebisho**, chagua **Seva za MCP**, kisha **Ongeza Seva**.
Chagua seva ya HTTP na uweke `http://127.0.0.1:5058/mcp`. Chagua
workspace-root `.mcp.json` lengwa panapotolewa, au **Kimataifa** >
**Copilot ya Kimataifa** kwa usanidi wako binafsi.

Vinginevyo, ongeza ingizo hili kwenye `mcpServers` object ya mzizi wa workspace
`.mcp.json` au kwenye usanidi wa mtumiaji wako wa Copilot. Hifadhi maingizo yoyote yaliyopo;
tazama [marejeleo ya usanidi](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
kwa maeneo ya faili na hatua za usanidi:

```json
{
  "mcpServers": {
    "calc-mcp": {
      "type": "http",
      "url": "http://127.0.0.1:5058/mcp",
      "tools": ["*"]
    }
  }
}
```

Ya zamani `.vscode/mcp.json` hutumia inayosimamiwa na kihariri `servers` umbizo la
Uoanifu wa ndani; ufafanuzi unaostahiki unaweza kutumwa kwa Copilot, lakini
harness ya Copilot haisomi faili hiyo moja kwa moja.

Kwenye gumzo, omba “namba 3 za kwanza baada ya 6780” na uidhinishe mwito wa zana ikiwa
utaombwa. Kagua thamani zilizorejeshwa: zana hurejesha namba tano za kwanza, kwa hivyo
msaidizi lazima achague tatu za kwanza. Ikiwa zana haipatikani, hakikisha
seva inafanya kazi na ukague hali ya seva katika **MCP Servers**.
Kuongeza usanidi pekee hakuthibitishi kuwa mwito wa zana unafanya kazi.
Unaweza pia kuomba namba saba za kwanza baada ya 111, au kuuliza jinsi ya kugawa peremende 24
kwa usawa kati ya watoto watatu, na ukague zana ambazo msaidizi anatumia.

## Zingatia uwekaji wa Azure

Majaribio ya ndani hayapeleki programu kwenye Azure wala hayajaribu maombi ya moja kwa moja ya huduma za wingu. Uwekaji
unaweza kusababisha gharama. Sanidi uidhinishaji kabla ya kufanya onyesho hili lifikiwe na umma
na uthibitishe tabia ya wingu kivyake.

Kilichojumuishwa `azure.yaml` kinaeleza uwekaji wa Azure Container Apps, lakini
sampuli ya ndani haitoi uthibitishaji wala uidhinishaji wa mbali.
Usiichapishe jinsi ilivyo wala kutumia URL ya mfano ya uwekaji kana kwamba ni yako. Fuata
orodha ya [ukaguzi wa uwekaji wa mbali](../../README.md#secure-a-remote-deployment),
sanidi na uthibitishe vidhibiti vya ufikiaji, na panga usafishaji wa rasilimali kabla ya
utoaji wa rasilimali.

## Nini kinachofuata?

**Angalia:** Je, anwani ya HTTP inampa mpigaji ruhusa ya kutumia zana hizi? Hapana.
HTTP hubeba maombi; seva inayoweza kufikiwa kwa mbali pia inahitaji
kuwathibitisha wapigaji na kuidhinisha shughuli zao.

Seva ya HTTP hutoa zana za hesabu kwa matumizi ya ndani; HTTP pekee hailindi
kwa watumiaji wa mbali. Rudi kwenye [zoezi la somo](../../README.md#exercise)
au endelea kwenye [mbinu bora](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->