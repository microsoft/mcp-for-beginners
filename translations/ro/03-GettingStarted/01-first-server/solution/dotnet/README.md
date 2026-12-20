# Primul server .NET

Această lecție vizează [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) cu SDK-ul oficial C# SDK 2.4.1.

Rulează un server .NET local care expune un instrument de adunare.

## Ce vei învăța

Pornește serverul prin stdio și inspectează instrumentul său.

## Cerințe preliminare

Folosește [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime-ul 10.0.15). Pentru Inspector 2.18.0, instalează [Node.js 26.14.0 LTS](https://nodejs.org/).
Execută comenzile de mai jos din acest director.
Consultă [lecția despre primul server](../../README.md).

SDK-ul gestionează `server/discover`, metadatele versiunii și capabilităților pentru fiecare solicitare și `resultType` câmpurile. Testul automat fixează versiunea protocolului, astfel încât să nu poată reveni în mod silențios la o negociere mai veche.

## -1- Instalează dependențele

```bash
dotnet restore
```

## -2- Rulează exemplul

```bash
dotnet run
```

Serverul folosește transportul stdio: așteaptă un client pe stdin și scrie mesajele de jurnal în stderr. Apasă `Ctrl+C` pentru a-l opri.

## -3- Testează exemplul

Inspector pornește propria copie a serverului, așa că nu trebuie să lași pornit serverul din pasul 2. Execută următoarea comandă:

Mai întâi construiește proiectul, apoi lansează serverul compilat, astfel încât restaurarea pachetelor sau rezultatul compilării să nu interfereze cu protocolul:

```powershell
dotnet build --configuration Debug
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\dotnet.dll
```

Aceasta ar trebui să pornească un server web cu o interfață vizuală care îți permite să testezi exemplul.

După conectarea serverului, încearcă să listezi instrumentele și să rulezi `add`, cu argumentele 2 și 4; ar trebui să vezi `Sum 6` în rezultat.

### Testare în modul CLI

Îl poți lansa direct în modul CLI executând următoarea comandă:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/list --protocol-era modern
```

Lista ar trebui să includă `add` și argumentele sale întregi `a` și `b`. Răspunsurile complete
includ câmpuri ale protocolului, precum `resultType`, `ttlMs`, și
`cacheScope`. Jurnalele serverului pot apărea și în stderr.

> [!NOTE]
> Metoda C# este apelată `Add`, dar SDK-ul MCP C# publică numele instrumentelor în snake_case, așa că instrumentul este apelat `add`.

Pentru a invoca un instrument, tastează:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
```

Rezultatul instrumentului ar trebui să conțină `Sum 3`.

> [!TIP]
> Citește mai multe despre [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Test automat al protocolului

Dintr-o clonă completă a depozitului, urmează [instrucțiunile de testare pentru .NET](../../../tests/dotnet/README.md). Acestea construiesc acest server și verifică descoperirea, listarea instrumentelor, `add`, precum și respingerea unei versiuni de protocol nesuportate.

Dacă registrul tău npm nu conține versiunea fixată a Inspector, instrucțiunile de testare asociate
explică modul în care îl poți compila din sursă. Păstrează
`--protocol-era modern` pentru a evita valoarea implicită veche a CLI-ului.

## Depanare

Dacă Inspector nu poate porni serverul, verifică dacă `dotnet build` s-a încheiat și dacă
DLL-ul compilat există la calea indicată mai sus.

## Verifică-ți înțelegerea

De ce să construiești înainte de a porni Inspector? Lansarea serverului compilat evită
introducerea rezultatului compilării în fluxul protocolului stdio.

## Rezumat

Inspector pornește serverul și apelează instrumentul său de adunare prin stdio.

## Ce urmează

Continuă cu [primul tău client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->