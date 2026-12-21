# C# skaičiuotuvas per HTTP

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) su oficialiu C# SDK 2.4.1.

Naudokite [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(vykdymo aplinką 10.0.15) ir visą saugyklos kopiją. SDK – tai įrankių ir
bibliotekų rinkinys programinei įrangai kurti. Automatizuotame teste naudojama pagalbinė priemonė su
03 moduliu, todėl vien šio katalogo nukopijuoti nepakanka.

Tai vienas iš variantų [praktinio įgyvendinimo pamokoje](../../README.md),
kuriai, neskaičiuojant sąrankos ir atsisiuntimų, numatyta 60–120 minučių. Pirmiausia užbaikite
[pirmojo serverio](../../../03-GettingStarted/01-first-server/README.md) pamoką
ir išmokite paleisti .NET projektą.
Paleisite skaičiuotuvą per HTTP, iškviesite jo įrankius ir nustatysite, kokių
papildomų valdiklių reikia nuotolinei prieigai.

Skirtingai nuo serverio, paleisto per standartinę įvestį/išvestį (`stdio`), šis pavyzdys
klausosi vietiniu HTTP adresu. Tinklo transportas savaime nereiškia, kad serverį
saugu pasiekti nuotoliniu būdu.

Šis `src/Calculator` projektas pakartotinai naudoja ankstesnio pavyzdžio aritmetinius įrankius
ir prideda `next_five_prime_numbers`. Jis naudoja `ModelContextProtocol.AspNetCore`
HTTP užklausoms apdoroti. Pirminių skaičių tikrinimo pagalbinė funkcija yra privati, o ne
pateikiama kaip įrankis. Pirminių skaičių įrankis priima pradines reikšmes iki 1 000 000;
didesnėms reikšmėms grąžinama įrankio klaida. Jei įvestis neigiama, paieška pradedama nuo 2.
Kiekvienoje užklausoje tikrinama ne daugiau kaip 1 000 skaičių; paiešką galima atšaukti, todėl
dėl itin didelių įvesčių paieška negali tęstis neribotai.

Aspire [Aspire](https://aspire.dev/get-started/what-is-aspire/) projektai
suderina vietinio serverio veikimą ir pateikia valdymo skydą. Norint tiesiogiai paleisti
skaičiuotuvą, Aspire nereikia.

Aptikimas leidžia klientui sužinoti, ką palaiko serveris. SDK pasirūpina
aptikimu ir atskiromis užklausomis: kiekvienoje užklausoje pateikiama protokolo informacija ir
reikalingos HTTP `Mcp-Method`/`Mcp-Name` antraštės. Antraštė – tai informacija,
pridedama prie HTTP užklausos. Dabartinis protokolas nenustato
visos jungties seanso.

## Kurkite ir testuokite nenaudodami Azure

Iš saugyklos šakninio katalogo paleiskite:

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Testai tikrina aritmetiką ir naudoja oficialų SDK klientą per grįžtamojo ryšio HTTP,
kuris veikia jūsų kompiuteryje. Jie aptinka serverį, išvardija ir iškviečia visus
įrankius, tikrina klaidas ir HTTP antraštes. Taip pat tikrina talpyklos laukus,
kurie nurodo, ar klientas gali pakartotinai naudoti rezultatą. Serveris nepateikia
išteklių ar raginimų.

Testų rinkinys paleidžia `Calculator` tiesiogiai, tada paleidžia Aspire AppHost ir
pakartoja patikras per jam priskirtą HTTP adresą.

Jei naudojate perkeliamą SDK, nustatykite `DOTNET_HOST_PATH` kaip jo vykdomąjį failą, `DOTNET_ROOT` kaip jo diegimo katalogą ir įtraukite tą katalogą į dabartinio proceso `PATH`kintamąjį. Aspire antriniai procesai iškviečia `dotnet`; `DOTNET_ROOT` vien šio nustatymo nepakanka SDK vykdomajam failui pasirinkti. Nekeiskite visos sistemos `PATH`.

Tikėtina suvestinė:

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

Norėdami paleisti tik skaičiuotuvą be Aspire, šiame kataloge naudokite šią komandą:

```shell
dotnet run --project src/Calculator --launch-profile http
```

Numatytasis adresas yra `http://127.0.0.1:5058/mcp`. Serveris priima tik
sukonfigūruotus vietinius Host vardus ir adresus. Antraštė `Origin` nurodo
užklausą inicijavusio puslapio schemą, pagrindinį kompiuterį ir prievadą. Užklausoje
gali nebūti `Origin`; jei ji pateikiama, ji turi atitikti užklausos schemą ir
adresą. Tai vietinė demonstracinė versija be autentifikavimo. Prieš diegdami nuotoliniu būdu, pridėkite
autorizavimą ir
tinkamą šaltinių politiką. Nustatykite `AllowedHosts` savo diegimo pagrindinio kompiuterio vardą,
o ne `*`.

Testuodami palikite terminalą atidarytą, o norėdami sustabdyti serverį paspauskite Ctrl+C. Jei
prievadas užimtas, sustabdykite kitą procesą arba nustatykite kitą
grįžtamojo ryšio prievadą, tada kliente naudokite tą patį prievadą. Jei kuriant projektą rodoma
SDK klaida, patikrinkite `dotnet --list-sdks` ar naudojamas reikiamas SDK.

## Paleiskite serverį vietoje

1. Terminale pereikite į katalogą `04-PracticalImplementation/samples/csharp` .
1. Paleiskite serverį šia komanda:

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   Šiam `http` profiliui nereikia HTTPS sertifikato. Jei norite naudoti numatytąjį `https` profilį, pirmiausia patikėkite .NET kūrimo sertifikatu naudodami `dotnet dev-certs https --trust`.

1. Atidarykite Aspire valdymo skydą naudodami terminale pateiktą prisijungimo nuorodą.
   Sąraše **Ištekliai** užsirašykite `calc-mcp`galinio punkto URL. Prievadas
   gali skirtis nuo atskiro serverio prievado.

   ![Aspire valdymo skydo ekrano kopija, kurioje matomas veikiantis skaičiuotuvas ir jo galinis punktas.](../../../../../translated_images/lt/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## Išbandykite Streamable HTTP su MCP Inspector

Naudokite [Node.js 26.14.0](https://nodejs.org/) ir
[iš šaltinio sukurtą Inspector CLI](../../README.md#inspector-cli-setup). Kai
veikia atskiras skaičiuotuvas, atidarykite antrą PowerShell terminalą, nustatykite
`INSPECTOR_CLI` kaip aprašyta sąrankos instrukcijose, ir paleiskite:

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

Sąraše yra penki įrankiai; iškvietus pirminių skaičių įrankį grąžinama `[11,13,17,19,23]`.
Naudokite tikrąjį valdymo skydo galinio punkto adresą ir pridėkite `/mcp` jei bandote Aspire.
Jei nepavyksta prisijungti, patikrinkite, ar serveris veikia ir ar sutampa
prievadas.

## Išbandykite su GitHub Copilot Chat programoje VS Code

Veikiant atskiram serveriui, programoje VS Code pasirinkite Copilot aplinką.
Paleiskite **Chat: Open Customizations**, pasirinkite **MCP Servers**, tada **Add Server**.
Pasirinkite HTTP serverį ir įveskite `http://127.0.0.1:5058/mcp`. Jei siūloma, pasirinkite
darbo srities šakninį `.mcp.json` konfigūracijos vietą arba **Global** >
**Copilot Global** asmeninei konfigūracijai.

Arba įtraukite šį įrašą į `mcpServers` objektą darbo srities šakniniame kataloge esančiame faile
`.mcp.json` arba į Copilot naudotojo konfigūraciją. Išsaugokite visus esamus įrašus;
žr. [konfigūracijos nuorodą](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
kurioje nurodytos failų vietos ir sąrankos instrukcijos:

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

Senesnis `.vscode/mcp.json` naudoja redaktoriaus valdomą `servers` formatą, skirtą
suderinamumui su vietinėmis aplinkomis; tinkamos apibrėžtys gali būti perduotos Copilot, tačiau
Copilot aplinka šio failo tiesiogiai neskaito.

Pokalbyje paprašykite „3 pirminių skaičių po 6780“ ir, jei būsite paraginti, patvirtinkite įrankio iškvietimą.
Patikrinkite grąžintas reikšmes: įrankis pateikia penkis pirminius skaičius, todėl
asistentas turi pasirinkti pirmuosius tris. Jei įrankis nepasiekiamas, patikrinkite,
ar serveris veikia, ir peržiūrėkite serverio būseną skiltyje **MCP Servers**.
Vien konfigūracijos pridėjimas nepatvirtina, kad įrankio iškvietimas veikia.
Taip pat galite paprašyti septynių pirminių skaičių po 111 arba paklausti, kaip po lygiai padalyti 24 saldainius
trims vaikams, ir patikrinti, kuriuos įrankius naudoja asistentas.

## Apsvarstykite diegimą Azure aplinkoje

Vietiniai testai nediegia programos Azure aplinkoje ir neatlieka tiesioginių debesijos užklausų. Diegimas
gali kainuoti. Prieš padarydami šią demonstracinę versiją viešai
pasiekiamą, nustatykite autorizavimą ir atskirai patikrinkite veikimą debesijoje.

Pridedamame faile `azure.yaml` aprašytas diegimas Azure Container Apps aplinkoje, tačiau
vietiniame pavyzdyje nėra nuotolinio autentifikavimo ar autorizavimo.
Neskelbkite jo tokio, koks yra, ir nenaudokite pavyzdinio diegimo URL kaip savo. Vadovaukitės
nuotolinio diegimo [kontroliniu sąrašu,](../../README.md#secure-a-remote-deployment),
sukonfigūruokite ir patikrinkite prieigos valdiklius, taip pat suplanuokite išteklių išvalymą prieš
juos sukurdami.

## Kas toliau?

**Patikrinkite::** Ar HTTP adresas suteikia skambinančiajam teisę naudoti šiuos įrankius? Ne.
HTTP perduoda užklausas; nuotoliniu būdu pasiekiamam serveriui taip pat reikia
autentifikuoti skambinančiuosius ir autorizuoti jų operacijas.

HTTP serveris vietoje pateikia aritmetinius įrankius; vien HTTP neužtikrina jų saugumo
nuotoliniams naudotojams. Grįžkite prie [pamokos užduoties](../../README.md#exercise)
arba tęskite skaityti [geriausią praktiką.](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->