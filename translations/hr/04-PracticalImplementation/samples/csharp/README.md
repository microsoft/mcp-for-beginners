# C# kalkulator putem HTTP-a

Ova je lekcija usmjerena na [MCP specifikaciju 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) uz službeni C# SDK 2.4.1.

Upotrijebite [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15) i potpuni klon repozitorija. SDK je skup alata i
biblioteka za izradu softvera. Automatizirani test dijeli pomoćnu funkciju s
Modulom 03, stoga nije dovoljno kopirati samo ovaj direktorij.

Ovo je jedna mogućnost u [praktičnoj lekciji o implementaciji](../../README.md),
procijenjeno trajanje je 60–120 minuta, bez vremena za postavljanje i preuzimanje. Najprije dovršite
[prvu](../../../03-GettingStarted/01-first-server/README.md) lekciju o poslužitelju
i naučite kako pokrenuti .NET projekt.
Pokrenut ćete kalkulator putem HTTP-a, pozivati njegove alate i utvrditi
koje su dodatne kontrole potrebne za udaljeni pristup.

Za razliku od poslužitelja pokrenutog putem standardnog ulaza/izlaza (`stdio`), ovaj primjer
sluša lokalno putem HTTP-a. Mrežni prijenos sam po sebi ne čini poslužitelj
sigurnim za udaljeno izlaganje.

Projekt `src/Calculator` ponovno koristi aritmetičke alate iz prethodnog primjera
i dodaje `next_five_prime_numbers`. Koristi `ModelContextProtocol.AspNetCore`
za obradu HTTP zahtjeva. Njegov pomoćnik za provjeru prostih brojeva privatan je, a ne
izložen kao alat. Alat za provjeru prostih brojeva prihvaća početne brojeve do 1.000.000;
za veće vrijednosti vraća pogrešku alata. Za negativne ulaze pretraživanje počinje od 2.
svaki zahtjev provjerava najviše 1.000 kandidata i podržava otkazivanje, pa
ekstremni ulazi ne mogu uzrokovati neograničeno pretraživanje.

Ti [Aspire](https://aspire.dev/get-started/what-is-aspire/) projekti
orkestriraju lokalni poslužitelj i pružaju nadzornu ploču. Aspire nije potreban
za izravno pokretanje kalkulatora.

Otkrivanje omogućuje klijentu da sazna što poslužitelj podržava. SDK upravlja
otkrivanjem i neovisnim zahtjevima: svaki zahtjev sadrži pojedinosti protokola i
potrebna HTTP `Mcp-Method`/`Mcp-Name` zaglavlja. Zaglavlje je informacija
pridružena HTTP zahtjevu. Trenutačni protokol ne uspostavlja
sesiju na razini veze.

## Izgradite i testirajte bez Azurea

Iz korijenskog direktorija repozitorija:

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Testovi provjeravaju aritmetiku i koriste službeni klijent SDK-a putem loopback HTTP-a,
koji ostaje na vašem računalu. Otkrivaju poslužitelj, popisuju i pozivaju svaki
alat te provjeravaju pogreške i HTTP zaglavlja. Provjeravaju i polja predmemorije, koja
opisuju smije li klijent ponovno upotrijebiti rezultat. Poslužitelj ne izlaže
resurse ni promptove.

Testni paket pokreće se `Calculator` izravno, zatim pokreće Aspire AppHost i
ponavlja provjere putem svoje dodijeljene HTTP adrese.

Ako koristite prijenosni SDK, postavite `DOTNET_HOST_PATH` na njegovu izvršnu datoteku, `DOTNET_ROOT` na njegov instalacijski direktorij i dodajte taj direktorij na početak vrijednosti varijable `PATH`. Aspireovi podređeni procesi pozivaju `dotnet`; `DOTNET_ROOT` sam po sebi ne odabire izvršnu datoteku SDK-a. Nemojte mijenjati globalni `PATH`.

Očekivani sažetak:

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

Za pokretanje samo kalkulatora bez Aspirea upotrijebite ovu naredbu iz ovog direktorija:

```shell
dotnet run --project src/Calculator --launch-profile http
```

Zadana adresa je `http://127.0.0.1:5058/mcp`.
konfigurirana lokalna imena hostova i adrese. Zaglavlje `Origin` označava
shemu, host i priključak stranice koja je pokrenula zahtjev preglednika. Zahtjev
može izostaviti `Origin`; ako ga navede, mora odgovarati shemi zahtjeva i
adresi. Ovo je lokalni demo bez autentifikacije. Prije udaljene implementacije dodajte
autorizaciju i
odgovarajuće pravilo za podrijetlo. Postavite `AllowedHosts` na naziv hosta svoje implementacije
umjesto `*`.

Ostavite terminal otvoren tijekom testiranja i pritisnite Ctrl+C da biste zaustavili poslužitelj. Ako
je priključak zauzet, zaustavite drugi proces ili konfigurirajte drugi
priključak povratne petlje, a zatim upotrijebite isti priključak u svojem klijentu. Ako izgradnja prijavi
pogrešku SDK-a, provjerite `dotnet --list-sdks` za potreban SDK.

## Pokrenite poslužitelj lokalno

1. U terminalu prijeđite u `04-PracticalImplementation/samples/csharp` direktorij.
1. Pokrenite sljedeću naredbu da biste pokrenuli poslužitelj:

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   Profil `http` ne zahtijeva HTTPS certifikat. Da biste umjesto toga upotrijebili zadani `https` profil, najprije dodajte razvojni certifikat za .NET među pouzdane pomoću `dotnet dev-certs https --trust`.

1. Otvorite nadzornu ploču Aspire pomoću veze za prijavu ispisane u terminalu.
   Na popisu **Resursi** zabilježite URL krajnje točke za `calc-mcp`. Priključak
   može se razlikovati od priključka samostalnog poslužitelja.

   ![Snimka zaslona nadzorne ploče Aspire koja prikazuje pokrenuti kalkulator i njegovu krajnju točku.](../../../../../translated_images/hr/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## Testirajte Streamable HTTP s MCP Inspektorom

Upotrijebite [Node.js 26.14.0](https://nodejs.org/) i
[CLI Inspector izgrađen iz izvornog koda](../../README.md#inspector-cli-setup). Dok je
samostalni kalkulator pokrenut, otvorite drugi terminal PowerShella i postavite
`INSPECTOR_CLI` kako je opisano u tim uputama, i pokrenite:

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

Popis sadrži pet alata; početni poziv vraća `[11,13,17,19,23]`.
Upotrijebite stvarnu krajnju točku nadzorne ploče i dodajte `/mcp` ako testirate Aspire
umjesto toga. Ako veza ne uspije, provjerite radi li poslužitelj i
odgovara li priključak.

## Testirajte GitHub Copilot Chat u VS Codeu

Dok je samostalni poslužitelj pokrenut, odaberite okruženje Copilot u VS Codeu.
Pokrenite **Chat: Open Customizations**, odaberite **MCP poslužitelji**, zatim **Dodaj poslužitelj**.
Odaberite HTTP poslužitelj i unesite `http://127.0.0.1:5058/mcp`. Odaberite
workspace-root `.mcp.json` odredište kada se ponudi ili **Globalno** >
**Copilot Global** za svoju osobnu konfiguraciju.

Alternativno, dodajte ovaj unos u `mcpServers` objekt u korijenskom direktoriju radnog prostora
`.mcp.json` ili u svoju korisničku konfiguraciju za Copilot. Sačuvajte sve postojeće unose;
pogledajte [referencu za konfiguraciju](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
za lokacije datoteka i postavljanje:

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

Stariji `.vscode/mcp.json` koristi uređivačem upravljani `servers` format za
Lokalna kompatibilnost; definicije koje ispunjavaju uvjete mogu se proslijediti Copilotu, ali
Copilotov testni okvir ne čita izravno tu datoteku.

U chatu zatražite „3 prosta broja nakon 6780” i odobrite poziv alata ako
se to zatraži. Provjerite vraćene vrijednosti: alat vraća pet prostih brojeva, pa
asistent mora odabrati prva tri. Ako alat nije dostupan, potvrdite
da poslužitelj radi i pregledajte status poslužitelja u **MCP poslužitelji**.
Samo dodavanje konfiguracije ne potvrđuje da poziv alata funkcionira.
Možete zatražiti i sedam prostih brojeva nakon 111 ili pitati kako ravnomjerno podijeliti 24 lizalice
među troje djece te provjeriti koje alate asistent koristi.

## Razmotrite implementaciju na platformi Azure

Lokalni testovi ne postavljaju aplikaciju na Azure niti izvršavaju pozive prema aktivnim uslugama u oblaku. Postavljanje
može uzrokovati troškove. Konfigurirajte autorizaciju prije nego što ovaj demo učinite javno
dostupnim i zasebno provjerite ponašanje u oblaku.

Priloženi `azure.yaml` opisuje implementaciju aplikacije Azure Container Apps, ali
lokalni primjer ne omogućuje udaljenu provjeru autentičnosti ni autorizaciju.
Nemojte ga objaviti takvog kakav jest niti upotrebljavati URL primjera implementacije kao vlastiti. Slijedite
ovaj [kontrolni popis za udaljenu implementaciju](../../README.md#secure-a-remote-deployment),
konfigurirajte i provjerite kontrole pristupa te organizirajte čišćenje resursa prije
dodjele resursa.

## Što je sljedeće?

**Provjera:** Ovlašćuje li HTTP adresa pozivatelja da se koristi ovim alatima? Ne.
HTTP prenosi zahtjeve; poslužitelj kojem se može pristupiti na daljinu također mora
autentificirati pozivatelje i autorizirati njihove operacije.

HTTP poslužitelj lokalno izlaže aritmetičke alate; sam HTTP ne štiti
ih za udaljene korisnike. Vratite se na [vježbu iz lekcije](../../README.md#exercise)
ili nastavite na [najbolje prakse](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->