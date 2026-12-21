# C# kalkulačka přes HTTP

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) s oficiálním C# SDK 2.4.1.

Použijte [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(běhové prostředí 10.0.15) a úplnou kopii repozitáře. SDK je sada nástrojů a
knihoven pro vytváření softwaru. Automatizovaný test sdílí pomocnou funkci s
Module 03, takže zkopírovat pouze tento adresář nestačí.

Toto je jedna z možností v [lekci praktické implementace](../../README.md),
s odhadovanou délkou 60–120 minut bez započítání nastavení a stahování. Nejprve dokončete
[první server](../../../03-GettingStarted/01-first-server/README.md) lekci
a naučte se spouštět projekt .NET.
Kalkulačku spustíte přes HTTP, zavoláte její nástroje a určíte
další ovládací prvky potřebné pro vzdálený přístup.

Na rozdíl od serveru spuštěného přes standardní vstup/výstup (`stdio`), tento příklad
naslouchá lokálně přes HTTP. Síťový přenos sám o sobě neznamená, že je server
bezpečné vzdáleně zpřístupnit.

Tento `src/Calculator` projekt znovu využívá aritmetické nástroje z předchozí ukázky
a přidává `next_five_prime_numbers`. Používá `ModelContextProtocol.AspNetCore`
ke zpracování požadavků HTTP. Jeho pomocná funkce pro kontrolu prvočísel je soukromá, nikoli
zpřístupněná jako nástroj. Nástroj pro prvočísla přijímá počáteční čísla až do 1 000 000;
u větších hodnot vrací chybu nástroje. U záporných vstupů začíná hledání na 2.
Každý požadavek kontroluje nejvýše 1 000 kandidátů a podporuje zrušení, takže
ani extrémní vstupy nemohou způsobit neomezené hledání.

Tyto [Aspire](https://aspire.dev/get-started/what-is-aspire/) projekty
řídí místní server a poskytují řídicí panel. Aspire není nutný
ke spuštění kalkulačky přímo.

Zjišťování umožňuje klientovi zjistit, co server podporuje. SDK zajišťuje
zjišťování a nezávislé požadavky: každý požadavek obsahuje podrobnosti o protokolu a
požadované HTTP `Mcp-Method`/`Mcp-Name` hlavičky. Hlavička je informace
připojená k požadavku HTTP. Současný protokol nevytváří relaci na úrovni
připojení.

## Sestavujte a testujte bez Azure

Z kořenového adresáře úložiště:

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Testy ověřují aritmetiku a používají oficiálního klienta SDK přes HTTP na loopbacku,
který zůstává na vašem počítači. Testy vyhledají server, vypíší a zavolají každý
nástroj a ověří chyby a hlavičky HTTP. Kontrolují také pole mezipaměti, která
popisují, zda může klient výsledek znovu použít. Server nezpřístupňuje
zdroje ani prompty.

Testovací sada spustí `Calculator` přímo, poté spustí Aspire AppHost a
zopakuje kontroly na přidělené HTTP adrese.

Pokud používáte přenosnou sadu SDK, nastavte `DOTNET_HOST_PATH` na její spustitelný soubor, `DOTNET_ROOT` na její instalační adresář a přidejte tento adresář na začátek proměnné `PATH`. Procesy Aspire spouštěné jako podřízené spouštějí `dotnet`; `DOTNET_ROOT` samotné nevybere spustitelný soubor sady SDK. Neměňte systémovou `PATH`.

Očekávaný souhrn:

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

Chcete-li spustit pouze kalkulačku bez Aspire, použijte v tomto adresáři následující příkaz:

```shell
dotnet run --project src/Calculator --launch-profile http
```

Výchozí adresa je `http://127.0.0.1:5058/mcp`. Server přijímá pouze
nakonfigurované místní názvy hostitelů a adresy. Hlavička `Origin` hlavička identifikuje
schéma, hostitele a port stránky, která zahájila požadavek prohlížeče. Požadavek
může vynechat `Origin`; pokud jej uvede, musí odpovídat schématu požadavku a
adrese. Jde o neověřené místní demo. Před vzdáleným nasazením přidejte
autorizaci a
vhodnou zásadu původu. Nastavte `AllowedHosts` na název hostitele vašeho nasazení
místo `*`.

Během testování ponechte terminál otevřený a server zastavte stisknutím Ctrl+C. Pokud
je port obsazený, zastavte jiný proces nebo nastavte jiný
port loopbacku a poté použijte tentýž port ve svém klientovi. Pokud sestavení hlásí
chybu SDK, zkontrolujte `dotnet --list-sdks` zda je k dispozici požadované SDK.

## Spuštění serveru lokálně

1. V terminálu přejděte do `04-PracticalImplementation/samples/csharp` adresáře.
1. Server spustíte následujícím příkazem:

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   Profil `http` nevyžaduje certifikát HTTPS. Pokud chcete místo něj použít výchozí `https` profil, nejprve důvěřujte vývojovému certifikátu .NET pomocí `dotnet dev-certs https --trust`.

1. Otevřete řídicí panel Aspire pomocí přihlašovacího odkazu vypsaného v terminálu.
   V seznamu **Prostředky** si všimněte adresy URL koncového bodu `calc-mcp`. Port
   se může lišit od portu samostatného serveru.

   ![Snímek obrazovky řídicího panelu Aspire se spuštěnou kalkulačkou a její adresou koncového bodu.](../../../../../translated_images/cs/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## Testování Streamable HTTP pomocí MCP Inspektoru

Použijte [Node.js 26.14.0](https://nodejs.org/) a
[Inspector CLI sestavené ze zdrojového kódu](../../README.md#inspector-cli-setup). Zatímco je
samostatná kalkulačka spuštěná, otevřete druhý terminál PowerShellu a nastavte
`INSPECTOR_CLI` podle pokynů v tomto nastavení a spusťte:

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

Výpis obsahuje pět nástrojů; primární volání vrací `[11,13,17,19,23]`.
Použijte skutečný koncový bod řídicího panelu a připojte `/mcp` pokud testujete Aspire
místo toho. Pokud se připojení nezdaří, ověřte, že server běží a že
port souhlasí.

## Vyzkoušejte GitHub Copilot Chat ve VS Code

Když běží samostatný server, vyberte v aplikaci VS Code Copilot.
Spusťte **Chat: Otevřít přizpůsobení**, vyberte **Servery MCP**, a potom **Přidat server**.
Zvolte server HTTP a zadejte `http://127.0.0.1:5058/mcp`. Zvolte
kořen pracovního prostoru `.mcp.json` jako cíl, pokud se tato možnost nabídne, nebo **Globální** >
**Copilot Global** pro svou osobní konfiguraci.

Případně přidejte tuto položku do `mcpServers` objektu v kořenovém adresáři pracovního prostoru
`.mcp.json` nebo do uživatelské konfigurace Copilotu. Zachovejte všechny stávající položky;
viz [referenční příručka ke konfiguraci](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
kde najdete umístění souborů a pokyny k nastavení:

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

Starší `.vscode/mcp.json` používá editorem spravovaný `servers` formát pro
Místní kompatibilita; způsobilé definice mohou být předány Copilotu, ale
testovací prostředí Copilotu tento soubor přímo nečte.

V chatu požádejte o „3 prvočísla po 6780“ a schvalte volání nástroje, pokud
k tomu budete vyzváni. Zkontrolujte vrácené hodnoty: nástroj vrátí pět prvočísel, takže
asistent musí vybrat první tři. Pokud nástroj není k dispozici, ověřte, že
server běží, a zkontrolujte jeho stav v **Servery MCP**.
Samotné přidání konfigurace nepotvrzuje, že volání nástroje funguje.
Můžete také požádat o sedm prvočísel po 111 nebo se zeptat, jak rozdělit 24 bonbónů
rovným dílem mezi tři děti, a zjistit, které nástroje asistent použije.

## Zvažte nasazení Azure

Místní testy nenasazují do Azure ani neprovádějí živá volání cloudu. Nasazení
může být zpoplatněno. Než tuto ukázku veřejně
zpřístupníte, nakonfigurujte autorizaci a chování cloudu ověřte samostatně.

Přiložený `azure.yaml` popisuje nasazení Azure Container Apps, ale
místní ukázka neposkytuje vzdálené ověřování ani autorizaci.
Nezveřejňujte ji tak, jak je, ani nepoužívejte ukázkovou adresu URL nasazení jako vlastní. Řiďte se
tímto [kontrolním seznamem pro vzdálené nasazení](../../README.md#secure-a-remote-deployment),
nakonfigurujte a ověřte řízení přístupu a zajistěte vyčištění prostředků před
zřízením.

## Co dál?

**Ověření:** Opravňuje adresa HTTP volajícího k používání těchto nástrojů? Ne.
HTTP přenáší požadavky; vzdáleně přístupný server také musí
ověřovat volající a autorizovat jejich operace.

Server HTTP zpřístupňuje aritmetické nástroje lokálně; samotné HTTP je nezabezpečuje
pro vzdálené uživatele. Vraťte se k [cvičení lekce](../../README.md#exercise)
nebo pokračujte k [osvědčeným postupům](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->