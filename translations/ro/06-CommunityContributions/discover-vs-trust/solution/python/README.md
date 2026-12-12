# Descoperirea nu este același lucru cu încrederea în Python

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Validați o listare locală a registrului, fixați definițiile instrumentelor aprobate de o persoană,
și păstrați rezultatul instrumentelor ca date citate. Citiți mai întâi [prezentarea generală a laboratorului](../../README.md)
mai întâi.

## Cerințe preliminare și configurare

Folosiți Python 3.13.17. În acest director:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Pe macOS/Linux, activați cu `source .venv/bin/activate` în schimb. Singura
fixare este MCP SDK 2.3.0. Verificarea schemei folosește `jsonschema`, pe care SDK-ul
îl instalează deja.

## Rulați

```powershell
python -W error client.py
```

Clientul validează cele trei listări din `fixtures`, pornește `server.py` prin
stdio de trei ori și afișează un raport JSON. Comparați-l cu
[rezultatul așteptat](../../README.md#run-the-lab).

Opționalul este Beta și este opțional. Fiecare rulare pornește instanța de testare pe un port liber, apoi o oprește:
`127.0.0.1` port, apoi o oprește:

```powershell
python -W error server_card_elective.py --card accurate
python -W error server_card_elective.py --card drifted
python -W error server_card_elective.py --card invalid
```

## Fișiere

| Fișier | Scop |
| --- | --- |
| `trust_gate.py` | Validarea listării, reconcilierea pachetelor, lista de permisiuni autorizate indexată după origine, calcularea hash-urilor definițiilor, filtrul instrumentelor și rezultatul citat |
| `server.py` | Instanța de testare `MCPServer` . Rulați-o cu `--variant trusted` sau `--variant changed` prin stdio. Pentru opțional, `loopback_http` o servește pe `127.0.0.1` cu un AI Catalog și un Server Card. |
| `client.py` | Parcurgerea celor trei rulări |
| `server_card.py` | Preluarea cardului opționalului Beta, validarea și compararea cu `server/discover` |
| `server_card_elective.py` | Rulează opționalul pentru o variantă de card |
| `skill_gate.py` | Filtrul de control pe partea gazdei pentru opționalul Skills: verificări ale manifestului, aprobări legate de origine, citiri verificate la cerere și `allowed-tools` acordarea accesului |
| `fixtures/skills.json` | Trei instantanee înregistrate `skills/list` instantanee: de încredere, cu un fișier adăugat și cu o descriere modificată |
| `test_discover_vs_trust.py` | Cele 37 de teste offline |
| `fixtures/` | O listare validă, una invalidă, una cu spațiul de nume greșit și metadatele pachetului local împreună cu marcajul său `mcp-name` marcaj |
| `schema/` | Schemele fixate pentru registru și Server Card, licențele acestora și [`SOURCE.txt`](../../../../../../06-CommunityContributions/discover-vs-trust/solution/python/schema/SOURCE.txt) cu URL-uri, commit-uri și hash-uri SHA-256 |

## Verificare

```powershell
python -W error -m unittest -v test_discover_vs_trust
```

Așteptați-vă la 37 de teste reușite. Le puteți rula și cu
`python -m pytest -q -p no:cacheprovider test_discover_vs_trust.py`.

Testele nu folosesc rețeaua în afara `127.0.0.1` și nu au nevoie de acreditări, iar instanța de testare
nu scrie niciodată nicăieri. Majoritatea se conectează la un server din proces. Testele opționalului
pornește instanța HTTP de testare pe un port loopback liber, iar testele scripturilor documentate rulează
rulează `client.py` și `server_card_elective.py` ca subprocese, cu
avertismentele tratate ca erori.

| Clasa de testare | Ce demonstrează |
| --- | --- |
| `ListingTests` | Listarea validă este acceptată. Listarea invalidă nu trece validarea schemei fixate, iar listarea cu spațiul de nume greșit eșuează la verificarea spațiului de nume și a proprietarului. Sunt respinse spațiile de nume asemănătoare, neconcordanțele dintre pachete, marcajele npm sau OCI incorecte, intervalele de versiuni și octeții modificați ai schemei. |
| `DiscoveryIsNotPermissionTests` | Un instrument descoperit nu poate fi apelat până când nu este inclus în lista de permisiuni autorizate. `readOnlyHint` nu acordă aprobare. Aprobarea depinde de originea configurată, nu de `serverInfo`. |
| `ToolPoisoningTests` | O definiție neschimbată este acceptată. O descriere modificată, un instrument nou sau o modificare doar a adnotărilor este blocată până când o persoană o aprobă. Rezultatul modificat și textul injectat rămân date citate, împreună cu originea lor. |
| `ServerCardElectiveTests` | Opționalul Beta: un card corect corespunde cu `server/discover` și nu acordă nimic, iar un card cu abateri pierde în fața `server/discover`, un card invalid nu trece validarea schemei, HTTP simplu în afara interfeței loopback este refuzat, iar o intrare de catalog trebuie să aibă exact una dintre `url` sau `data`. |
| `DocumentedScriptsTests` | Ambele scripturi rulează cu `-W error`, nu scriu nimic în stderr și afișează rezultatele-cheie. |

Reveniți la [prezentarea generală a laboratorului](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->