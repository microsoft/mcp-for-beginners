# C# calculator sa HTTP

Tinututukan ng araling ito ang [espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) gamit ang opisyal na C# SDK 2.4.1.

Gamitin ang [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15) at isang buong clone ng repository. Ang SDK ay isang hanay ng mga tool at
library para sa pagbuo ng software. Ibinabahagi ng automated test ang isang helper sa
Module 03, kaya hindi sapat ang pagkopya lamang sa direktoryong ito.

Isa ito sa mga opsyon sa [praktikal na aralin sa pagpapatupad](../../README.md),
tinatayang 60–120 minuto, hindi kasama ang pagse-set up at pag-download. Kumpletuhin muna ang
[unang server](../../../03-GettingStarted/01-first-server/README.md) aralin
at alamin kung paano magpatakbo ng .NET project.
Patatakbuhin mo ang calculator sa pamamagitan ng HTTP, tatawagin ang mga tool nito, at tutukuyin ang
mga karagdagang kontrol na kailangan para sa malayuang pag-access.

Hindi tulad ng isang server na inilunsad gamit ang karaniwang input/output (`stdio`), ang halimbawang ito
ay nakikinig nang lokal sa HTTP. Hindi awtomatikong ginagawang ligtas ng transportasyon ng network ang isang server
na ilantad nang malayuan.

Ang `src/Calculator` muling ginagamit ng proyekto ang mga kasangkapang pang-aritmetika ng naunang halimbawa
at nagdaragdag ng `next_five_prime_numbers`. Ginagamit nito ang `ModelContextProtocol.AspNetCore`
upang pangasiwaan ang mga kahilingan sa HTTP. Pribado ang pantulong nitong tagasuri kung prime ang numero sa halip na
ilantad bilang tool. Tumatanggap ang prime tool ng mga panimulang numero hanggang 1,000,000;
nagbabalik ng error ang tool para sa mas malalaking halaga. Nagsisimula sa 2 ang paghahanap para sa mga negatibong input.
Sinusuri ng bawat kahilingan ang hanggang 1,000 kandidato at sinusuportahan ang pagkansela, kaya
hindi maaaring magdulot ng walang-takdang paghahanap ang mga sukdulang input.

Ang [Aspire](https://aspire.dev/get-started/what-is-aspire/) na mga proyekto
nag-o-orchestrate sa lokal na server at nagbibigay ng dashboard. Hindi kinakailangan ang Aspire
para direktang patakbuhin ang calculator.

Nagbibigay-daan ang pagtuklas sa isang kliyente na malaman kung ano ang sinusuportahan ng server. Pinangangasiwaan ng SDK ang
pagtuklas at mga magkakahiwalay na kahilingan: dala ng bawat kahilingan ang mga detalye ng protocol at
ang kinakailangang HTTP `Mcp-Method`/`Mcp-Name` mga header. Ang header ay impormasyong
nakalakip sa isang kahilingan sa HTTP. Hindi nagtatatag ang kasalukuyang protocol ng isang
session sa antas ng koneksyon.

## Bumuo at magsagawa ng mga pagsubok nang walang Azure

Mula sa ugat ng repository:

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Sinusuri ng mga pagsubok ang aritmetika at gumagamit ng opisyal na SDK client sa loopback HTTP,
na nananatili sa iyong makina. Tinutukoy nito ang server, inililista at tinatawag ang bawat
tool, at sinusuri ang mga error at HTTP header. Sinusuri rin nito ang mga cache field, na
naglalarawan kung maaaring gamitin muli ng client ang isang resulta. Hindi inilalantad ng server ang
mga resource o prompt.

Inilulunsad ng suite `Calculator` direkta, pagkatapos ay sinisimulan ang Aspire AppHost at
inuulit ang mga pagsusuri sa pamamagitan ng nakatalagang HTTP address nito.

Kung gumagamit ka ng portable SDK, itakda `DOTNET_HOST_PATH` sa executable nito, `DOTNET_ROOT` sa direktoryo ng pag-install nito, at idagdag sa unahan ng direktoryong iyon ang `PATH`. Pinapatakbo ng mga child process ng Aspire ang `dotnet`; `DOTNET_ROOT` lamang ay hindi pumipili sa executable ng SDK. Huwag baguhin ang sa buong makina `PATH`.

Inaasahang buod:

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

Upang patakbuhin ang calculator nang walang Aspire, gamitin ang command na ito mula sa direktoryong ito:

```shell
dotnet run --project src/Calculator --launch-profile http
```

Ang default na address ay `http://127.0.0.1:5058/mcp`. Tumatanggap lamang ang server ng
mga naka-configure na lokal na pangalan at address ng Host. Isang `Origin` header ang tumutukoy sa
scheme, host, at port ng page na nagpasimula ng kahilingan sa browser. Maaaring hindi isama ng isang kahilingan
hindi isama ang `Origin`; kung ibibigay nito ang header na ito, dapat tumugma ito sa scheme ng kahilingan at
address. Isa itong lokal na demo na walang authentication. Bago ito i-deploy nang remote, magdagdag ng
awtorisasyon at
isang naaangkop na patakaran sa origin. Itakda ang `AllowedHosts` sa hostname ng iyong deployment
sa halip na `*`.

Panatilihing bukas ang terminal habang sumusubok at pindutin ang Ctrl+C upang ihinto ang server. Kung
abala ang port, ihinto ang ibang proseso o mag-configure ng ibang
loopback port, pagkatapos ay gamitin ang kaparehong port na iyon sa iyong client. Kung iniulat ng build
ng error sa SDK, tingnan `dotnet --list-sdks` ang kinakailangang SDK.

## Simulan ang server nang lokal

1. Sa isang terminal, pumunta sa `04-PracticalImplementation/samples/csharp` direktoryo.
1. Patakbuhin ang sumusunod na command upang simulan ang server:

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   Ang `http` profile ay hindi nangangailangan ng HTTPS certificate. Upang gamitin ang default na `https` profile sa halip, pagkatiwalaan muna ang .NET development certificate gamit ang `dotnet dev-certs https --trust`.

1. Buksan ang Aspire dashboard gamit ang link sa pag-login na naka-print sa terminal.
   Sa listahang **Resources** , tandaan ang URL ng endpoint ng `calc-mcp`. Ang port
   ay maaaring iba sa port ng standalone server.

   ![Screenshot ng Aspire dashboard na nagpapakita ng tumatakbong calculator at endpoint nito.](../../../../../translated_images/tl/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## Subukan ang Streamable HTTP gamit ang MCP Inspector

Gamitin ang [Node.js 26.14.0](https://nodejs.org/) at ang
[Inspector CLI na binuo mula sa source code](../../README.md#inspector-cli-setup). Habang
tumatakbo ang standalone calculator, magbukas ng pangalawang PowerShell terminal at itakda ang
`INSPECTOR_CLI` gaya ng inilalarawan sa setup na iyon, at patakbuhin:

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

Naglalaman ang listahan ng limang tool; ibinabalik ng prime call ang `[11,13,17,19,23]`.
Gamitin ang aktuwal na endpoint ng dashboard at idagdag ang `/mcp` kung sinusubukan ang Aspire
sa halip. Kung mabigo ang koneksyon, tiyaking tumatakbo ang server at ang
port ay tumutugma.

## Subukan gamit ang GitHub Copilot Chat sa VS Code

Habang tumatakbo ang standalone server, piliin ang Copilot harness sa VS Code.
Patakbuhin **Chat: Open Customizations**, piliin **MCP Servers**, pagkatapos ay **Add Server**.
Pumili ng HTTP server at ilagay ang `http://127.0.0.1:5058/mcp`. Piliin ang
workspace-root `.mcp.json` na destinasyon kapag inaalok, o **Global** >
**Copilot Global** para sa iyong personal na configuration.

Bilang alternatibo, idagdag ang entry na ito sa `mcpServers` object sa root ng workspace
`.mcp.json` o sa configuration ng iyong Copilot user. Panatilihin ang anumang umiiral na entry;
tingnan ang [sanggunian sa configuration](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
para sa mga lokasyon ng file at mga tagubilin sa pag-set up:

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

Ang mas lumang `.vscode/mcp.json` ay gumagamit ng pinamamahalaang-editor na `servers` na format para sa
Pagiging tugma sa lokal na kapaligiran; maaaring ipasa sa Copilot ang mga kwalipikadong depinisyon, ngunit
hindi direktang binabasa ng Copilot harness ang file na iyon.

Sa chat, hilingin ang “3 prime number pagkatapos ng 6780” at aprubahan ang pagtawag sa tool kung
sinenyasan. Tingnan ang mga ibinalik na value: limang prime number ang ibinabalik ng tool, kaya dapat piliin ng
assistant ang unang tatlo. Kung hindi available ang tool, tiyaking tumatakbo ang
server at tingnan ang status ng server sa **MCP Servers**.
Hindi sapat ang pagdaragdag lang ng configuration para makumpirmang gumagana ang pagtawag sa tool.
Maaari ka ring humiling ng pitong prime number pagkatapos ng 111, o magtanong kung paano pantay-pantay na paghahatian ng tatlong bata ang 24 na kendi, at tingnan kung aling mga tool ang ginagamit ng
assistant.

## Isaalang-alang ang deployment sa Azure

Hindi nagde-deploy sa Azure ang mga lokal na pagsubok o sumusubok ng mga live na tawag sa cloud. Ang pag-deploy
ay maaaring magdulot ng mga singil. I-configure ang awtorisasyon bago gawing pampublikong
maaabot ang demo na ito, at hiwalay na tiyakin ang paggana ng cloud.

Ang kalakip na `azure.yaml` ay naglalarawan ng deployment ng Azure Container Apps, ngunit
hindi nagbibigay ang lokal na sample ng malayuang pagpapatotoo o awtorisasyon.
Huwag itong ilathala nang ganoon o gamitin ang URL ng halimbawang deployment na para bang sa iyo ito. Sundin
ang [checklist para sa malayuang deployment](../../README.md#secure-a-remote-deployment),
i-configure at beripikahin ang mga kontrol sa pag-access, at ayusin ang paglilinis ng mga resource bago
maglaan ng mga resource.

## Ano ang susunod?

**Suriin:** Pinapahintulutan ba ng isang HTTP address ang tumatawag na gamitin ang mga tool na ito? Hindi.
Dinadala ng HTTP ang mga kahilingan; kailangan ding ang isang server na naa-access nang malayuan ay
patunayan ang pagkakakilanlan ng mga tumatawag at pahintulutan ang kanilang mga operasyon.

Ginagawang available ng HTTP server sa lokal na paraan ang mga arithmetic tool; hindi napoprotektahan ng HTTP lamang ang
mga ito para sa mga remote na user. Bumalik sa [pagsasanay sa aralin](../../README.md#exercise)
o magpatuloy sa [mga pinakamainam na kasanayan](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->