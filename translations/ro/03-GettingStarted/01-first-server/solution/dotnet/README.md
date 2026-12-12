# .NET primul server

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) cu SDK-ul oficial C# SDK 2.4.1.

Rulați un server .NET local care expune un instrument de adunare.

## Ce veți învăța

Porniți serverul prin stdio și inspectați instrumentul acestuia.

## Cerințe preliminare

Utilizați [SDK-ul .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime-ul 10.0.15). Pentru Inspector 2.18.0, instalați [Node.js 26.14.0 LTS](https://nodejs.org/).
Rulați comenzile de mai jos din acest director.
Consultați lecția [primul server](../../README.md).

SDK-ul gestionează `server/discover`, metadatele privind versiunea și capabilitățile pentru fiecare solicitare și `resultType` câmpurile. Testul automat fixează versiunea protocolului, astfel încât să nu revină în tăcere la o negociere mai veche.

## -1- Instalați dependențele

```bash
dotnet restore
```

## -2- Rulați exemplul

```bash
dotnet run
```

Serverul utilizează transportul stdio: așteaptă un client pe stdin și scrie mesajele de jurnal în stderr. Apăsați `Ctrl+C` pentru a-l opri.

## -3- Testați exemplul

Inspectorul pornește o copie proprie a serverului, așa că nu trebuie să îl lăsați pornit pe cel de la pasul 2. Rulați următoarea comandă:

Mai întâi compilați, apoi lansați serverul compilat, pentru ca restaurarea pachetelor sau rezultatul compilării să nu interfereze cu protocolul:

```powershell
dotnet build --configuration Debug
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\dotnet.dll
```

Aceasta ar trebui să pornească un server web cu o interfață vizuală care vă permite să testați exemplul.

După conectarea serverului, încercați să listați instrumentele și să rulați `add`, cu argumentele 2 și 4; ar trebui să vedeți `Sum 6` în rezultat.

### Testarea în modul CLI

Îl puteți lansa direct în modul CLI rulând următoarea comandă:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/list --protocol-era modern
```

Lista ar trebui să includă `add` și argumentele sale întregi `a` și `b`. Răspunsurile complete
includ câmpuri de protocol precum `resultType`, `ttlMs`, și
`cacheScope`. Jurnalele serverului pot apărea și pe stderr.

> [!NOTE]
> Metoda C# se apelează `Add`, dar SDK-ul MCP C# publică numele instrumentelor în snake_case, așa că instrumentul se numește `add`.

Pentru a invoca un instrument, tastați:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
```

Rezultatul instrumentului ar trebui să conțină `Sum 3`.

> [!TIP]
> Citiți mai multe despre [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Test de protocol automat

Dintr-o clonă completă a depozitului, urmați [instrucțiunile pentru testarea .NET](../../../tests/dotnet/README.md). Acestea compilează acest server și verifică descoperirea, listarea instrumentelor, `add`, precum și respingerea unei versiuni de protocol nesuportate.

Dacă registrul npm nu conține versiunea fixată a Inspectorului, instrucțiunile de testare asociate
explică cum să îl compilați din sursă. Păstrați
`--protocol-era modern` pentru a evita valoarea implicită învechită a CLI-ului.

## Depanare

Dacă Inspector nu poate porni serverul, verificați dacă `dotnet build` s-a încheiat și dacă
DLL-ul compilat există la calea indicată mai sus.

## Verificați-vă înțelegerea

De ce să compilați înainte de a porni Inspector? Lansarea serverului compilat evită
introducerea rezultatului compilării în fluxul protocolului stdio.

## Rezumat

Inspector pornește serverul și apelează instrumentul său de adunare prin stdio.

## Ce urmează

Continuați cu [primul client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->