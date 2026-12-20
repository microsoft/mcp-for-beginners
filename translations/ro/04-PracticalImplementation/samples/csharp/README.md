# C# calculator prin HTTP

Această lecție vizează [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) cu kitul oficial C# SDK 2.4.1.

Utilizați [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15) și o clonă completă a depozitului. Un SDK este un set de instrumente și
biblioteci pentru dezvoltarea software-ului. Testul automatizat folosește o funcție auxiliară comună cu
Modulul 03, așa că nu este suficient să copiați doar acest director.

Aceasta este o opțiune din cadrul [lecției practice de implementare](../../README.md),
estimată la 60–120 de minute, fără timpul necesar configurării și descărcărilor. Mai întâi parcurgeți
[Primul server](../../../03-GettingStarted/01-first-server/README.md) — lecția
și aflați cum să rulați un proiect .NET.
Veți rula calculatorul prin HTTP, îi veți apela instrumentele și veți identifica
controalele suplimentare necesare pentru accesul de la distanță.

Spre deosebire de un server lansat prin intrare standard/ieșire standard (`stdio`), acest exemplu
ascultă local prin HTTP. Un transport de rețea nu face, în sine, un server
sigur pentru a fi expus de la distanță.

Proiectul `src/Calculator` reutilizează instrumentele aritmetice din exemplul anterior
și adaugă `next_five_prime_numbers`. Folosește `ModelContextProtocol.AspNetCore`
pentru a gestiona solicitările HTTP. Funcția auxiliară de verificare a numerelor prime este privată, nu
expusă ca instrument. Instrumentul pentru numere prime acceptă valori inițiale de până la 1.000.000;
valorile mai mari returnează o eroare de instrument. Pentru intrările negative, căutarea începe de la 2.
Fiecare solicitare verifică cel mult 1.000 de candidați și permite anularea, astfel încât
valorile extreme nu pot provoca o căutare fără limite.

Toate [Aspire](https://aspire.dev/get-started/what-is-aspire/) proiectele
coordonează serverul local și oferă un tablou de bord. Aspire nu este necesar
pentru a rula direct calculatorul.

Descoperirea permite unui client să afle ce acceptă serverul. SDK-ul gestionează
descoperirea și solicitările independente: fiecare solicitare include detalii despre protocol și
antetele HTTP necesare `Mcp-Method`/`Mcp-Name` sunt. Un antet este o informație
Protocolul actual nu stabilește o
sesiune la nivel de conexiune.

## Creați și testați fără Azure

Din rădăcina depozitului:

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Testele verifică operațiile aritmetice și folosesc un client SDK oficial prin HTTP loopback,
care rămâne pe mașina dvs. Acestea descoperă serverul, listează și apelează fiecare
instrument și verifică erorile și antetele HTTP. De asemenea, verifică câmpurile cache, care
descriu dacă un client poate reutiliza un rezultat. Serverul nu expune
resurse sau prompturi.

Suita lansează `Calculator` direct, apoi pornește Aspire AppHost și
repetă verificările prin adresa HTTP atribuită acesteia.

Dacă utilizați un SDK portabil, setați `DOTNET_HOST_PATH` la executabilul său, `DOTNET_ROOT` la directorul său de instalare și adăugați acel director la începutul valorii variabilei procesului curent `PATH`. Procesele secundare ale Aspire apelează `dotnet`; `DOTNET_ROOT` nu este suficient pentru a selecta executabilul SDK-ului. Nu modificați setarea la nivelul întregii mașini `PATH`.

Rezumat așteptat:

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

Pentru a rula doar calculatorul, fără Aspire, folosiți această comandă din acest director:

```shell
dotnet run --project src/Calculator --launch-profile http
```

Adresa implicită este `http://127.0.0.1:5058/mcp`. Serverul acceptă numai
numele și adresele Host locale configurate. Antetul `Origin` identifică
schema, gazda și portul paginii care a inițiat o solicitare din browser. O solicitare
poate omite `Origin`; dacă îl include, acesta trebuie să corespundă schemei și
adresei solicitării. Aceasta este o demonstrație locală fără autentificare. Înainte de implementarea la distanță, adăugați
autorizare și
o politică de origine adecvată. Setați `AllowedHosts` la numele de gazdă al implementării
în loc de `*`.

Ține terminalul deschis în timpul testării și apasă Ctrl+C pentru a opri serverul. Dacă
portul este ocupat, oprește celălalt proces sau configurează un alt
port loopback, apoi folosește același port în client. Dacă compilarea raportează
o eroare SDK, verifică `dotnet --list-sdks` pentru SDK-ul necesar.

## Pornește serverul local

1. Într-un terminal, navigați la `04-PracticalImplementation/samples/csharp` directorul.
1. Executați următoarea comandă pentru a porni serverul:

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   Profilul `http` nu necesită un certificat HTTPS. Pentru a utiliza profilul implicit `https` în schimb, aveți mai întâi încredere în certificatul de dezvoltare .NET folosind `dotnet dev-certs https --trust`.

1. Deschideți tabloul de bord Aspire folosind linkul de conectare afișat în terminal.
   În lista **Resurse** notați adresa URL a punctului final pentru `calc-mcp`.
   Portul poate diferi de portul serverului autonom.

   ![Captură de ecran a tabloului de bord Aspire, care arată calculatorul pornit și punctul său final.](../../../../../translated_images/ro/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## Testează Streamable HTTP cu MCP Inspector

Folosiți [Node.js 26.14.0](https://nodejs.org/) și
[CLI-ul Inspector compilat din surse](../../README.md#inspector-cli-setup). Cu
calculatorul independent pornit, deschideți un al doilea terminal PowerShell și setați
`INSPECTOR_CLI` așa cum este descris în acea configurare, și rulați:

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

Lista conține cinci instrumente; apelul principal returnează `[11,13,17,19,23]`.
Folosiți endpointul real al tabloului de bord și adăugați `/mcp` dacă testați Aspire
în schimb. Dacă conexiunea eșuează, confirmați că serverul rulează și că
portul corespunde.

## Testați cu GitHub Copilot Chat în VS Code

Cu serverul autonom în execuție, selectați mediul Copilot din VS Code.
Executați **Chat: Open Customizations**, selectați **MCP Servers**, apoi **Add Server**.
Alegeți un server HTTP și introduceți `http://127.0.0.1:5058/mcp`. Alegeți
workspace-root `.mcp.json` ca destinație dacă este disponibilă, sau **Global** >
**Copilot Global** pentru configurația dvs. personală.

Alternativ, adăugați această intrare la `mcpServers` obiectul din rădăcina spațiului de lucru
`.mcp.json` sau în configurația de utilizator Copilot. Păstrați toate intrările existente;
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

Versiunea mai veche `.vscode/mcp.json` folosește formatul gestionat de editor `servers` formatul pentru
Compatibilitate locală; definițiile eligibile pot fi trimise către Copilot, dar
cadrul de execuție Copilot nu citește direct acel fișier.

În chat, cere „3 numere prime după 6780” și aprobă apelul instrumentului dacă
ți se solicită. Verifică valorile returnate: instrumentul returnează cinci numere prime, așa că
asistentul trebuie să le selecteze pe primele trei. Dacă instrumentul nu este disponibil, confirmă
că serverul rulează și inspectează starea serverului în **Servere MCP**.
Adăugarea unei configurații, de una singură, nu confirmă că apelul unui instrument funcționează.
Poți, de asemenea, să ceri șapte numere prime după 111 sau să întrebi cum să împarți 24 de acadele
în mod egal între trei copii și să inspectezi ce instrumente folosește asistentul.

## Luați în considerare implementarea în Azure

Testele locale nu fac implementări în Azure și nu testează apelurile live către cloud. Implementarea
poate genera costuri. Configurați autorizarea înainte de a face această demonstrație accesibilă public
și verificați separat comportamentul în cloud.

Exemplul inclus `azure.yaml` descrie o implementare în Azure Container Apps, dar
eșantionul local nu oferă autentificare sau autorizare la distanță.
Nu îl publicați ca atare și nu folosiți URL-ul unei implementări exemplificative ca fiind al dvs. Urmați
lista de verificare pentru [implementarea la distanță](../../README.md#secure-a-remote-deployment),
configurați și verificați controalele de acces și planificați curățarea resurselor înainte de
provisionare.

## Ce urmează?

**Verificare:** O adresă HTTP autorizează un apelant să folosească aceste instrumente? Nu.
HTTP transportă solicitările; un server accesibil de la distanță trebuie, de asemenea, să
autentifice apelanții și să le autorizeze operațiunile.

Serverul HTTP expune local instrumente aritmetice; HTTP singur nu le securizează
pentru utilizatorii la distanță. Reveniți la [exercițiul lecției](../../README.md#exercise)
sau continuați către [cele mai bune practici](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->