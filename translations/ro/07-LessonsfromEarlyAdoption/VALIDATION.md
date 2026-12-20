# Dovezi de validare pentru Modulul 07

**Verificat:** 2026-12-03. **Domeniu:** sursa în engleză și noul exemplu Python local
numai în `07-LessonsfromEarlyAdoption` . Această înregistrare nu certifică
alte module, copii traduse, servere externe sau implementări în producție.

## Rezultat

Noul server și client Python înlocuitori rulează folosind
`mcp==2.3.0` oficial. **Au trecut nouă teste de integrare** după restaurarea
dependențelor directe fixate într-un mediu nou. Testele exercită procese reale
stdio și cereri moderne brute, nu un SDK simulat.

Cele trei scenarii de afaceri sunt ilustrative. Rezultatele pentru clienți
afirmate anterior și asigurările de conformitate nu erau susținute de dovezi în
articole și au fost eliminate. Rezultatele reale pentru clienți rămân **NEVERIFICATE**.

## Dovezi pentru constatări și înlocuiri

Linkurile către sursele originale de mai jos sunt fixate la versiunea de bază analizată,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`, nu la o ramură care se modifică.

| Constatare | Dovezi originale | Rezolvare și dovezi |
| --- | --- | --- |
| 07-01: Adoptatori și rezultate numerice fără surse | [Rezultatul de asistență](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) afirmă o reducere a costurilor de 30% și o îmbunătățire a consecvenței de 45%; [rezultatul financiar](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) afirmă implementări cu 40% mai rapide. Aceste cifre nu sunt însoțite de niciun studiu, client căruia să-i fie atribuite, set de date sau metodă de măsurare. | **NEVERIFICATE**, nu sunt rezultate măsurate. [README.md](README.md) identifică acum scenariile inventate, păstrează lecțiile lor de domeniu și precizează cum s-ar putea măsura rezultatele. Nu sunt afirmate cifre de performanță de substituție. |
| 07-02: Fragmentul Python nu este un exemplu executabil cu SDK-ul oficial | [Importurile și gestionarele originale](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) folosesc `modelcontextprotocol.create_server`, `ServerConfig`, precum și gestionare de aplicație nedefinită. În mediul curat cu SDK-ul oficial, `find_spec("modelcontextprotocol")` s-a `None`; `mcp.server.mcpserver.MCPServer` importat cu succes. | Înlocuit cu [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) și [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py), bazate pe [exemplul oficial de înregistrare](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py), plus teste reale stdio. |
| 07-03: Fragmentul despre domeniul sănătății și asigurarea de conformitate nu au o bază executabilă | [Fragmentul C# original](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) folosește `MCPHostClient`, `EncryptionLevel.Medical`, iar `HIPAACompliantAuthProvider` fără o implementare a proiectului de pachet/, apoi afirmă conformitatea deplină cu HIPAA. | Înlocuit cu un instrument executat pentru referințe sintetice din domeniul sănătății. Utilitatea clinică și conformitatea rămân **NEVERIFICATE**; nu a fost efectuată nicio evaluare clinică sau juridică. Nu se afirmă că fragmentul eliminat a fost compilat. |
| 07-04: Fragmentul financiar nu are o implementare executabilă | [Fragmentul Java original](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) face referire la `org.mcp`, `SOCCompliantAccessControl`, precum și la furnizori specifici aplicației, fără cod sursă sau manifest de compilare. | Înlocuit cu aritmetică zecimală cu limite bine definite prin MCP. Testele acoperă un rezultat cunoscut, probabilități zero/și integrale și recuperarea, expunerea maximă, rotunjirea la jumătate de cent și intrările nevalide. Compilarea Java a fragmentului vechi este **NEVERIFICATĂ**; în acest modul nu exista niciun proiect Java complet. |
| 07-05: Exemplele reconstruite pentru Playwright și Azure nu sunt implementări executabile ale editorilor | [Codul original pentru browser](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) folosește `createServer` din `modelcontextprotocol`; [secțiunea Azure](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) prezintă găzduire gestionată și o `mcp.microsoft.com/v1` resursă personalizată fără implementare. | Înlocuit cu linkuri către sursele editorilor și limite concrete ale experimentelor. Sursa [Playwright](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) identifică pachetul său real. Sursa [Azure](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) face distincția între instrumentele serviciului și găzduirea la distanță. Niciuna dintre implementările externe nu a fost executată. |
| 07-06: Instrucțiunile de configurare includ pachete neconcordante și îndrumări învechite privind gazdele | [Ghidul original al furnizorului](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) direcționează configurarea VS Code către `settings.json`; liniile 278, 319 și 338 încorporează nume vechi de pachete MarkItDown, Playwright și Dev Box. | [Ghidul revizuit](microsoft-mcp-servers.md) include linkuri către îndrumări actuale pentru gazde și dovezi fixate ale editorilor. Identificatorii documentați corecți sunt Python `markitdown-mcp`, npm `@playwright/mcp`și cel listat în director `@microsoft/devbox-mcp`. Instalarea rămâne **NEVERIFICATĂ**; comenzile cu un singur clic, nefixate la versiuni, au fost eliminate în loc să fie înlocuite pe ascuns. |
| 07-07: Comanda veche Foundry nu oferă îndrumări actuale pentru serviciu | [Configurarea originală Foundry](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) instalează implementarea experimentală bazată pe Git. | Notificarea [editorului](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) marchează în mod explicit acele informații ca învechite și îndrumă cititorii către o versiune preliminară la distanță. Ghidul păstrează acum această distincție. Disponibilitatea versiunii preliminare și compatibilitatea cu protocolul rămân **NEVERIFICATE**. |
| 07-08: Descrierile serverelor externe exagerează compatibilitatea și rezultatele | [Prezentarea originală](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) afirmă un impact în lumea reală fără măsurători; [anecdota despre browser](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) susține că un test generat a trecut de la prima rulare, fără un artefact executabil. | Fiecare integrare externă are acum o **NEVERIFICATĂ** limită de/executare a protocolului. Descrierile surselor nu sunt rezultate ale descoperirii, certificări de securitate sau dovezi măsurate ale productivității. Atribuirea indisponibilă către un blog SQL și anecdotele nesusținute au fost eliminate. |

Acestea sunt constatări privind documentația și reproductibilitatea exemplelor. Această înregistrare
nu publică informații private despre vulnerabilități și nu pretinde că oferă o evaluare
exhaustivă a securității.

## Surse și verificări de versiune

Adresa URL a [specificației celei mai recente](https://modelcontextprotocol.io/specification/latest)
a redirecționat către `2026-07-28.md` în timpul acestei examinări. Jurnalul de modificări
[cu versiuni](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
definește cereri fără stare, descoperirea, metadatele rezultatelor, câmpurile cache și
modificările codurilor de eroare folosite de teste.

Eticheta SDK-ului Python oficial `v2.3.0` a fost rezolvată prin API-ul de referințe Git al GitHub
la commitul `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
Pachetul instalat a raportat versiunea `2.3.0`. Linkurile către sursele pentru înregistrare, prompt,
descoperire și adoptare se află în [README-ul exemplului](samples/python/README.md).
Corpurile de testare și formula din domeniu sunt cod didactic original.

Descrierile capabilităților externe au fost verificate folosind următoarele surse ale editorilor:

| Depozitul editorului | Revizia examinată | Sursă |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [Director](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) și [README Azure](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [README MCP](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [Notificare de depreciere](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Descrierile Dev Box, SQL și Microsoft 365 Agents Toolkit sunt atribuite
directorului Microsoft, nu unei examinări a implementărilor acestora.
Nu se afirmă că vreuna dintre cele zece integrări externe a fost rulată.

## Reproducerea verificărilor locale

Din rădăcina depozitului, în PowerShell:

```powershell
python -m venv 07-LessonsfromEarlyAdoption\samples\python\.venv
$python = ".\07-LessonsfromEarlyAdoption\samples\python\.venv\Scripts\python.exe"
& $python -m pip install -r 07-LessonsfromEarlyAdoption\samples\python\requirements-test.txt
& $python -m pip check
& $python -m compileall -q `
  07-LessonsfromEarlyAdoption\samples\python\server.py `
  07-LessonsfromEarlyAdoption\samples\python\client.py `
  07-LessonsfromEarlyAdoption\samples\python\tests
& $python -m pytest 07-LessonsfromEarlyAdoption\samples\python\tests -q
& $python 07-LessonsfromEarlyAdoption\samples\python\client.py
npx --yes markdownlint-cli2 "07-LessonsfromEarlyAdoption/**/*.md"
```

În rularea consemnată, mediul virtual a fost plasat în spațiul de
stocare al artefactelor sesiunii, nu în depozit. Comenzile au folosit calea absolută către executabilul Python din acel
mediu; versiunea cu căi relative de mai sus reprezintă
fluxul de lucru echivalent pentru colaboratori.

| Verificare | Rezultat observat |
| --- | --- |
| Mediu de execuție | Windows x64, CPython `3.13.17` |
| Restaurarea dependențelor într-un mediu nou | Cod de ieșire 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | Cod de ieșire 0; `No broken requirements found.` |
| Compilare Python | Cod de ieșire 0 |
| Pytest | Cod de ieșire 0; `9 passed` |
| Client documentat | Cod de ieșire 0; câmpurile observate mai jos |
| Lint Markdown | Cod de ieșire 0; CLI `0.24.2`, motor `0.42.2` |

Câmpuri observate ale clientului (extras, nu rezultatul complet):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

Testele [de integrare](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) stabilesc:

- Descoperire reală de la server cu memorarea în cache dezactivată, urmată de
  verificări de capabilități tipizate, instrumente, resurse și prompturi.
- Ambele subiecte de asistență și marcajele pentru evaluare umană, fixture-ul fix pentru domeniul sănătății,
  precum și rezultatul `"12.00"` pierderii așteptate.
- Cinci cazuri-limită financiare, inclusiv limite de pierdere zero/și integrală, expunere maximă
  și rotunjire la jumătate în sus pentru jumătate de cent.
- Erori explicite pentru resurse necunoscute,/argumente lipsă pentru fixture și paisprezece valori financiare nevalide, inclusiv valori nefinite, negative, în afara intervalului,
  cu precizie excesivă, de tip greșit, în notație științifică și cu caractere de linie nouă la final.
  cu precizie excesivă, de tip greșit, în notație științifică și cu caractere de linie nouă la final.
- JSON-RPC pentru resursă lipsă `-32602`.
- Clientul documentat complet, ca proces separat.
- Descoperire și listări brute stdio **fără inițializare**, câmpuri de rezultat obligatorii
  și de cache, metadate privind identitatea serverului și versiune nesuportată `-32022`.

Cererea brută este independentă de serializarea clientului de nivel înalt.
Aceasta nu reprezintă o testare exhaustivă a conformității cu protocolul.

## Verificare independentă cu Inspector CLI

La 2026-12-03, Inspector CLI oficial a raportat versiunea `2.17.0` și
a enumerat și apelat cu succes instrumentele noului server în **modul** modern.
Depozitul sursă, accesibil doar în citire, a fost verificat la
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js a raportat `v26.14.0`. Aceasta este o dovadă pentru acel **CLI compilat din sursă,**,
nu pentru pachetul npm publicat, interfața de browser sau un audit al arborelui Inspector.

Ambele invocări s-au încheiat cu codul zero. `tools/list` a returnat trei instrumente:
`lookup_support_article`, `get_training_case`și `estimate_demo_expected_loss`.
Apelarea `estimate_demo_expected_loss` a returnat `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`și `formula_version="demo-el-v1"`.

Comenzile de mai jos folosesc același mediu Python ca mai sus. Setați `$node` la executabilul
Node, `$inspector` la
`clients\cli\build\index.js`compilarea sursei, iar `$artifacts` la un director privat existent pentru fișiere temporare
care conține `inspector-client.json` cu `{}`. Configurația și starea rămân
în acel director temporar, nu în configurația Inspector a altui utilizator.

```powershell
$env:XDG_CONFIG_HOME = "$artifacts\inspector-config"
$env:XDG_STATE_HOME = "$artifacts\inspector-state"
$server = (Resolve-Path `
  "07-LessonsfromEarlyAdoption\samples\python\server.py").Path
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/list --output "$artifacts\module07-inspector-tools.json" `
  -- $python $server
$arguments = '{"exposure_usd":"1000.00",' +
  '"default_probability":"0.02","recovery_rate":"0.40"}'
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/call --tool-name estimate_demo_expected_loss `
  --tool-args-json $arguments `
  --output "$artifacts\module07-inspector-loss.json" -- $python $server
```

`--tool-args-json` păstrează intrările zecimale ca șiruri, în loc să se bazeze pe conversia
cheie/valoare. Fiecare comandă lansează propriul proces de server stdio.
Rularea consemnată a salvat fișierele JSON complete ale rezultatelor, precum și fișierele corespunzătoare
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`și
`module07-inspector-loss.stderr.log` în spațiul de stocare al artefactelor sesiunii. Rezultatele analizate
au fost verificate pentru exact trei instrumente și un rezultat sintetic reușit
al pierderii așteptate, de `"12.00"`.

Aceasta adaugă dovezi încrucișate de la client pentru serverul local בלבד. Nu verifică
integrări externe, HTTP, fluxuri de lucru UI sau conformitatea completă cu protocolul.

## Limite și validare continuă

**NEVERIFICAT:** Transport și antete HTTP,/autorizare OAuth la distanță, implementare în cloud,
fluxuri de lucru în browser, integrări cu baze de date EHR,/apeluri către furnizori,
eficacitate clinică, validitatea modelului de risc, conformitate, revizii ale serverelor externe,
execuție non-Windows și versiuni de execuție, altele decât CPython
`3.13.17`. Niciunul dintre acestea nu era necesar pentru testele locale cu fixture și nu a fost exercitat de ele.

Dependențele sunt fixate direct la versiuni, nu într-un fișier complet de blocare tranzitivă.
Disponibilitatea viitoare a pachetelor și viitoarele restaurări curate necesită dovezi noi.
Trecerea acestor verificări nu demonstrează actualitatea sau siguranța viitoare.

Contractul de validare constă în `requirements-test.txt`, comanda pytest
de mai sus și comanda clientului documentată. Acesta a fost transmis
responsabilului coordonator pentru CI la rădăcină; această modificare limitată la modul nu editează fluxurile de lucru de la rădăcină
și nu pretinde că acestea au fost rulate.

Modificări în engleză care necesită retranslatare automată obișnuită:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`și
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
Nu au fost modificate fișiere din `translations/` sau `translated_images/` .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->