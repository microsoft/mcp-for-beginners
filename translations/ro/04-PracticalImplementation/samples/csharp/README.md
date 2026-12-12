# C# calculator prin HTTP

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) cu SDK-ul oficial C# SDK 2.4.1.

Utilizați [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15) și o clonă completă a depozitului. Un SDK este un set de instrumente și
biblioteci pentru dezvoltarea software-ului. Testul automatizat folosește o funcție auxiliară în comun cu
Modulul 03, așadar copierea doar a acestui director nu este suficientă.

Aceasta este o opțiune din [lecția practică de implementare](../../README.md),
estimată la 60–120 de minute, fără a include configurarea și descărcările. Mai întâi parcurgeți
[Primul server](../../../03-GettingStarted/01-first-server/README.md) (lecție)
și aflați cum să rulați un proiect .NET.
Veți rula calculatorul prin HTTP, îi veți apela instrumentele și veți identifica
controalele suplimentare necesare pentru accesul de la distanță.

Spre deosebire de un server lansat prin fluxul standard de intrare/ieșire (`stdio`), acest exemplu
ascultă local prin HTTP. Un transport de rețea nu face, prin el însuși, ca un server să fie
sigur de expus de la distanță.

Proiectul `src/Calculator` reutilizează instrumentele aritmetice din exemplul anterior
și adaugă `next_five_prime_numbers`. Acesta utilizează `ModelContextProtocol.AspNetCore`
pentru a gestiona solicitările HTTP. Funcția sa auxiliară de verificare a primalității este privată, nu este
expusă ca instrument.

Aceste [Aspire](https://aspire.dev/get-started/what-is-aspire/) proiecte
coordonează serverul local și oferă un tablou de bord. Aspire nu este necesar
pentru a rula calculatorul direct.

Descoperirea permite unui client să afle ce acceptă serverul. SDK-ul gestionează
descoperirea și solicitările independente: fiecare solicitare include detaliile protocolului și
antetele HTTP `Mcp-Method`/`Mcp-Name` necesare. Un antet este o informație
atașată unei solicitări HTTP. Protocolul actual nu stabilește o
sesiune la nivel de conexiune.

## Compilați și testați fără Azure

Din rădăcina depozitului:

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Testele verifică operațiile aritmetice și folosesc un client SDK oficial prin HTTP loopback,
care rămâne pe mașina ta. Acestea detectează serverul, listează și apelează fiecare
instrument și verifică erorile și antetele HTTP. Verifică și câmpurile cache-ului, care
indică dacă un client poate reutiliza un rezultat. Serverul nu expune
resurse sau prompturi.

Suita lansează `Calculator` direct, apoi pornește Aspire AppHost și
repetă verificările prin adresa HTTP atribuită acesteia.

Dacă utilizați un SDK portabil, setați `DOTNET_HOST_PATH` la executabilul acestuia, `DOTNET_ROOT` la directorul său de instalare și adăugați acel director la începutul variabilei de mediu a procesului curent `PATH`. Procesele secundare ale Aspire apelează `dotnet`; `DOTNET_ROOT` singur nu selectează executabilul SDK-ului. Nu modificați setarea la nivelul întregului sistem `PATH`.

Rezumatul așteptat:

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

Pentru a rula doar calculatorul, fără Aspire, folosiți această comandă din acest director:

```shell
dotnet run --project src/Calculator --launch-profile http
```

Adresa implicită este `http://127.0.0.1:5058/mcp`. Serverul acceptă numai
numele și adresele Host locale configurate. Un `Origin` antet identifică
schema, gazda și portul paginii care a inițiat o solicitare din browser. O solicitare
poate omite `Origin`; dacă îl include, acesta trebuie să corespundă schemei solicitării și
adresei. Aceasta este o demonstrație locală fără autentificare. Înainte de implementarea la distanță, adăugați
autorizarea și
o politică de origine adecvată. Setați `AllowedHosts` la numele de gazdă al implementării dvs.
în loc de `*`.

Păstrați terminalul deschis în timpul testării și apăsați Ctrl+C pentru a opri serverul. Dacă
portul este ocupat, opriți celălalt proces sau configurați un alt
port de loopback, apoi folosiți același port în clientul dvs. Dacă buildul raportează
o eroare SDK, verificați `dotnet --list-sdks` pentru SDK-ul necesar.

## Pornește serverul local

1. Într-un terminal, navigați la `04-PracticalImplementation/samples/csharp` directorul.
1. Executați următoarea comandă pentru a porni serverul:

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   Profilul `http` nu necesită un certificat HTTPS. Pentru a utiliza profilul implicit `https` în schimb, mai întâi aveți încredere în certificatul de dezvoltare .NET folosind `dotnet dev-certs https --trust`.

1. Deschideți tabloul de bord Aspire folosind linkul de autentificare afișat în terminal.
   În **Resurse** notați adresa URL a punctului final pentru `calc-mcp`.
   poate diferi de portul serverului independent.

   ![Captură de ecran a tabloului de bord Aspire, care afișează calculatorul în execuție și punctul final al acestuia.](../../../../../translated_images/ro/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## Testează Streamable HTTP cu MCP Inspector

Folosiți [Node.js 26.14.0](https://nodejs.org/) și
[CLI-ul Inspector compilat din sursă](../../README.md#inspector-cli-setup). Cu
calculatorul autonom în funcțiune, deschideți un al doilea terminal PowerShell și setați
`INSPECTOR_CLI` conform descrierii din acea configurare și rulați:

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

Lista conține cinci instrumente; apelul principal returnează `[11,13,17,19,23]`.
Folosește punctul final real al tabloului de bord și adaugă `/mcp` dacă testezi Aspire
în schimb. Dacă conexiunea eșuează, confirmă că serverul rulează și că
portul este cel corect.

## Testează cu GitHub Copilot Chat în VS Code

Cu serverul autonom pornit, selectați integrarea Copilot în VS Code.
Rulați **Chat: Open Customizations**, selectați **MCP Servers**, apoi **Add Server**.
Alegeți un server HTTP și introduceți `http://127.0.0.1:5058/mcp`. Alegeți destinația
workspace-root `.mcp.json` când vi se oferă, sau **Global** >
**Copilot Global** pentru configurația dvs. personală.

Alternativ, adăugați această intrare la `mcpServers` obiectul din rădăcina spațiului de lucru
`.mcp.json` sau în configurația Copilot pentru utilizator. Păstrați toate intrările existente;
consultați [referința de configurare](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
pentru locațiile fișierelor și instrucțiunile de configurare:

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

Versiunea mai veche `.vscode/mcp.json` utilizează formatul gestionat de editor `servers` ca format pentru
Compatibilitate locală; definițiile eligibile pot fi redirecționate către Copilot, dar
mediul de testare Copilot nu citește direct acel fișier.

În chat, cereți „3 numere prime după 6780” și aprobați apelul instrumentului dacă
vi se solicită. Verificați valorile returnate: instrumentul returnează cinci numere prime, așa că
asistentul trebuie să le selecteze pe primele trei. Dacă instrumentul nu este disponibil, confirmați
că serverul rulează și verificați starea serverului în **Servere MCP**.
Simpla adăugare a unei configurații nu confirmă că un apel de instrument funcționează.
De asemenea, puteți cere șapte numere prime după 111 sau întreba cum pot fi împărțite în mod egal 24 de acadele între trei copii și
verificați ce instrumente utilizează asistentul.

## Luați în considerare implementarea în Azure

Testele locale nu efectuează implementări în Azure și nu execută apeluri live către cloud. Implementarea
poate genera costuri. Configurați autorizarea înainte de a face această demonstrație accesibilă publicului
și verificați separat comportamentul în cloud.

Exemplul inclus `azure.yaml` descrie o implementare Azure Container Apps, dar
exemplul local nu oferă autentificare sau autorizare la distanță.
Nu îl publicați în forma actuală și nu folosiți o adresă URL de implementare din exemplu ca fiind a dvs. Urmați
lista de verificare pentru [implementarea la distanță](../../README.md#secure-a-remote-deployment),
configurați și verificați controalele de acces și planificați curățarea resurselor înainte de
provizionare.

## Ce urmează?

**Verificare:** O adresă HTTP autorizează un apelant să folosească aceste instrumente? Nu.
HTTP transportă solicitările; un server accesibil de la distanță trebuie, de asemenea, să
autentifice apelanții și să le autorizeze operațiunile.

Serverul HTTP expune local instrumente aritmetice; HTTP singur nu le securizează
pentru utilizatorii la distanță. Reveniți la [exercițiul lecției](../../README.md#exercise)
sau continuați cu [cele mai bune practici](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->