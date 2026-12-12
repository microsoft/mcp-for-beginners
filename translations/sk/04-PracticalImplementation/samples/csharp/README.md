# C# kalkulačka cez HTTP

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) s oficiálnym C# SDK 2.4.1.

Použite [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15) a úplný klon repozitára. SDK je súbor nástrojov a
knižníc na tvorbu softvéru. Automatizovaný test zdieľa pomocnú funkciu s
modulom 03, takže skopírovanie iba tohto adresára nestačí.

Toto je jedna možnosť v rámci [praktickej lekcie implementácie](../../README.md),
odhadovanej na 60 až 120 minút bez započítania nastavenia a sťahovania. Najprv dokončite
[prvú serverovú](../../../03-GettingStarted/01-first-server/README.md) lekciu
a naučte sa spustiť projekt .NET.
Kalkulačku spustíte cez HTTP, zavoláte jej nástroje a určíte
ďalšie ovládacie prvky potrebné na vzdialený prístup.

Na rozdiel od servera spusteného cez štandardný vstup/výstup (`stdio`), tento príklad
počúva lokálne cez HTTP. Sieťový transport sám osebe nerobí server
bezpečným na vzdialené sprístupnenie.

Tento `src/Calculator` projekt opätovne používa aritmetické nástroje z predchádzajúcej ukážky
a pridáva `next_five_prime_numbers`. Používa `ModelContextProtocol.AspNetCore`
na spracovanie HTTP požiadaviek. Jeho pomocná funkcia na kontrolu prvočísel je súkromná, a nie
sprístupnená ako nástroj.

Tieto [Aspire](https://aspire.dev/get-started/what-is-aspire/) projekty
orchestrujú lokálny server a poskytujú riadiaci panel. Aspire nie je potrebný
na priame spustenie kalkulačky.

Zisťovanie umožňuje klientovi zistiť, čo server podporuje. SDK zabezpečuje
zisťovanie a samostatné požiadavky: každá požiadavka obsahuje podrobnosti o protokole a
požadované HTTP `Mcp-Method`/`Mcp-Name` hlavičky. Hlavička je informácia
pripojená k požiadavke HTTP. Aktuálny protokol nezriaďuje
reláciu na úrovni spojenia.

## Zostavujte a testujte bez Azure

Z koreňového adresára repozitára:

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Testy overujú aritmetiku a používajú oficiálneho klienta SDK cez HTTP pripojenie na loopback adrese,
ktoré zostáva vo vašom počítači. Vyhľadajú server, vypíšu a zavolajú každý
nástroj a kontrolujú chyby a hlavičky HTTP. Kontrolujú aj polia vyrovnávacej pamäte, ktoré
opisujú, či klient môže opätovne použiť výsledok. Server nesprístupňuje
zdroje ani prompty.

Testovacia súprava sa spustí `Calculator` priamo, potom spustí Aspire AppHost a
zopakuje kontroly prostredníctvom priradenej adresy HTTP.

Ak používate prenosnú súpravu SDK, nastavte `DOTNET_HOST_PATH` na cestu k spustiteľnému súboru, `DOTNET_ROOT` na jej inštalačný adresár a pridajte tento adresár na začiatok premennej aktuálneho procesu `PATH`. Procesy Aspire spúšťajú `dotnet`; `DOTNET_ROOT` samo osebe nevyberá spustiteľný súbor súpravy SDK. Nemeňte systémovú `PATH`.

Očakávané zhrnutie:

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

Ak chcete spustiť iba kalkulačku bez Aspire, použite tento príkaz z tohto adresára:

```shell
dotnet run --project src/Calculator --launch-profile http
```

Predvolená adresa je `http://127.0.0.1:5058/mcp`. Server akceptuje iba
nakonfigurované lokálne názvy Host a adresy. `Origin` hlavička identifikuje
schému, hostiteľa a port stránky, ktorá iniciovala požiadavku prehliadača. Požiadavka
môže vynechať `Origin`; ak ju odošle, musí zodpovedať schéme a
adrese požiadavky. Toto je neautentifikovaná lokálna ukážka. Pred nasadením na vzdialené prostredie pridajte
autorizáciu a
vhodnú politiku originu. Nastavte `AllowedHosts` na názov hostiteľa vášho nasadenia
namiesto `*`.

Počas testovania nechajte terminál otvorený a stlačením Ctrl+C zastavte server. Ak
je port obsadený, zastavte iný proces alebo nakonfigurujte iný
port loopback a potom použite ten istý port vo svojom klientovi. Ak zostavenie nahlási
chybu SDK, skontrolujte `dotnet --list-sdks` či je požadovaná súprava SDK k dispozícii.

## Spustenie servera lokálne

1. V termináli prejdite do `04-PracticalImplementation/samples/csharp` adresára.
1. Spustite server vykonaním nasledujúceho príkazu:

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   Profil `http` nevyžaduje certifikát HTTPS. Ak chcete namiesto toho použiť predvolený `https` profil, najprv dôverujte vývojovému certifikátu .NET pomocou `dotnet dev-certs https --trust`.

1. Otvorte ovládací panel Aspire pomocou prihlasovacieho odkazu vypísaného v termináli.
   V zozname **Prostriedky** si poznačte adresu URL koncového bodu pre `calc-mcp`. Port
   sa môže líšiť od portu samostatného servera.

   ![Snímka obrazovky ovládacieho panela Aspire so spustenou kalkulačkou a jej koncovým bodom.](../../../../../translated_images/sk/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## Testovanie Streamable HTTP pomocou MCP Inspektora

Použite [Node.js 26.14.0](https://nodejs.org/) a
[Inspector CLI zostavené zo zdrojového kódu](../../README.md#inspector-cli-setup). Keď je
samostatná kalkulačka spustená, otvorte druhý terminál PowerShell a nastavte
`INSPECTOR_CLI` podľa pokynov v tomto nastavení a spustite:

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

Zoznam obsahuje päť nástrojov; hlavné volanie vracia `[11,13,17,19,23]`.
Použite skutočný koncový bod dashboardu a pripojte `/mcp` ak testujete Aspire
namiesto toho. Ak sa pripojenie nepodarí, skontrolujte, či server beží a
port sa zhoduje.

## Testovanie pomocou GitHub Copilot Chat vo VS Code

Keď je samostatný server spustený, vyberte vo VS Code Copilot.
Spustite **Chat: Otvoriť prispôsobenia**, vyberte **Servery MCP**, a potom **Pridať server**.
Vyberte server HTTP a zadajte `http://127.0.0.1:5058/mcp`. Vyberte
workspace-root `.mcp.json` ako cieľ, ak je k dispozícii, alebo **Globálne** >
**Copilot Global** pre svoju osobnú konfiguráciu.

Prípadne pridajte túto položku do `mcpServers` objektu v koreňovom adresári pracovného priestoru
`.mcp.json` alebo do konfigurácie používateľa Copilota. Zachovajte všetky existujúce položky;
pozrite si [referenčnú príručku konfigurácie](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
kde nájdete umiestnenia súborov a pokyny na nastavenie:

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

Starší `.vscode/mcp.json` používa editorom spravovaný `servers` formát pre
Lokálna kompatibilita; definície, ktoré spĺňajú podmienky, možno preposlať do Copilota, ale
prostredie Copilota tento súbor nečíta priamo.

V chate požiadajte o „3 prvočísla väčšie ako 6780“ a schváľte volanie nástroja, ak
sa zobrazí výzva. Skontrolujte vrátené hodnoty: nástroj vráti päť prvočísel, takže
asistent musí vybrať prvé tri. Ak nástroj nie je k dispozícii, potvrďte,
že server je spustený, a skontrolujte stav servera v **Servery MCP**.
Samotné pridanie konfigurácie nepotvrdzuje, že volanie nástroja funguje.
Môžete tiež požiadať o sedem prvočísel väčších ako 111 alebo sa opýtať, ako rovnomerne rozdeliť 24 cukríkov
medzi tri deti, a skontrolovať, ktoré nástroje asistent používa.

## Zvážte nasadenie v Azure

Lokálne testy nenasadzujú do Azure ani nevykonávajú živé volania cloudu. Nasadenie
môže byť spoplatnené. Pred sprístupnením tohto dema verejnosti
nakonfigurujte autorizáciu a správanie cloudu overte samostatne.

Priložený `azure.yaml` opisuje nasadenie v Azure Container Apps, ale
lokálna ukážka neposkytuje vzdialenú autentifikáciu ani autorizáciu.
Nezverejňujte ho v tejto podobe ani nepoužívajte ukážkovú URL nasadenia ako vlastnú. Postupujte podľa
tohto [kontrolného zoznamu pre vzdialené nasadenie](../../README.md#secure-a-remote-deployment),
nakonfigurujte a overte riadenie prístupu a zabezpečte vyčistenie prostriedkov pred
zriaďovaním.

## Čo ďalej?

**Kontrola:** Oprávňuje adresa HTTP volajúceho na používanie týchto nástrojov? Nie.
HTTP prenáša požiadavky; server prístupný na diaľku musí tiež
autentifikovať volajúcich a autorizovať ich operácie.

HTTP server lokálne sprístupňuje aritmetické nástroje; samotné HTTP ich nezabezpečuje
pre vzdialených používateľov. Vráťte sa k [cvičeniu v lekcii](../../README.md#exercise)
alebo pokračujte k [osvedčeným postupom](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->