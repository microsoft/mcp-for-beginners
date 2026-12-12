# .NET Streamable HTTP server

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) cu SDK-ul oficial C# SDK 2.4.1.

Rulați un server local de calculator prin Streamable HTTP.

## Ce vei învăța

Să descoperiți și să apelați instrumentul de adunare al unui server HTTP.

## Cerințe preliminare

Folosiți [SDK-ul .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime-ul 10.0.15) și [Node.js 26.14.0 LTS](https://nodejs.org/) (pentru Inspector 2.18.0).
Rulați comenzile de mai jos din acest director.
Consultați [lecția despre Streamable HTTP](../../README.md).

SDK-ul deservește solicitări fără stare cu `server/discover`, metadate privind versiunea și capabilitățile pentru fiecare solicitare și câmpuri `resultType` câmpuri. Clienții HTTP actuali trimit `Mcp-Method` și, pentru apelurile instrumentelor, `Mcp-Name`; nu există o negociere de inițializare sau o sesiune de protocol.

## -1- Instalați dependențele

```bash
dotnet restore
```

## -2- Rulați exemplul

```bash
dotnet run
```

Serverul se leagă la `127.0.0.1:3001` în mod implicit și deservește MCP prin Streamable
HTTP la `/mcp`. Lista implicită de gazde permise Host acceptă numai nume de gazde de tip loopback și adrese
adrese. Sunt acceptate solicitările fără un antet `Origin` antet sunt acceptate; unul furnizat
`Origin` trebuie să corespundă exact schemei și autorității solicitării. Această demonstrație locală
nu are autentificare. Adăugați HTTPS și autorizare și configurați
`AllowedHosts` pentru numele de gazdă al implementării înainte de a-l expune de la distanță.

## -3- Testați exemplul

Deschideți un terminal separat înainte de a rula comanda de mai jos (pentru a vă asigura că serverul rulează în continuare).

Cu serverul pornit într-un terminal, deschideți un alt terminal și rulați următoarea comandă:

```bash
npx @modelcontextprotocol/inspector@2.18.0 http://127.0.0.1:3001/mcp
```

Aceasta ar trebui să pornească un server web cu o interfață vizuală care vă permite să testați exemplul.

> Selectați **Streamable HTTP** ca tip de transport și setați URL-ul la `http://127.0.0.1:3001/mcp`.

După conectarea serverului: 

- încercați să listați instrumentele și să rulați `add_numbers`, cu argumentele 2 și 4; rezultatul ar trebui să fie 6.

> [!NOTE]
> Metoda C# se numește `AddNumbers`; SDK-ul MCP C# o publică în snake_case ca `add_numbers`.

### Testare în modul CLI

O puteți lansa direct în modul CLI rulând următoarea comandă:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/list --protocol-era modern
```

Lista ar trebui să includă `add_numbers` cu intrări întregi `a` și `b`. Răspunsurile complete
includ și `resultType`, `ttlMs`, precum și `cacheScope`.

Pentru a apela un instrument, introduceți:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/call --tool-name add_numbers --tool-arg a=1 b=2 --protocol-era modern
```

Rezultatul instrumentului ar trebui să conțină `3`.

> [!TIP]
> Aflați mai multe despre [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Test automatizat al protocolului

Dintr-o clonă completă a depozitului, urmați [instrucțiunile de testare .NET](../../../tests/dotnet/README.md). Suita verifică descoperirea, listarea, `add_numbers`, erorile pentru versiunile nesuportate, antetele de metadate HTTP, absența sesiunilor de protocol și respingerea originilor care nu sunt de încredere, a gazdelor nelistate și a fluxurilor GET independente.

Dacă registrul npm nu conține versiunea fixată a Inspector, instrucțiunile de testare asociate
explică cum să-l compilați din sursă. Păstrați
`--protocol-era modern` pentru a evita valoarea implicită veche a CLI-ului.

## Depanare

Dacă Inspector nu se poate conecta, verificați dacă serverul rulează pe portul 3001 și
dacă ați selectat Streamable HTTP cu punctul final indicat mai sus.

## Verificați dacă ați înțeles

Această demonstrație loopback autentifică apelanții? Nu. Adăugați autorizarea adecvată
și controale de implementare înainte de a o face disponibilă de la distanță.

## Rezumat

Serverul local gestionează apelurile instrumentului de calculator prin Streamable HTTP.

## Ce urmează

Continuați cu [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->