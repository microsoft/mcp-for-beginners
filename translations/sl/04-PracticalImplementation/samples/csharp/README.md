# C# kalkulator prek HTTP

Ta lekcija je usklajena s [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) in uporablja uradni C# SDK 2.4.1.

Uporabite [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(izvajalno okolje 10.0.15) ter celoten klon repozitorija. SDK je zbirka orodij in
knjižnic za razvoj programske opreme. Avtomatizirani test si deli pomožno funkcijo z
modulom 03, zato kopiranje samo tega imenika ne zadostuje.

To je ena od možnosti v okviru [lekcije o praktični izvedbi](../../README.md),
ocenjena na 60–120 minut, brez časa za namestitev in prenose. Najprej dokončajte
[prvega strežnika](../../../03-GettingStarted/01-first-server/README.md) lekcijo
in se naučite, kako zagnati projekt .NET.
Kalkulator boste zagnali prek HTTP-ja, klicali njegova orodja in določili
dodatne varnostne kontrole, potrebne za oddaljeni dostop.

Za razliko od strežnika, zagnanega prek standardnega vhoda/izhoda (`stdio`), ta primer
posluša lokalno prek HTTP-ja. Omrežni prenos sam po sebi ne pomeni, da je strežnik
varen za oddaljno izpostavitev.

Projekt `src/Calculator` ponovno uporablja aritmetična orodja iz prejšnjega primera
ter doda `next_five_prime_numbers`. Uporablja `ModelContextProtocol.AspNetCore`
za obravnavo zahtev HTTP. Pomožna funkcija za preverjanje praštevil je zasebna, namesto da bi bila
izpostavljena kot orodje. Orodje za praštevila sprejema začetna števila do 1.000.000;
pri večjih vrednostih vrne napako orodja. Pri negativnih vhodnih vrednostih se iskanje začne pri 2.
Vsaka zahteva preveri največ 1.000 kandidatov in podpira preklic, zato
skrajne vhodne vrednosti ne morejo povzročiti neomejenega iskanja.

Zadevni [Aspire](https://aspire.dev/get-started/what-is-aspire/) projekti
usklajujejo lokalni strežnik in zagotavljajo nadzorno ploščo. Aspire ni potreben
za neposreden zagon kalkulatorja.

Odkrivanje odjemalcu omogoča, da izve, kaj strežnik podpira. SDK skrbi za
odkrivanje in neodvisne zahteve: vsaka zahteva vsebuje podrobnosti protokola in
obvezne HTTP `Mcp-Method`/`Mcp-Name` glave. Glava je informacija
priložena zahtevi HTTP. Trenutni protokol ne vzpostavlja
seje na ravni povezave.

## Gradite in preizkušajte brez Azure

Iz korenske mape repozitorija:

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Preizkusi preverjajo aritmetiko in uporabljajo uradnega odjemalca SDK prek povezave HTTP loopback,
ki ostane v vašem računalniku. Preizkusi odkrijejo strežnik, naštejejo in pokličejo vsako
orodje ter preverijo napake in glave HTTP. Preverijo tudi polja predpomnilnika, ki
opisujejo, ali lahko odjemalec znova uporabi rezultat. Strežnik ne izpostavlja
virov ali pozivov.

Zbirka testov zažene `Calculator` neposredno, nato zažene Aspire AppHost in
ponovi preverjanja prek dodeljenega naslova HTTP.

Če uporabljate prenosni SDK, nastavite `DOTNET_HOST_PATH` na njegovo izvedljivo datoteko, `DOTNET_ROOT` na njegov namestitveni imenik in ta imenik dodajte na začetek vrednosti za trenutni proces `PATH`. Podrejeni procesi Aspire kličejo `dotnet`; `DOTNET_ROOT` sam po sebi ne izbere izvedljive datoteke SDK-ja. Ne spreminjajte sistemske `PATH`.

Pričakovani povzetek:

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

Če želite zagnati samo kalkulator brez Aspire, uporabite ta ukaz iz tega imenika:

```shell
dotnet run --project src/Calculator --launch-profile http
```

Privzeti naslov je `http://127.0.0.1:5058/mcp`. Strežnik sprejema samo
konfigurirana lokalna imena gostiteljev in naslove. Zaglavje `Origin` določa
shemo, gostitelja in vrata strani, ki je sprožila zahtevo brskalnika. Zahteva
lahko izpusti `Origin`; če ga pošlje, se mora ujemati s shemo zahteve in
naslovom. To je lokalni predstavitveni primer brez preverjanja pristnosti. Pred uvedbo na oddaljeno okolje dodajte
avtorizacijo in
ustrezno politiko izvora. Nastavite `AllowedHosts` na ime gostitelja svojega okolja
namesto `*`.

Med testiranjem pustite terminal odprt in pritisnite Ctrl+C, da ustavite strežnik. Če
so vrata zasedena, ustavite drug proces ali nastavite drugačna
vrata povratne zanke, nato v odjemalcu uporabite ista vrata. Če gradnja sporoči
napako SDK-ja, preverite `dotnet --list-sdks` za zahtevani SDK.

## Začni strežnik lokalno

1. V terminalu se pomaknite v `04-PracticalImplementation/samples/csharp` imenik.
1. Za zagon strežnika izvedite naslednji ukaz:

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   Profil `http` ne potrebuje potrdila HTTPS. Če želite namesto tega uporabiti privzeti `https` profil, najprej zaupajte razvojnemu potrdilu .NET z ukazom `dotnet dev-certs https --trust`.

1. Odprite nadzorno ploščo Aspire s povezavo za prijavo, izpisano v terminalu.
   Na seznamu **Viri** si zabeležite URL končne točke za `calc-mcp`. Vrata
   se lahko razlikujejo od vrat samostojnega strežnika.

   ![Posnetek zaslona nadzorne plošče Aspire, ki prikazuje delujoči kalkulator in njegovo končno točko.](../../../../../translated_images/sl/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## Preizkusite Streamable HTTP z MCP Inspectorjem

Uporabite [Node.js 26.14.0](https://nodejs.org/) in
[Inspector CLI, zgrajen iz izvorne kode](../../README.md#inspector-cli-setup). Ko je
samostojni kalkulator zagnan, odprite drugi terminal PowerShell, nastavite
`INSPECTOR_CLI` kot je opisano v teh navodilih za nastavitev, in zaženite:

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

Seznam vsebuje pet orodij; klic prime vrne `[11,13,17,19,23]`.
Uporabite dejansko končno točko nadzorne plošče in dodajte `/mcp` če preizkušate Aspire
namesto tega. Če povezava ne uspe, preverite, ali strežnik deluje in ali se
številka vrat ujema.

## Preizkusite GitHub Copilot Chat v VS Code

Ko se samostojni strežnik izvaja, v VS Code izberite ogrodje Copilot.
Zaženite **Klepet: Odpri prilagoditve**, izberite **strežnike MCP**, nato **Dodaj strežnik**.
Izberite strežnik HTTP in vnesite `http://127.0.0.1:5058/mcp`. Izberite
workspace-root `.mcp.json` cilj, če je na voljo, ali **Globalno** >
**Copilot Globalno** za osebno konfiguracijo.

Druga možnost je, da ta vnos dodate v `mcpServers` objekt v korenu delovnega prostora
`.mcp.json` ali v uporabniško konfiguracijo Copilot. Ohranite vse obstoječe vnose;
glejte [referenco za konfiguracijo](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
za lokacije datotek in navodila za nastavitev:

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

Starejši `.vscode/mcp.json` uporablja urejevalniško upravljani `servers` format za
Lokalna združljivost; ustrezne definicije je mogoče posredovati Copilotu, vendar
Copilotovo ogrodje te datoteke ne bere neposredno.

V klepetu vprašajte »3 praštevila, večja od 6780« in odobrite klic orodja, če
boste pozvani. Preverite vrnjene vrednosti: orodje vrne pet praštevil, zato mora
asistent izbrati prva tri. Če orodje ni na voljo, preverite
ali strežnik deluje, in preverite njegovo stanje v **Strežniki MCP**.
Sama dodana konfiguracija še ne potrjuje, da klic orodja deluje.
Lahko tudi vprašate za sedem praštevil, večjih od 111, ali kako enakomerno razdeliti 24 lizik
med tri otroke, ter preverite, katera orodja uporablja asistent.

## Razmislite o uvedbi v Azure

Lokalni testi ne uvajajo v Azure in ne preizkušajo klicev v oblaku v živo. Uvajanje
lahko povzroči stroške. Konfigurirajte avtorizacijo, preden ta predstavitveni primer postane javno
dosegljiv, delovanje oblaka pa preverite ločeno.

Vključeno `azure.yaml` opisuje uvajanje Azure Container Apps, vendar
lokalni vzorec ne zagotavlja oddaljenega preverjanja pristnosti ali avtorizacije.
Ne objavite ga takšnega, kot je, in ne uporabljajte URL-ja vzorčne uvedbe kot svojega. Upoštevajte
ta [seznam za preverjanje oddaljene uvedbe](../../README.md#secure-a-remote-deployment),
konfigurirajte in preverite nadzor dostopa ter poskrbite za čiščenje virov pred
uvajanjem.

## Kaj sledi?

**Preverite:** Ali naslov HTTP pooblašča klicatelja za uporabo teh orodij? Ne.
HTTP prenaša zahteve; strežnik, do katerega je mogoče dostopati na daljavo, mora tudi
avtenticirati klicatelje in avtorizirati njihove operacije.

Strežnik HTTP lokalno omogoča dostop do aritmetičnih orodij; sam HTTP ne zagotavlja njihove varnosti
za oddaljene uporabnike. Vrnite se k [učni vaji](../../README.md#exercise)
ali nadaljujte z [najboljšimi praksami](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->