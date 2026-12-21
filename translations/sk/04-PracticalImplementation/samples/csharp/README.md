# C# kalkulačka cez HTTP

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) s oficiálnym C# SDK 2.4.1.

Použite [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15) a úplný klon repozitára. SDK je súbor nástrojov a
knižníc na tvorbu softvéru. Automatizovaný test zdieľa pomocnú funkciu s
Modulom 03, takže skopírovanie iba tohto adresára nestačí.

Toto je jedna z možností v [praktickej implementačnej lekcii](../../README.md),
s odhadovaným trvaním 60–120 minút, bez započítania nastavenia a sťahovania. Najprv dokončite
[prvú serverovú](../../../03-GettingStarted/01-first-server/README.md) lekciu
a naučte sa spustiť projekt .NET.
Kalkulačku spustíte cez HTTP, zavoláte jej nástroje a určíte
ďalšie ovládacie prvky potrebné na vzdialený prístup.

Na rozdiel od servera spusteného cez štandardný vstup/výstup (`stdio`), tento príklad
počúva lokálne cez HTTP. Sieťový prenos sám osebe neznamená, že server je
bezpečné vystaviť na diaľku.

Projekt `src/Calculator` preberá aritmetické nástroje z predchádzajúcej ukážky
a pridáva `next_five_prime_numbers`. Používa `ModelContextProtocol.AspNetCore`
na spracovanie požiadaviek HTTP. Jeho pomocná funkcia na kontrolu prvočíselnosti je súkromná, nie
sprístupnená ako nástroj. Nástroj na hľadanie prvočísel prijíma počiatočné čísla až do 1 000 000;
pri väčších hodnotách vráti chybu nástroja. Pri záporných vstupoch sa vyhľadávanie začína od čísla 2.
Každá požiadavka preverí najviac 1 000 kandidátov a možno ju zrušiť, takže
extrémne vstupy nemôžu spôsobiť neobmedzené vyhľadávanie.

Tieto [Aspire](https://aspire.dev/get-started/what-is-aspire/) projekty
koordinujú lokálny server a poskytujú informačný panel. Aspire nie je potrebný
na priame spustenie kalkulačky.

Zisťovanie umožňuje klientovi zistiť, čo server podporuje. SDK zabezpečuje
zisťovanie a nezávislé požiadavky: každá požiadavka obsahuje podrobnosti protokolu a
požadované HTTP `Mcp-Method`/`Mcp-Name` hlavičky. Hlavička je informácia
pripojená k požiadavke HTTP. Aktuálny protokol nevytvára
reláciu na úrovni spojenia.

## Zostavujte a testujte bez Azure

Z koreňového adresára repozitára:

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Testy kontrolujú aritmetiku a používajú oficiálneho klienta SDK cez lokálne HTTP spojenie,
ktoré zostáva vo vašom počítači. Vyhľadajú server, vypíšu a zavolajú každý
nástroj a kontrolujú chyby a hlavičky HTTP. Kontrolujú aj polia vyrovnávacej pamäte, ktoré
opisujú, či klient môže výsledok použiť znova. Server nesprístupňuje
zdroje ani prompty.

Sada testov sa spustí `Calculator` priamo, potom spustí Aspire AppHost a
zopakuje kontroly cez priradenú adresu HTTP.

Ak používate prenosnú súpravu SDK, nastavte `DOTNET_HOST_PATH` na jej spustiteľný súbor, `DOTNET_ROOT` na jej inštalačný adresár a pridajte tento adresár na začiatok hodnoty premennej aktuálneho procesu `PATH`. Podprocesy Aspire spúšťajú `dotnet`; `DOTNET_ROOT` sama osebe nevyberá spustiteľný súbor SDK. Nemeňte systémovú premennú platnú pre celý počítač `PATH`.

Očakávané zhrnutie:

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

Ak chcete spustiť iba kalkulačku bez Aspire, použite v tomto adresári tento príkaz:

```shell
dotnet run --project src/Calculator --launch-profile http
```

Predvolená adresa je `http://127.0.0.1:5058/mcp`. Server prijíma iba
nakonfigurované lokálne názvy hostiteľov a adresy. Hlavička `Origin` identifikuje
schému, hostiteľa a port stránky, ktorá iniciovala požiadavku prehliadača. Požiadavka
môže vynechať `Origin`; ak ju odošle, musí sa zhodovať so schémou požiadavky a
adresou. Ide o neautentifikovanú lokálnu ukážku. Pred vzdialeným nasadením pridajte
autorizáciu a
vhodnú politiku pôvodu. Nastavte `AllowedHosts` na názov hostiteľa vášho nasadenia
namiesto `*`.

Počas testovania nechajte terminál otvorený a stlačením Ctrl+C zastavte server. Ak
je port obsadený, zastavte iný proces alebo nastavte iný
port loopback rozhrania a potom v klientovi použite rovnaký port. Ak zostavenie nahlási
chybu SDK, skontrolujte `dotnet --list-sdks` pre požadovanú súpravu SDK.

## Spustenie servera lokálne

1. V termináli prejdite do `04-PracticalImplementation/samples/csharp` adresára.
1. Server spustite vykonaním nasledujúceho príkazu:

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   Profil `http` nevyžaduje certifikát HTTPS. Ak chcete namiesto toho použiť predvolený `https` profil, najprv dôverujte vývojovému certifikátu .NET pomocou `dotnet dev-certs https --trust`.

1. Otvorte informačný panel Aspire pomocou prihlasovacieho odkazu vypísaného v termináli.
   V zozname **Zdroje** si všimnite URL koncového bodu `calc-mcp`. Port
   sa môže líšiť od portu samostatného servera.

   ![Snímka obrazovky informačného panela Aspire zobrazujúca spustenú kalkulačku a jej koncový bod.](../../../../../translated_images/sk/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## Testovanie Streamable HTTP pomocou MCP Inspektora

Použite [Node.js 26.14.0](https://nodejs.org/) a
[Inspector CLI zostavené zo zdrojového kódu](../../README.md#inspector-cli-setup). Keď je
samostatná kalkulačka spustená, otvorte druhý terminál PowerShell a nastavte
`INSPECTOR_CLI` podľa pokynov v tomto postupe a spustite:

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

Zoznam obsahuje päť nástrojov; volanie prime vráti `[11,13,17,19,23]`.
Použite skutočný koncový bod dashboardu a pridajte `/mcp` ak namiesto toho testujete Aspire.
Ak sa pripojenie nepodarí, overte, či server beží a
či sa zhoduje port.

## Testujte s GitHub Copilot Chat vo VS Code

Keď je samostatný server spustený, vyberte vo VS Code prostredie Copilot.
Spustite **Chat: Otvoriť prispôsobenia**, vyberte **Servery MCP**, a potom **Pridať server**.
Vyberte server HTTP a zadajte `http://127.0.0.1:5058/mcp`. Vyberte
workspace-root `.mcp.json` ako cieľ, ak je táto možnosť dostupná, alebo **Globálne** >
**Globálne nastavenia Copilotu** pre svoju osobnú konfiguráciu.

Prípadne pridajte túto položku do `mcpServers` objektu v koreňovom adresári pracovného priestoru
`.mcp.json` alebo do konfigurácie používateľa Copilota. Zachovajte všetky existujúce položky;
pozrite si [referenčnú príručku ku konfigurácii](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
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
Lokálna kompatibilita; vhodné definície možno preposlať do Copilota, ale
testovacie prostredie Copilota tento súbor nečíta priamo.

V chate požiadajte o „3 prvočísla po čísle 6780“ a schváľte volanie nástroja, ak
sa zobrazí výzva. Skontrolujte vrátené hodnoty: nástroj vráti päť prvočísel, takže
asistent musí vybrať prvé tri. Ak nástroj nie je k dispozícii, overte
že server beží, a skontrolujte jeho stav v **Servery MCP**.
Samotné pridanie konfigurácie nepotvrdzuje, že volanie nástroja funguje.
Môžete tiež požiadať o sedem prvočísel po čísle 111 alebo sa opýtať, ako rozdeliť 24 lízaniek
rovnakým dielom medzi tri deti, a skontrolovať, ktoré nástroje asistent používa.

## Zvážte nasadenie v Azure

Lokálne testy nenasadzujú do Azure ani netestujú živé volania cloudu. Nasadenie
môže byť spoplatnené. Pred sprístupnením tejto ukážky verejnosti nakonfigurujte autorizáciu
a správanie cloudu overte samostatne.

Priložený `azure.yaml` opisuje nasadenie Azure Container Apps, ale
lokálna ukážka neposkytuje vzdialené overovanie ani autorizáciu.
Nepublikujte ho v tejto podobe ani nepoužívajte URL adresu ukážkového nasadenia ako vlastnú. Postupujte podľa
tohto [kontrolného zoznamu vzdialeného nasadenia](../../README.md#secure-a-remote-deployment),
nakonfigurujte a overte riadenie prístupu a zabezpečte vyčistenie prostriedkov pred
zriadením.

## Čo ďalej?

**Kontrola:** Oprávňuje adresa HTTP volajúceho používať tieto nástroje? Nie.
HTTP prenáša požiadavky; server dostupný na diaľku musí tiež
overovať totožnosť volajúcich a povoľovať ich operácie.

Server HTTP sprístupňuje aritmetické nástroje lokálne; samotné HTTP ich nezabezpečuje
pre vzdialených používateľov. Vráťte sa k [cvičeniu lekcie](../../README.md#exercise)
alebo pokračujte k [osvedčeným postupom](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->