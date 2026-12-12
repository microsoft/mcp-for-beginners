# Solicitări fără stare și handle-uri explicite

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Creați un coș pe serverul A, apoi adăugați un document pe serverul B. Un
gateway simplu cu distribuire round-robin alternează solicitările fără rutare persistentă. Coșul este
date de aplicație, nu o sesiune de protocol.

## Obiective de învățare

- Descoperiți un server prin STDIO și selectați o revizie de protocol acceptată.
- Trimiteți metadate independente pentru fiecare solicitare și antete HTTP de rutare corespunzătoare.
- Transmiteți între apeluri un handle emis de server și autorizați fiecare utilizare.
- Înlocuiți Roots cu un argument de document dintr-o listă de permisiuni.
- Observați `resultType`, indicii private pentru cache și erori de versiune în traficul de rețea.

## Cerințe preliminare

Parcurgeți [primul server](../01-first-server/README.md) și
[primul client](../02-client/README.md). Alegeți o implementare locală:

| Limbaj | Runtime | SDK fixat la versiune | Instrucțiuni |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Soluție Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Pachete modulare 2.4.0; adaptor Node 2.1.2 | [Soluție TypeScript](solution/typescript/README.md) |
| C# | SDK .NET 10.0.404, `net10.0` | `ModelContextProtocol` și integrarea ASP.NET Core 2.4.1 | [Soluție# C](solution/dotnet/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.x | `io.modelcontextprotocol.sdk:mcp` 2.2.0 (API modernă) | [Soluție Java](solution/java/README.md) |
| Rust | Rust 1.100.1, ediția 2024 | `rmcp` 3.12.1 | [Soluție Rust](solution/rust/README.md) |

Nu sunt necesare resurse cloud, API-uri de modele sau acreditări private. Primele
versiuni stabile ale SDK-urilor compatibile sunt documentate în
[tabelul cu versiunile minime compatibile](../../working/mcp-2026-07-28-migration.md#sdk-support).
Aceste exemple fixează versiunile mai noi folosite în repository, în loc să revină la acele
versiuni minime. Toate cele cinci servere trec aceleași verificări de `test_protocol.py` și
`test_transcript.py` trafic de rețea. Portările Java și Rust acoperă doar schimbul de bază: descoperirea,
pentru fiecare solicitare `_meta`, `-32022`, ordonarea `tools/list`,
și handle-ul coșului. Fișierele README precizează ce nu este inclus.

## Rulați exercițiul

În folderul soluției alese, urmați comenzile de configurare. Porniți mai întâi clientul:
acesta pornește un server STDIO real și testează descoperirea, în loc să presupună că
fixarea unei versiuni de pachet garantează compatibilitatea. În modul HTTP, porniți serverul într-un terminal
și rulați clientul cu `--url http://127.0.0.1:8017/mcp` în altul.

Programul HTTP pornește două ascultătoare MCP independente și un gateway într-un singur
proces. Ambele ascultătoare folosesc același depozit de aplicație cu capacitate limitată. Se afișează:

```json
{"url":"http://127.0.0.1:8017/mcp"}
```

Clientul creează un coș și transmite valoarea imprevizibilă `basket_id` către
`add_document` cu `document: "guide"`. Rezultatul include `guide`; Python afișează și
că `Created on A; continued on B` (ordinea poate fi inversată).
Testele de protocol verifică dacă crearea și continuarea ajung la replici diferite
în fiecare limbaj.

Fiecare solicitare HTTP conține `Mcp-Method`, `MCP-Protocol-Version`, iar pentru
`tools/call`, `Mcp-Name`. Gateway-ul păstrează aceste antete; SDK-ul le verifică
față de anvelopa JSON-RPC. Metadatele conțin versiunea protocolului, capabilitățile clientului
și informațiile despre client în **fiecare** apel.

## Limite importante

> [!WARNING]
> Șirurile publice `Bearer local-alice` și `Bearer local-bob` sunt identități demonstrative, nu metode de autentificare pentru producție.
> Orice utilizator local care le cunoaște se poate da drept oricare dintre identități.
> Toate ascultătoarele se leagă la interfața loopback, restricționează Host
> și acceptă doar antete `http` Origin pentru `localhost` sau `127.0.0.1`.
> . Origin-urile goale, malformate și celelalte sunt respinse. Nu expuneți și nu tunelați
> aceste endpointuri.

Limita procesului STDIO furnizează identitatea fixă `local-process`.
Nici `clientInfo` nici un argument al unui instrument nu stabilește identitatea. O acreditare HTTP demonstrativă necunoscută
este respinsă înainte de handlerul SDK-ului.

Un coș aparține creatorului său, expiră după cinci minute și conține doar chei de documente
dintr-o listă de permisiuni. O altă identitate nu îl poate folosi. Gândiți-vă la
`basket_id` ca la un tichet de revendicare, nu ca la o cheie pentru coșul altcuiva: îi indică
serverului la ce coș vă referiți, dar nu dovedește că aveți dreptul să-l folosiți. Serverul
verifică identitatea apelantului în raport cu proprietarul coșului la fiecare apel.
`../private.txt`
nu este o cale de acces: este o cheie necunoscută. Repetarea unei adăugări nu creează
duplicate. Depozitul păstrează cel mult 100 de coșuri active și dispare la repornire.

Acesta **nu este** un exemplu de persistență distribuită: procesele separate ar
avea nevoie de o bază de date partajată, cu autorizare și actualizări atomice. Crearea handle-ului
nu este idempotentă; nu o reîncercați automat după un răspuns incert.

## Observați compatibilitatea, stocarea în cache și erorile

Rezultatele normale includ `resultType: "complete"`. Rezultatele listate de/descoperire expun
indicii de cache ale SDK-ului; în acest exercițiu, listele de instrumente au valoarea `ttlMs: 0`,
`cacheScope: "private"`. Exercițiul nu implementează un cache și nu pretinde că izolează accesările din cache
. Nu partajați niciodată date din cache specifice apelantului doar pentru că numele metodei
coincide.

Testele trimit o revizie neacceptată într-un proces STDIO nou și așteaptă
`-32022`, apoi demonstrează o solicitare HTTP validă după respingerea versiunii.
În plus, clientul Python demonstrează direct această recuperare doar în citire.
Negocierea automată TypeScript permite doar `2026-07-28`; C# fixează acea revizie.
Niciunul nu revine în tăcere la o negociere inițială veche.

Aceleași teste verifică ordonarea stabilă a instrumentelor, metadatele lipsă (`-32602`),
și antetele cu nume care nu corespund (`-32020`), proprietatea privată, documentele nepermise
și cheile, adăugările repetate, precum și metadatele HTTP ale clienților SDK reali. Un
înregistrator de testare transparent redirecționează solicitările către serverele SDK reale; nu
înlocuiește un server MCP simulat. Solicitările fragmentate separate trec direct prin
gateway, fără înregistrator. La tamponarea unei solicitări, gateway-ul TypeScript
elimină antetele de încadrare primite, astfel încât `fetch` să încadreze următorul salt.

## Inspector și proveniența sursei

Folosiți comenzile Inspector 2.18.0 din README-ul limbajului. Selectați explicit modul modern:
modul implicit al Inspector este cel vechi. `tools/list` ar trebui să afișeze
`create_basket` și `add_document`; `tools/call create_basket` returnează un handle.
O comandă Inspector pornește un proces STDIO nou, așadar un handle nu persistă
între invocări CLI separate. Folosiți clientul SDK sau testele pentru acest flux.

Surse API documentate:

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/session.py` și
  `src/mcp/server/mcpserver/server.py`
  ([versiunea](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)).
- `modelcontextprotocol/typescript-sdk@v2.4.0:docs/migration/support-2026-07-28.md`
  ([sursă](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/stateless/stateless.md`
  ([sursă](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/stateless/stateless.md)).

Consultați [regulile de versionare](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
și [registrul funcționalităților depreciate](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Rulările înregistrate și limitările sunt descrise în [raportul de migrare](../../working/mcp-2026-07-28-migration.md).

## Ce urmează

Continuați cu [introducerea de către utilizator în mai multe schimburi](../18-multi-round-trip/README.md),
reveniți la [parcursul de învățare al modulului](../README.md#your-learning-path), sau studiați
[clienții direcți ai furnizorului](../03-llm-client/README.md) pentru integrarea modelelor.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->