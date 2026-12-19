# Mifano ya wateja huru wa MCP

Somo hili linahusu [vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Mifano hii huru inakamilisha [mafunzo ya mteja](./README.md).
Chagua lugha moja ili kuona jinsi mteja anavyogundua seva na kuita zana zake.
Mifano hii haitoi shughuli zinazofanana zote.

## Utakayojifunza

Tambua usafirishaji, anzisha mteja, na ukague matokeo ya zana zake.

## Mahitaji ya awali

Kamilisha [seva ya kwanza](../01-first-server/README.md) na
[mteja wa kwanza](./README.md) masomo. Sakinisha mazingira ya utekelezaji wa lugha na
vitegemezi vilivyoorodheshwa kwa mfano utakaochagua. Java inaunganishwa na seva ambayo tayari
inaendesha; mifano mingine inaanzisha seva zake kupitia ingizo sanifu na
matokeo (stdio).

## Wateja wanaopatikana

### 1. Mteja wa Java (`client_example_java.java`)

- **Usafirishaji**: HTTP inayoweza kutiririshwa
- **Seva lengwa**: `http://127.0.0.1:8080/mcp`
- **Vipengele**:
  - Ugunduzi wa kisasa na uwezo wa seva
  - Kuorodhesha zana
  - Shughuli za kikokotoo (jumlisha, toa, zidisha, gawanya, usaidizi)
  - Huchapisha matokeo ya zana

**Kuendesha:**

Faili hutangaza `SDKClient` na hutumia SDK rasmi ya kisasa ya Java 2.2.0.
Anzisha seva ya kwanza ya Java, kisha unda programu kutoka nakala hii huru kwa Java 25
na Maven 3.9.16 kutoka saraka hii. Mfano huu wa PowerShell hutumia saraka ya muda ya
matokeo bila kubadilisha msimbo chanzo wa suluhisho:

```powershell
mvn -B -ntp -f solution/java/pom.xml dependency:build-classpath "-Dmdep.outputFile=target/classpath.txt"
$classpath = Get-Content solution/java/target/classpath.txt -Raw
$output = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item $output -ItemType Directory | Out-Null
Copy-Item client_example_java.java "$output/SDKClient.java"
javac -cp $classpath -d $output "$output/SDKClient.java"
java -cp "$output$([System.IO.Path]::PathSeparator)$classpath" com.microsoft.mcp.sample.client.SDKClient
```

Ondoa saraka hiyo maalum ya muda ukimaliza.
Matokeo yanajumuisha zana zinazopatikana na matokeo ya shughuli za
kikokotoo na zana ya usaidizi.

### 2. C# Mteja (`client_example_csharp.cs`)

- **Usafirishaji**: Stdio (Ingizo Sanifu/Matokeo)
- **Seva lengwa**: Seva ya kwanza ya .NET iliyokusanywa, iliyoanzishwa kwa `dotnet`
- **Vipengele**:
  - Kuanzisha seva kiotomatiki kupitia usafirishaji wa stdio
  - Kuorodhesha zana
  - Zana ya `add` zana (SDK ya C# huchapisha mbinu hiyo `Add` kama `add`)
  - Utoaji wa matokeo ya maandishi kutoka `CallToolResult`

**Kuendesha:** tumia .NET SDK 10.0.404. Kutoka saraka hii, tengeneza seva,
kisha unda mradi wa koni karibu na mfano huu:

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

Orodha ya zana na `Add 5 + 3 = Sum 8` zinaonekana kwenye matokeo.
Chagua saraka mpya `csharp-example` ili usifute faili zilizopo.

### 3. Mteja wa TypeScript (`client_example_typescript.ts`)

- **Usafirishaji**: Stdio (Ingizo Sanifu/Matokeo)
- **Seva lengwa**: Seva ya TypeScript kutoka `01-first-server/solution/typescript`
- **Vipengele**:
  - Kuorodhesha zana na zana ya `add` zana
  - Kuorodhesha na kusoma violezo vya rasilimali `greeting://World`
  - Kuorodhesha vidokezi na kidokezi cha `review-code` kidokezi
  - Hufunga muunganisho ili mchakato ukome

**Kuendesha:** kwa Node.js 26.14.0, mteja huanzisha seva kwa kutumia
`node build/index.js`, kwa hivyo iendeshe kutoka mradi wa TypeScript wa seva ya kwanza.
Hakikisha kuwa `src/client_example_typescript.ts` haipo kabla ya kunakili:

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

Matokeo yanajumuisha `Add 5 + 3 = 8`, rasilimali ya salamu na kidokezi cha ukaguzi.
Nakala inabaki kwenye saraka ya mradi wa `src` seva ya kwanza.

### 4. Mteja wa Python (`client_example_python.py`)

- **Usafirishaji**: Stdio (Ingizo Sanifu/Matokeo)  
- **Seva lengwa**: Seva ya Python kutoka `01-first-server/solution/python`
- **Vipengele**:
  - Muundo wa/async/await kwa shughuli
  - Ugunduzi wa zana na zana za `add` na `subtract` zana
  - Kuorodhesha na kusoma violezo vya rasilimali `greeting://World`

**Kuendesha:** kutoka saraka hii, tumia CPython 3.13.17 na mazingira pepe
yenye SDK ya MCP ya Python iliyosakinishwa. Tazama
[mwongozo wa seva ya kwanza ya Python](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

Matokeo yanaorodhesha zana, matokeo ya kujumlisha na kutoa, na salamu.
Uwakilishaji halisi wa matokeo yaliyopangwa hutegemea SDK.

## Tofauti Muhimu Kati ya Utekelezaji

| Lugha | Usafirishaji | Uanzishaji wa seva | Utekelezaji | SDK |
| --- | --- | --- | --- | --- |
| Java | HTTP inayoweza kutiririshwa | Ya nje | Sawazishi | SDK ya MCP ya Java |
| C# | Stdio | Otomatiki | Asinkroni/await | SDK ya MCP ya .NET |
| TypeScript | Stdio | Otomatiki | Asinkroni/await | SDK ya MCP ya Node |
| Python | Stdio | Otomatiki | AsyncIO | SDK ya MCP ya Python |

## Pima uelewa wako

Ni mfano upi unaohitaji seva ianzishwe kando? Mteja wa Java; wateja wa stdio
huanzisha seva zao wenyewe.

## Muhtasari

Wateja hawa wanaonyesha ugunduzi na miito ya zana kwa kutumia HTTP au stdio.

## Nini kinafuata

Endelea kwenye [somo la mteja wa LLM](../03-llm-client/README.md).

## Utatuzi wa matatizo

### Matatizo ya Kawaida

1. **Muunganisho umekataliwa**: Kwa Java, kagua seva na sehemu ya mwisho.
2. **Moduli haijapatikana**: Sakinisha SDK ya MCP inayohitajika kwa lugha yako
3. **Ruhusa imekataliwa**: Kagua ruhusa za faili kwa usafirishaji wa stdio
4. **Zana haijapatikana**: Thibitisha kuwa seva inatekeleza zana zinazotarajiwa

### Vidokezo vya Utatuzi

1. **Washa uandishi wa kumbukumbu wa kina** kwenye SDK yako ya MCP
2. **Kagua kumbukumbu za seva** ili kuona ujumbe wa hitilafu
3. **Thibitisha kuwa majina na saini za zana** zinalingana kati ya mteja na seva
4. **Jaribu kwa kutumia MCP Inspector** kwanza ili kuthibitisha utendaji wa seva

## Nyaraka Zinazohusiana

- [Mafunzo Makuu ya Mteja](./README.md)
- [Mifano ya Seva ya MCP](../01-first-server/README.md)
- [MCP yenye Muunganisho wa LLM](../03-llm-client/README.md)
- [Nyaraka Rasmi za MCP](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->